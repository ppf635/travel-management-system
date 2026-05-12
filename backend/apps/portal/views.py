from datetime import date
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from apps.tours.models import TourGroup
from apps.tours.serializers import TourGroupSerializer
from apps.routes.models import Route
from apps.routes.serializers import RouteSerializer
from apps.applications.models import Application, Participant
from apps.applications.serializers import (
    ApplicationDetailSerializer, ParticipantSerializer, CreateApplicationSerializer,
)
from apps.applications.utils import calc_deposit_ratio
from apps.documents.models import BalanceNotice
from apps.documents.serializers import BalanceNoticeSerializer


# ── 公开浏览 ──

@api_view(['GET'])
@permission_classes([AllowAny])
def public_routes(request):
    qs = Route.objects.filter(is_active=True, price_published=True)
    return Response(RouteSerializer(qs, many=True).data)


@api_view(['GET'])
@permission_classes([AllowAny])
def public_tour_groups(request):
    qs = TourGroup.objects.select_related('route').filter(status='open')
    code = request.query_params.get('code')
    if code:
        qs = qs.filter(code__icontains=code)
    route_id = request.query_params.get('route')
    if route_id:
        qs = qs.filter(route_id=route_id)
    dep = request.query_params.get('departure_date')
    if dep:
        qs = qs.filter(departure_date=dep)
    return Response(TourGroupSerializer(qs, many=True).data)


@api_view(['GET'])
@permission_classes([AllowAny])
def public_tour_group_detail(request, pk):
    try:
        tg = TourGroup.objects.select_related('route').get(pk=pk, status='open')
    except TourGroup.DoesNotExist:
        return Response({'error': '旅游团不存在或已关闭'}, status=status.HTTP_404_NOT_FOUND)
    return Response(TourGroupSerializer(tg).data)


# ── 在线申请 ──

@api_view(['POST'])
@permission_classes([AllowAny])
def public_create_application(request):
    ser = CreateApplicationSerializer(data=request.data)
    ser.is_valid(raise_exception=True)
    data = ser.validated_data
    tg = data['tour_group']

    if tg.status != 'open':
        return Response({'error': '该旅游团当前不可报名'}, status=status.HTTP_400_BAD_REQUEST)

    if date.today() > tg.application_deadline:
        return Response({'error': '已超过申请截止日期'}, status=status.HTTP_400_BAD_REQUEST)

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

    total_price = data['adult_count'] * tg.adult_price + data['child_count'] * tg.child_price
    ratio = calc_deposit_ratio(tg.departure_date)
    deposit_amount = total_price * ratio

    application = Application.objects.create(
        tour_group=tg,
        name=data['name'], gender=data['gender'], birth_date=data['birth_date'],
        phone=data['phone'], address=data['address'],
        email=data['email'], postal_code=data['postal_code'],
        emergency_contact_name=data.get('emergency_contact_name', ''),
        emergency_relation=data.get('emergency_relation', ''),
        emergency_address=data.get('emergency_address', ''),
        emergency_phone=data.get('emergency_phone', ''),
        adult_count=data['adult_count'], child_count=data['child_count'],
        total_price=total_price, deposit_ratio=ratio, deposit_amount=deposit_amount,
        created_by=None,
    )
    Participant.objects.create(
        application=application,
        name=data['name'], gender=data['gender'], birth_date=data['birth_date'],
        phone=data['phone'], address=data['address'],
        email=data['email'], postal_code=data['postal_code'],
        is_applicant=True,
    )

    return Response({
        'id': application.id,
        'name': application.name,
        'tour_group_code': tg.code,
        'route_name': tg.route.name,
        'departure_date': str(tg.departure_date),
        'total_price': str(total_price),
        'deposit_amount': str(deposit_amount),
        'deposit_ratio': str(ratio),
        'message': '申请已提交，请尽快支付订金。您的申请ID请妥善保存。',
    }, status=status.HTTP_201_CREATED)


# ── 查询我的申请 ──

@api_view(['POST'])
@permission_classes([AllowAny])
def public_lookup_application(request):
    app_id = request.data.get('application_id')
    name = request.data.get('name', '')
    if not app_id:
        return Response({'error': '请输入申请ID'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        app = Application.objects.select_related('tour_group__route').get(pk=app_id)
    except Application.DoesNotExist:
        return Response({'error': '申请不存在'}, status=status.HTTP_404_NOT_FOUND)

    if name and app.name != name:
        return Response({'error': '申请人姓名不匹配'}, status=status.HTTP_403_FORBIDDEN)

    # Get balance notices
    notices = BalanceNotice.objects.filter(application=app)

    data = ApplicationDetailSerializer(app).data
    data['balance_notices'] = BalanceNoticeSerializer(notices, many=True).data
    return Response(data)


# ── 在线录入参加者 ──

@api_view(['POST'])
@permission_classes([AllowAny])
def public_add_participants(request, pk):
    try:
        app = Application.objects.get(pk=pk)
    except Application.DoesNotExist:
        return Response({'error': '申请不存在'}, status=status.HTTP_404_NOT_FOUND)

    if app.status != 'pending_participants':
        return Response({'error': '当前状态不可录入'}, status=status.HTTP_400_BAD_REQUEST)

    participants_data = request.data.get('participants', [])
    created = []
    for p_data in participants_data:
        p = Participant.objects.create(
            application=app,
            name=p_data.get('name', ''),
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


# ── 在线完成申请 ──

@api_view(['POST'])
@permission_classes([AllowAny])
def public_complete_application(request, pk):
    try:
        app = Application.objects.get(pk=pk)
    except Application.DoesNotExist:
        return Response({'error': '申请不存在'}, status=status.HTTP_404_NOT_FOUND)

    if app.status != 'pending_participants':
        return Response({'error': '当前状态不可完成'}, status=status.HTTP_400_BAD_REQUEST)

    active_count = app.participants.filter(status='active').count()
    expected = app.adult_count + app.child_count
    if active_count < expected:
        return Response({'error': f'尚有{expected - active_count}名参加者未录入'},
                        status=status.HTTP_400_BAD_REQUEST)

    app.status = 'completed'
    app.save()
    return Response({'message': '申请已完成，后续流程将由旅行社处理。'})
