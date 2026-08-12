# Data Transfer Serializers For Restful API Request Payload Validation
from rest_framework import serializers
from django.utils import timezone
from .Models import Skill, Parent, LsaProfile, BookingRequest, Payment

# Serializer Representation For Skill Entity Model
class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ['id', 'name', 'description']


# Serializer Representation For Parent Entity Model
class ParentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Parent
        fields = ['id', 'name', 'email', 'phone', 'created_at']


# Serializer Representation For Learning Support Assistant Entity Model
class LsaProfileSerializer(serializers.ModelSerializer):
    skills = SkillSerializer(many=True, read_only=True)
    skill_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Skill.objects.all(),
        write_only=True,
        source='skills',
        required=False
    )

    class Meta:
        model = LsaProfile
        fields = ['id', 'name', 'bio', 'hourly_rate', 'is_available', 'skills', 'skill_ids', 'created_at']


# Serializer Representation For Booking Request Entity Model With Overlap Validation
class BookingRequestSerializer(serializers.ModelSerializer):
    parent_details = ParentSerializer(source='parent', read_only=True)
    lsa_details = LsaProfileSerializer(source='lsa', read_only=True)

    class Meta:
        model = BookingRequest
        fields = [
            'id',
            'parent',
            'parent_details',
            'lsa',
            'lsa_details',
            'start_time',
            'end_time',
            'status',
            'created_at'
        ]
        read_only_fields = ['id', 'status', 'created_at']

    # Validate Booking Payload Parameters And Check Overlapping Time Ranges
    def validate(self, data):
        start_time = data.get('start_time')
        end_time = data.get('end_time')
        lsa = data.get('lsa')

        # Check Logical Datetime Sequence Rule
        if start_time and end_time and start_time >= end_time:
            raise serializers.ValidationError({
                "Error": "Invalid Datetime Sequence. Session Start Time Must Be Strictly Earlier Than End Time."
            })

        # Check Historical Datetime Constraint Rule
        if start_time and start_time < timezone.now():
            raise serializers.ValidationError({
                "Error": "Invalid Booking Datetime. Cannot Reserve Sessions In The Past."
            })

        # Overlapping Double Booking Prevention Validation Rule (Poka-Yoke System)
        if lsa and start_time and end_time:
            overlapping_bookings = BookingRequest.objects.filter(
                lsa=lsa,
                status__in=[BookingRequest.STATUS_PENDING, BookingRequest.STATUS_CONFIRMED],
                start_time__lt=end_time,
                end_time__gt=start_time
            )
            if overlapping_bookings.exists():
                raise serializers.ValidationError({
                    "Error": "Double Booking Rejection. Overlapping Reserved Session Exists For Selected Learning Support Assistant."
                })

        return data


# Serializer Representation For Payment Gateway Webhook Payload Event
class PaymentWebhookSerializer(serializers.Serializer):
    booking_id = serializers.IntegerField(help_text="Target System Booking Identifier")
    status = serializers.ChoiceField(
        choices=['SUCCESS', 'FAILURE'],
        help_text="External Payment Gateway Result Event Code"
    )
    transaction_id = serializers.CharField(
        max_length=100,
        required=False,
        default="",
        help_text="External Transaction Reference Identifier Code"
    )
