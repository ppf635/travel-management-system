from rest_framework import serializers
from .models import Application, Participant


class ParticipantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Participant
        fields = ['id', 'name', 'gender', 'birth_date', 'phone', 'address',
                  'email', 'postal_code', 'is_applicant', 'status']


class ApplicationListSerializer(serializers.ModelSerializer):
    tour_group_code = serializers.CharField(source='tour_group.code', read_only=True)
    route_name = serializers.CharField(source='tour_group.route.name', read_only=True)
    departure_date = serializers.DateField(source='tour_group.departure_date', read_only=True)
    participant_count = serializers.SerializerMethodField()

    class Meta:
        model = Application
        fields = ['id', 'tour_group', 'tour_group_code', 'route_name', 'departure_date',
                  'name', 'phone', 'adult_count', 'child_count', 'total_price',
                  'deposit_amount', 'deposit_paid', 'status',
                  'participant_count', 'created_at']

    def get_participant_count(self, obj):
        return obj.participants.filter(status='active').count()


class ApplicationDetailSerializer(serializers.ModelSerializer):
    tour_group_code = serializers.CharField(source='tour_group.code', read_only=True)
    route_name = serializers.CharField(source='tour_group.route.name', read_only=True)
    departure_date = serializers.DateField(source='tour_group.departure_date', read_only=True)
    participants = ParticipantSerializer(many=True, read_only=True)
    balance_amount = serializers.SerializerMethodField()

    class Meta:
        model = Application
        fields = '__all__'

    def get_balance_amount(self, obj):
        return obj.total_price - (obj.deposit_amount if obj.deposit_paid else 0)


class CreateApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ['tour_group', 'name', 'gender', 'birth_date', 'phone', 'address',
                  'email', 'postal_code', 'emergency_contact_name', 'emergency_relation',
                  'emergency_address', 'emergency_phone', 'adult_count', 'child_count']


class ParticipantBatchSerializer(serializers.Serializer):
    participants = ParticipantSerializer(many=True)
