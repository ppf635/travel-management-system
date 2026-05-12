from rest_framework import serializers
from .models import Cancellation


class CancellationSerializer(serializers.ModelSerializer):
    applicant_name = serializers.CharField(source='application.name', read_only=True)
    participant_name = serializers.CharField(source='participant.name', read_only=True, default='')

    class Meta:
        model = Cancellation
        fields = '__all__'


class CreateCancellationSerializer(serializers.Serializer):
    application_id = serializers.IntegerField()
    participant_id = serializers.IntegerField(required=False, allow_null=True)
    new_applicant_participant_id = serializers.IntegerField(required=False, allow_null=True)
