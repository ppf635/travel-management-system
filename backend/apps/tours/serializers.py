from django.db.models import Sum
from rest_framework import serializers
from .models import TourGroup


class TourGroupSerializer(serializers.ModelSerializer):
    route_name = serializers.CharField(source='route.name', read_only=True)
    current_count = serializers.SerializerMethodField()

    class Meta:
        model = TourGroup
        fields = ['id', 'route', 'route_name', 'code', 'departure_date',
                  'application_deadline', 'max_capacity', 'adult_price',
                  'child_price', 'discount_info', 'status',
                  'current_count', 'created_at', 'updated_at']

    def get_current_count(self, obj):
        from apps.applications.models import Application
        total = Application.objects.filter(
            tour_group=obj,
            status__in=['pending_participants', 'completed']
        ).aggregate(
            a=Sum('adult_count'),
            c=Sum('child_count'),
        )
        return {
            'adult': total['a'] or 0,
            'child': total['c'] or 0,
            'total': (total['a'] or 0) + (total['c'] or 0),
        }
