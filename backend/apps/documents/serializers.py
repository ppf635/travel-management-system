from rest_framework import serializers
from .models import BalanceNotice, FinancialExport


class BalanceNoticeSerializer(serializers.ModelSerializer):
    applicant_name = serializers.CharField(source='application.name', read_only=True)
    tour_group_code = serializers.CharField(source='application.tour_group.code', read_only=True)
    route_name = serializers.CharField(source='application.tour_group.route.name', read_only=True)
    departure_date = serializers.DateField(source='application.tour_group.departure_date', read_only=True)
    total_price = serializers.DecimalField(source='application.total_price', max_digits=10, decimal_places=2, read_only=True)
    deposit_paid = serializers.DecimalField(source='application.deposit_amount', max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = BalanceNotice
        fields = ['id', 'application', 'applicant_name', 'tour_group_code', 'route_name',
                  'departure_date', 'notice_code', 'balance_amount', 'total_price',
                  'deposit_paid', 'due_date', 'generated_at', 'printed_at', 'is_paid', 'paid_at']


class FinancialExportSerializer(serializers.ModelSerializer):
    class Meta:
        model = FinancialExport
        fields = '__all__'
