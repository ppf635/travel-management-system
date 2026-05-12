from rest_framework import serializers
from .models import Route, PriceHistory


class PriceHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = PriceHistory
        fields = ['id', 'adult_price', 'child_price', 'discount_info', 'published_at', 'changed_at']


class RouteSerializer(serializers.ModelSerializer):
    price_history = PriceHistorySerializer(many=True, read_only=True)

    class Meta:
        model = Route
        fields = ['id', 'name', 'description', 'is_active', 'adult_price',
                  'child_price', 'discount_info', 'price_published',
                  'price_history', 'created_at', 'updated_at']
        read_only_fields = ['price_published', 'created_at', 'updated_at']
