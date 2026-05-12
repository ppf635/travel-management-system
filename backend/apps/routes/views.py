from datetime import datetime
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Route, PriceHistory
from .serializers import RouteSerializer, PriceHistorySerializer


def check_route_manager(user):
    if user.role != 'route_manager':
        return Response({'error': '仅路线管理员工可操作'}, status=status.HTTP_403_FORBIDDEN)
    return None


@api_view(['GET', 'POST'])
def route_list(request):
    if request.method == 'GET':
        qs = Route.objects.all()
        if not request.user.role == 'route_manager':
            qs = qs.filter(is_active=True, price_published=True)
        serializer = RouteSerializer(qs, many=True)
        return Response(serializer.data)

    err = check_route_manager(request.user)
    if err: return err

    serializer = RouteSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    route = serializer.save()

    PriceHistory.objects.create(
        route=route,
        adult_price=route.adult_price,
        child_price=route.child_price,
        discount_info=route.discount_info,
    )
    return Response(RouteSerializer(route).data, status=status.HTTP_201_CREATED)


@api_view(['GET', 'PUT'])
def route_detail(request, pk):
    try:
        route = Route.objects.get(pk=pk)
    except Route.DoesNotExist:
        return Response({'error': '路线不存在'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(RouteSerializer(route).data)

    err = check_route_manager(request.user)
    if err: return err

    serializer = RouteSerializer(route, data=request.data, partial=True)
    serializer.is_valid(raise_exception=True)

    old_price = (route.adult_price, route.child_price, route.discount_info)
    updated = serializer.save()
    new_price = (updated.adult_price, updated.child_price, updated.discount_info)

    if old_price != new_price and not route.price_published:
        # Update the latest unpublished price history, or create new one
        last = PriceHistory.objects.filter(route=route, published_at__isnull=True).first()
        if last:
            last.adult_price = updated.adult_price
            last.child_price = updated.child_price
            last.discount_info = updated.discount_info
            last.save()
        else:
            PriceHistory.objects.create(
                route=route,
                adult_price=updated.adult_price,
                child_price=updated.child_price,
                discount_info=updated.discount_info,
            )
        updated.price_published = False
        updated.save()

    return Response(RouteSerializer(updated).data)


@api_view(['PATCH'])
def route_deactivate(request, pk):
    err = check_route_manager(request.user)
    if err: return err
    try:
        route = Route.objects.get(pk=pk)
    except Route.DoesNotExist:
        return Response({'error': '路线不存在'}, status=status.HTTP_404_NOT_FOUND)
    route.is_active = False
    route.save()
    return Response({'message': '路线已停用'})


@api_view(['POST'])
def route_publish_price(request, pk):
    err = check_route_manager(request.user)
    if err: return err
    try:
        route = Route.objects.get(pk=pk)
    except Route.DoesNotExist:
        return Response({'error': '路线不存在'}, status=status.HTTP_404_NOT_FOUND)

    route.price_published = True
    route.save()

    ph = PriceHistory.objects.filter(route=route, published_at__isnull=True).first()
    if ph:
        ph.published_at = timezone.now()
        ph.save()

    return Response({'message': '价格已公开'})


@api_view(['GET'])
def route_price_history(request, pk):
    qs = PriceHistory.objects.filter(route_id=pk)
    return Response(PriceHistorySerializer(qs, many=True).data)
