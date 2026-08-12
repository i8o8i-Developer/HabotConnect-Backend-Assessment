# RESTful API Endpoint Controllers Engine Layer
import logging
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Prefetch, Q
from django.db import transaction

from .Models import Skill, Parent, LsaProfile, BookingRequest, Payment
from .Serializers import (
    SkillSerializer,
    ParentSerializer,
    LsaProfileSerializer,
    BookingRequestSerializer,
    PaymentWebhookSerializer
)
from .Services import ExternalPaymentGatewayService

# Initialize System Logger Instance For Controllers Layer
logger = logging.getLogger(__name__)


# API Endpoint Controller For Booking Session Creation
class BookingCreateAPIView(APIView):
    # Handle POST Request Payload Input Validation And Session Reservation Creation
    def post(self, request, *args, **kwargs):
        logger.info("Received Incoming Booking Creation Request Payload")
        serializer = BookingRequestSerializer(data=request.data)

        if not serializer.is_valid():
            logger.warning(f"Booking Payload Validation Error Failure: {serializer.errors}")
            return Response({
                "Message": "Booking Request Input Validation Failed",
                "Errors": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        # Atomic Database Transaction Execution For Booking And Payment Registration
        with transaction.atomic():
            booking_instance = serializer.save()
            logger.info(f"Booking Request Session Identified #{booking_instance.id} Created With Status {booking_instance.status}")

            # Trigger Third Party External Gateway Service Call
            payment_result = ExternalPaymentGatewayService.ProcessPaymentTransaction(
                booking_id=booking_instance.id,
                amount=booking_instance.lsa.hourly_rate
            )

            # Generate Corresponding Initial Payment Record In System Database
            transaction_id = payment_result.get("TransactionId") or f"TXN-PENDING-{booking_instance.id}"
            Payment.objects.create(
                booking=booking_instance,
                amount=booking_instance.lsa.hourly_rate,
                status=Payment.STATUS_PENDING,
                transaction_id=transaction_id
            )

        output_serializer = BookingRequestSerializer(booking_instance)
        return Response({
            "Message": "Booking Request Successfully Created And Pending Payment Confirmation",
            "Booking": output_serializer.data,
            "GatewayDispatch": payment_result
        }, status=status.HTTP_201_CREATED)


# API Endpoint Controller For Learning Support Assistant Search Filtering (Fixes N+1 Query Problem)
class LsaSearchAPIView(APIView):
    # Handle GET Request Query Parameters Filtering By Skills With Eager Loading Optimizations
    def get(self, request, *args, **kwargs):
        skill_param = request.query_params.get('skill', None)
        logger.info(f"Executing LSA Search Request Filter Parameter: {skill_param}")

        # Solve N+1 Database Problem Using Prefetch Related Eager Relational Loading
        # Exactly 1 Query For LSAs And 1 Query For Related Skill Entities
        queryset = LsaProfile.objects.filter(is_available=True).prefetch_related(
            'skills',
            Prefetch(
                'booking_requests',
                queryset=BookingRequest.objects.filter(
                    status__in=[BookingRequest.STATUS_PENDING, BookingRequest.STATUS_CONFIRMED]
                )
            )
        )

        if skill_param:
            # Filter Queryset By Skill Name (Case Insensitive Title Lookup)
            queryset = queryset.filter(skills__name__icontains=skill_param).distinct()

        serializer = LsaProfileSerializer(queryset, many=True)
        return Response({
            "Message": "Learning Support Assistants Retrieved Successfully",
            "Count": len(serializer.data),
            "Assistants": serializer.data
        }, status=status.HTTP_200_OK)


# API Endpoint Controller For Payment Gateway Webhook Events
class PaymentWebhookAPIView(APIView):
    # Handle Webhook Notification Events For Payment Status Dynamic Transitions
    def post(self, request, *args, **kwargs):
        logger.info("Received Incoming Payment Gateway Webhook Signal Event")
        serializer = PaymentWebhookSerializer(data=request.data)

        if not serializer.is_valid():
            logger.warning(f"Payment Webhook Payload Validation Failed: {serializer.errors}")
            return Response({
                "Message": "Payment Webhook Payload Validation Error Encountered",
                "Errors": serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        booking_id = serializer.validated_data['booking_id']
        webhook_status = serializer.validated_data['status']
        transaction_id = serializer.validated_data.get('transaction_id', '')

        try:
            booking = BookingRequest.objects.get(id=booking_id)
        except BookingRequest.DoesNotExist:
            logger.error(f"Target Booking Reservation Identifier #{booking_id} Not Found")
            return Response({
                "Error": "Target Booking Reservation Record Does Not Exist In System Database"
            }, status=status.HTTP_404_NOT_FOUND)

        # Transition Booking And Payment State Dynamically Based On Event Result Code
        with transaction.atomic():
            payment_record, created = Payment.objects.get_or_create(
                booking=booking,
                defaults={
                    'amount': booking.lsa.hourly_rate,
                    'transaction_id': transaction_id or f"TXN-WEBHOOK-{booking_id}",
                    'status': Payment.STATUS_PENDING
                }
            )

            if webhook_status == 'SUCCESS':
                booking.status = BookingRequest.STATUS_CONFIRMED
                payment_record.status = Payment.STATUS_SUCCESS
                if transaction_id:
                    payment_record.transaction_id = transaction_id
                booking.save()
                payment_record.save()
                logger.info(f"Booking #{booking_id} Successfully Transitioned To Status CONFIRMED")
                return Response({
                    "Message": "Payment Event Processed. Booking Status Successfully Transitioned To Confirmed",
                    "BookingId": booking.id,
                    "BookingStatus": booking.status,
                    "PaymentStatus": payment_record.status
                }, status=status.HTTP_200_OK)

            elif webhook_status == 'FAILURE':
                booking.status = BookingRequest.STATUS_FAILED
                payment_record.status = Payment.STATUS_FAILURE
                if transaction_id:
                    payment_record.transaction_id = transaction_id
                booking.save()
                payment_record.save()
                logger.info(f"Booking #{booking_id} Transitioned To Status FAILED Due To Payment Failure")
                return Response({
                    "Message": "Payment Event Processed. Booking Status Transitioned To Failed",
                    "BookingId": booking.id,
                    "BookingStatus": booking.status,
                    "PaymentStatus": payment_record.status
                }, status=status.HTTP_200_OK)
