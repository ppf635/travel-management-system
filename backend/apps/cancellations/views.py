from datetime import date
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Cancellation
from .serializers import CancellationSerializer, CreateCancellationSerializer
from apps.applications.models import Application, Participant
from apps.applications.utils import calc_cancel_fee_rate


def check_receptionist(user):
    if user.role != 'receptionist':
        return Response({'error': '仅前台接待可操作'}, status=status.HTTP_403_FORBIDDEN)
    return None


@api_view(['GET'])
def cancellation_list(request):
    qs = Cancellation.objects.select_related('application', 'participant').all()
    return Response(CancellationSerializer(qs, many=True).data)


@api_view(['POST'])
def cancellation_create(request):
    err = check_receptionist(request.user)
    if err: return err

    ser = CreateCancellationSerializer(data=request.data)
    ser.is_valid(raise_exception=True)
    data = ser.validated_data

    try:
        app = Application.objects.get(pk=data['application_id'])
    except Application.DoesNotExist:
        return Response({'error': '申请不存在'}, status=status.HTTP_404_NOT_FOUND)

    if app.status == 'cancelled':
        return Response({'error': '该申请已取消'}, status=status.HTTP_400_BAD_REQUEST)

    # Total paid so far
    total_paid = app.deposit_amount if app.deposit_paid else 0
    # Add any balance payments
    from apps.documents.models import BalanceNotice
    balances = BalanceNotice.objects.filter(application=app, is_paid=True)
    total_paid += sum(b.balance_amount for b in balances)

    fee_rate = calc_cancel_fee_rate(app.tour_group.departure_date, date.today())
    fee_amount = total_paid * fee_rate
    refund = total_paid - fee_amount

    participant_id = data.get('participant_id')
    if participant_id:
        # Single participant cancellation
        try:
            p = Participant.objects.get(pk=participant_id, application=app)
        except Participant.DoesNotExist:
            return Response({'error': '参加者不存在'}, status=status.HTTP_404_NOT_FOUND)

        if p.status == 'cancelled':
            return Response({'error': '该参加者已取消'}, status=status.HTTP_400_BAD_REQUEST)

        # If cancelling the applicant, need new applicant
        if p.is_applicant:
            new_id = data.get('new_applicant_participant_id')
            if not new_id:
                return Response({'error': '取消申请责任人需指定新的责任人'},
                                status=status.HTTP_400_BAD_REQUEST)
            try:
                new_applicant = Participant.objects.get(pk=new_id, application=app, status='active')
            except Participant.DoesNotExist:
                return Response({'error': '新责任人无效'}, status=status.HTTP_400_BAD_REQUEST)

            p.is_applicant = False
            p.save()
            new_applicant.is_applicant = True
            new_applicant.save()

        p.status = 'cancelled'
        p.save()

        c = Cancellation.objects.create(
            application=app,
            participant=p,
            type='participant',
            total_paid=total_paid,
            fee_rate=fee_rate,
            fee_amount=fee_amount,
            refund_amount=refund,
            recorded_by=request.user,
        )
    else:
        # Full application cancellation
        app.status = 'cancelled'
        app.save()
        # Mark all participants as cancelled
        app.participants.update(status='cancelled')

        c = Cancellation.objects.create(
            application=app,
            type='application',
            total_paid=total_paid,
            fee_rate=fee_rate,
            fee_amount=fee_amount,
            refund_amount=refund,
            recorded_by=request.user,
        )

    return Response(CancellationSerializer(c).data, status=status.HTTP_201_CREATED)
