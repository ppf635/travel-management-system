from datetime import date
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Application, Participant
from .serializers import (
    ApplicationListSerializer, ApplicationDetailSerializer,
    CreateApplicationSerializer, ParticipantSerializer, ParticipantBatchSerializer,
)
from .utils import calc_deposit_ratio
from apps.tours.models import TourGroup


def check_receptionist(user):
    if user.role != 'receptionist':
        return Response({'error': '仅前台接待可操作'}, status=status.HTTP_403_FORBIDDEN)
    return None


@api_view(['GET', 'POST'])
def application_list(request):
    if request.method == 'GET':
        qs = Application.objects.select_related('tour_group__route').all()
        code = request.query_params.get('tour_group_code')
        if code:
            qs = qs.filter(tour_group__code__icontains=code)
        departure = request.query_params.get('departure_date')
        if departure:
            qs = qs.filter(tour_group__departure_date=departure)
        name = request.query_params.get('name')
        if name:
            qs = qs.filter(name__icontains=name)
        status_filter = request.query_params.get('status')
        if status_filter:
            qs = qs.filter(status=status_filter)

        serializer = ApplicationListSerializer(qs, many=True)
        return Response(serializer.data)

    # POST - create application
    err = check_receptionist(request.user)
    if err: return err

    ser = CreateApplicationSerializer(data=request.data)
    ser.is_valid(raise_exception=True)
    data = ser.validated_data

    tg = data['tour_group']

    # Validate deadline
    if date.today() > tg.application_deadline:
        return Response({'error': '已超过申请截止日期'}, status=status.HTTP_400_BAD_REQUEST)

    # Validate capacity
    from django.db.models import Sum
    booked = Application.objects.filter(
        tour_group=tg,
        status__in=['pending_participants', 'completed']
    ).aggregate(a=Sum('adult_count'), c=Sum('child_count'))
    current = (booked['a'] or 0) + (booked['c'] or 0)
    new_total = current + data['adult_count'] + data['child_count']
    if new_total > tg.max_capacity:
        return Response({'error': f'名额不足，当前已报{current}人，上限{tg.max_capacity}人'},
                        status=status.HTTP_400_BAD_REQUEST)

    if tg.status != 'open':
        return Response({'error': '该旅游团当前不可报名'}, status=status.HTTP_400_BAD_REQUEST)

    # Calculate prices
    total_price = data['adult_count'] * tg.adult_price + data['child_count'] * tg.child_price
    ratio = calc_deposit_ratio(tg.departure_date)
    deposit_amount = total_price * ratio

    application = Application.objects.create(
        tour_group=tg,
        name=data['name'],
        gender=data['gender'],
        birth_date=data['birth_date'],
        phone=data['phone'],
        address=data['address'],
        email=data['email'],
        postal_code=data['postal_code'],
        emergency_contact_name=data.get('emergency_contact_name', ''),
        emergency_relation=data.get('emergency_relation', ''),
        emergency_address=data.get('emergency_address', ''),
        emergency_phone=data.get('emergency_phone', ''),
        adult_count=data['adult_count'],
        child_count=data['child_count'],
        total_price=total_price,
        deposit_ratio=ratio,
        deposit_amount=deposit_amount,
        created_by=request.user,
    )

    # Create applicant as first participant
    Participant.objects.create(
        application=application,
        name=data['name'],
        gender=data['gender'],
        birth_date=data['birth_date'],
        phone=data['phone'],
        address=data['address'],
        email=data['email'],
        postal_code=data['postal_code'],
        is_applicant=True,
    )

    return Response(ApplicationDetailSerializer(application).data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def application_detail(request, pk):
    try:
        app = Application.objects.select_related('tour_group__route').get(pk=pk)
    except Application.DoesNotExist:
        return Response({'error': '申请不存在'}, status=status.HTTP_404_NOT_FOUND)
    return Response(ApplicationDetailSerializer(app).data)


@api_view(['POST'])
def application_pay_deposit(request, pk):
    err = check_receptionist(request.user)
    if err: return err
    try:
        app = Application.objects.get(pk=pk)
    except Application.DoesNotExist:
        return Response({'error': '申请不存在'}, status=status.HTTP_404_NOT_FOUND)

    if app.deposit_paid:
        return Response({'error': '订金已支付'}, status=status.HTTP_400_BAD_REQUEST)

    app.deposit_paid = True
    app.deposit_paid_at = timezone.now()
    app.save()
    return Response({'message': '订金支付已记录'})


@api_view(['POST'])
def application_add_participants(request, pk):
    err = check_receptionist(request.user)
    if err: return err
    try:
        app = Application.objects.get(pk=pk)
    except Application.DoesNotExist:
        return Response({'error': '申请不存在'}, status=status.HTTP_404_NOT_FOUND)

    ser = ParticipantBatchSerializer(data=request.data)
    ser.is_valid(raise_exception=True)

    created = []
    for p_data in ser.validated_data['participants']:
        # Skip if applicant already exists with same name
        p = Participant.objects.create(
            application=app,
            name=p_data['name'],
            gender=p_data.get('gender', ''),
            birth_date=p_data.get('birth_date'),
            phone=p_data.get('phone', ''),
            address=p_data.get('address', ''),
            email=p_data.get('email', ''),
            postal_code=p_data.get('postal_code', ''),
            is_applicant=False,
        )
        created.append(p)

    return Response(ParticipantSerializer(created, many=True).data, status=status.HTTP_201_CREATED)


@api_view(['PUT'])
def participant_update(request, pk):
    err = check_receptionist(request.user)
    if err: return err
    try:
        p = Participant.objects.get(pk=pk)
    except Participant.DoesNotExist:
        return Response({'error': '参加者不存在'}, status=status.HTTP_404_NOT_FOUND)

    ser = ParticipantSerializer(p, data=request.data, partial=True)
    ser.is_valid(raise_exception=True)
    ser.save()
    return Response(ser.data)


@api_view(['POST'])
def application_complete(request, pk):
    err = check_receptionist(request.user)
    if err: return err
    try:
        app = Application.objects.get(pk=pk)
    except Application.DoesNotExist:
        return Response({'error': '申请不存在'}, status=status.HTTP_404_NOT_FOUND)

    if app.status != 'pending_participants':
        return Response({'error': '当前状态不可完成'}, status=status.HTTP_400_BAD_REQUEST)

    # Check all participants are entered (must match adult_count + child_count)
    active_count = app.participants.filter(status='active').count()
    expected = app.adult_count + app.child_count
    if active_count < expected:
        return Response({'error': f'尚有{expected - active_count}名参加者未录入'}, status=status.HTTP_400_BAD_REQUEST)

    app.status = 'completed'
    app.save()
    return Response({'message': '申请已完成'})
