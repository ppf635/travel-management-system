from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import TourGroup
from .serializers import TourGroupSerializer


def check_staff(user):
    if user.role not in ['route_manager', 'receptionist']:
        return Response({'error': '无权限'}, status=status.HTTP_403_FORBIDDEN)
    return None


@api_view(['GET', 'POST'])
def tour_group_list(request):
    if request.method == 'GET':
        qs = TourGroup.objects.select_related('route').all()
        # filters
        route_id = request.query_params.get('route')
        if route_id:
            qs = qs.filter(route_id=route_id)
        status_filter = request.query_params.get('status')
        if status_filter:
            qs = qs.filter(status=status_filter)
        code = request.query_params.get('code')
        if code:
            qs = qs.filter(code__icontains=code)
        departure = request.query_params.get('departure_date')
        if departure:
            qs = qs.filter(departure_date=departure)

        serializer = TourGroupSerializer(qs, many=True)
        return Response(serializer.data)

    err = check_staff(request.user)
    if err: return err

    serializer = TourGroupSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['GET', 'PUT'])
def tour_group_detail(request, pk):
    try:
        tg = TourGroup.objects.select_related('route').get(pk=pk)
    except TourGroup.DoesNotExist:
        return Response({'error': '旅游团不存在'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(TourGroupSerializer(tg).data)

    err = check_staff(request.user)
    if err: return err

    serializer = TourGroupSerializer(tg, data=request.data, partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data)


@api_view(['PATCH'])
def tour_group_cancel(request, pk):
    err = check_staff(request.user)
    if err: return err
    try:
        tg = TourGroup.objects.get(pk=pk)
    except TourGroup.DoesNotExist:
        return Response({'error': '旅游团不存在'}, status=status.HTTP_404_NOT_FOUND)
    tg.status = 'cancelled'
    tg.save()
    return Response({'message': '旅游团已取消'})
