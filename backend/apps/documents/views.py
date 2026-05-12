from datetime import date, timedelta
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import BalanceNotice, FinancialExport
from .serializers import BalanceNoticeSerializer, FinancialExportSerializer
from apps.applications.models import Application
from apps.applications.utils import calc_due_date


def check_collector(user):
    if user.role != 'collector':
        return Response({'error': '仅催款员工可操作'}, status=status.HTTP_403_FORBIDDEN)
    return None


def check_accountant(user):
    if user.role != 'accountant':
        return Response({'error': '仅会计可操作'}, status=status.HTTP_403_FORBIDDEN)
    return None


@api_view(['GET'])
def balance_notice_list(request):
    qs = BalanceNotice.objects.select_related('application__tour_group__route').all()
    paid = request.query_params.get('is_paid')
    if paid is not None:
        qs = qs.filter(is_paid=paid.lower() == 'true')
    code = request.query_params.get('code')
    if code:
        qs = qs.filter(notice_code__icontains=code)
    serializer = BalanceNoticeSerializer(qs, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def balance_notice_generate(request):
    """Generate balance notices for applications completed yesterday"""
    err = check_collector(request.user)
    if err: return err

    yesterday = date.today() - timedelta(days=1)
    apps = Application.objects.filter(
        status='completed',
        updated_at__date=yesterday,
    ).exclude(
        balance_notices__isnull=False,
    )

    created = []
    for app in apps:
        balance = app.total_price - (app.deposit_amount if app.deposit_paid else 0)
        if balance <= 0:
            continue  # fully paid, skip

        # Generate notice code
        seq = BalanceNotice.objects.filter(generated_at__date=date.today()).count() + 1
        code = f'BN-{date.today().strftime("%Y%m%d")}-{seq:03d}'

        due_date = calc_due_date(app.tour_group.departure_date, date.today())

        bn = BalanceNotice.objects.create(
            application=app,
            notice_code=code,
            balance_amount=balance,
            due_date=due_date,
        )
        created.append(bn)

    return Response({
        'message': f'已生成 {len(created)} 张交款单',
        'count': len(created),
    })


@api_view(['POST'])
def balance_notice_print(request, pk):
    err = check_collector(request.user)
    if err: return err
    try:
        bn = BalanceNotice.objects.get(pk=pk)
    except BalanceNotice.DoesNotExist:
        return Response({'error': '交款单不存在'}, status=status.HTTP_404_NOT_FOUND)

    bn.printed_at = timezone.now()
    bn.printed_by = request.user
    bn.save()
    return Response({'message': '已标记为已打印'})


@api_view(['POST'])
def balance_notice_pay(request, pk):
    err = check_collector(request.user)
    if err: return err
    try:
        bn = BalanceNotice.objects.get(pk=pk)
    except BalanceNotice.DoesNotExist:
        return Response({'error': '交款单不存在'}, status=status.HTTP_404_NOT_FOUND)

    if bn.is_paid:
        return Response({'error': '已支付'}, status=status.HTTP_400_BAD_REQUEST)

    bn.is_paid = True
    bn.paid_at = timezone.now()
    bn.save()
    return Response({'message': '余额支付已记录'})


@api_view(['GET'])
def financial_export_list(request):
    err = check_accountant(request.user)
    if err: return err
    qs = FinancialExport.objects.all().order_by('-export_date')
    return Response(FinancialExportSerializer(qs, many=True).data)


@api_view(['GET'])
def financial_export_detail(request, pk):
    err = check_accountant(request.user)
    if err: return err
    try:
        fe = FinancialExport.objects.get(pk=pk)
    except FinancialExport.DoesNotExist:
        return Response({'error': '不存在'}, status=status.HTTP_404_NOT_FOUND)
    return Response(FinancialExportSerializer(fe).data)


@api_view(['POST'])
def financial_export_generate(request):
    err = check_accountant(request.user)
    if err: return err

    yesterday = date.today() - timedelta(days=1)
    applications = Application.objects.filter(
        deposit_paid=True,
        created_at__date=yesterday,
    )

    payments_data = []
    for app in applications:
        payments_data.append({
            'application_id': app.id,
            'applicant': app.name,
            'tour_group': app.tour_group.code,
            'deposit_amount': float(app.deposit_amount),
            'deposit_paid_at': app.deposit_paid_at.isoformat() if app.deposit_paid_at else None,
        })

    # Also include balance payments from yesterday
    balances = BalanceNotice.objects.filter(is_paid=True, paid_at__date=yesterday)
    for bn in balances:
        payments_data.append({
            'application_id': bn.application_id,
            'applicant': bn.application.name,
            'type': 'balance',
            'amount': float(bn.balance_amount),
            'paid_at': bn.paid_at.isoformat() if bn.paid_at else None,
        })

    fe = FinancialExport.objects.create(
        export_date=yesterday,
        data={'payments': payments_data, 'total_count': len(payments_data)},
    )
    return Response(FinancialExportSerializer(fe).data, status=status.HTTP_201_CREATED)
