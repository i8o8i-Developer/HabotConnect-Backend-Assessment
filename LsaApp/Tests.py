# Automated Unit Test Suite For Learning Support Assistant Platform API
import pytest
from datetime import timedelta
from django.utils import timezone
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from unittest.mock import patch, MagicMock

from .Models import Skill, Parent, LsaProfile, BookingRequest, Payment
from .Services import ExternalPaymentGatewayService


# Automated Integration Test Suite Class For HabotConnect REST Endpoints
class HabotBackendAPITestSuite(APITestCase):

    # Set Up Database Fixture Data Before Running Test Methods
    def setUp(self):
        # Create Sample Skill Entity Instances
        self.skill_autism = Skill.objects.create(
            name="Autism Support",
            description="Specialized Behavioural Support For Autistic Children"
        )
        self.skill_dyslexia = Skill.objects.create(
            name="Dyslexia Assistance",
            description="Reading Comprehension And Phonated Assistance"
        )

        # Create Sample Parent Account Instance
        self.parent = Parent.objects.create(
            name="Sarah Jenkins",
            email="sarah.jenkins@example.com",
            phone="+1-555-0192"
        )

        # Create Sample Learning Support Assistant Profile Instances
        self.lsa_1 = LsaProfile.objects.create(
            name="Alexander Wright",
            bio="Certified Special Needs Educator With 7 Years Experience",
            hourly_rate=45.00,
            is_available=True
        )
        self.lsa_1.skills.add(self.skill_autism, self.skill_dyslexia)

        self.lsa_2 = LsaProfile.objects.create(
            name="Emily Watson",
            bio="Pediatric Behavioral Therapist Specializing In Speech",
            hourly_rate=50.00,
            is_available=True
        )
        self.lsa_2.skills.add(self.skill_dyslexia)

        # Define Base Datetime Range Timestamps
        self.now = timezone.now() + timedelta(days=1)
        self.start_time_1 = self.now.replace(hour=10, minute=0, second=0, microsecond=0)
        self.end_time_1 = self.start_time_1 + timedelta(hours=2)

        self.start_time_2 = self.now.replace(hour=14, minute=0, second=0, microsecond=0)
        self.end_time_2 = self.start_time_2 + timedelta(hours=2)

    # Test 1: Successful Booking Creation Endpoint
    @patch.object(ExternalPaymentGatewayService, 'ProcessPaymentTransaction')
    def test_booking_creation_success(self, mock_payment_service):
        mock_payment_service.return_value = {
            "Success": True,
            "Status": "SUCCESS",
            "TransactionId": "TXN-TEST-1001",
            "Message": "Payment Dispatched Successfully"
        }

        url = reverse('booking-create')
        payload = {
            "parent": self.parent.id,
            "lsa": self.lsa_1.id,
            "start_time": self.start_time_1.isoformat(),
            "end_time": self.end_time_1.isoformat()
        }

        response = self.client.post(url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(BookingRequest.objects.count(), 1)

        booking = BookingRequest.objects.first()
        self.assertEqual(booking.status, BookingRequest.STATUS_PENDING)
        self.assertEqual(Payment.objects.count(), 1)

    # Test 2: Double Booking Validation Rejection (Poka-Yoke Rule)
    def test_overlapping_booking_prevention(self):
        # Create Pre-Existing Active Booking Session
        BookingRequest.objects.create(
            parent=self.parent,
            lsa=self.lsa_1,
            start_time=self.start_time_1,
            end_time=self.end_time_1,
            status=BookingRequest.STATUS_CONFIRMED
        )

        url = reverse('booking-create')
        # Define Overlapping Datetime Range Window Payload
        overlapping_start = self.start_time_1 + timedelta(minutes=30)
        overlapping_end = self.end_time_1 + timedelta(minutes=30)

        payload = {
            "parent": self.parent.id,
            "lsa": self.lsa_1.id,
            "start_time": overlapping_start.isoformat(),
            "end_time": overlapping_end.isoformat()
        }

        response = self.client.post(url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Double Booking Rejection", str(response.data))

    # Test 3: High Performance LSA Search Query Optimization
    def test_lsa_search_optimization_and_filtering(self):
        url = reverse('lsa-search')

        # Test Search Filter By Skill Name Query Parameter
        response = self.client.get(f"{url}?skill=Autism")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["Count"], 1)
        self.assertEqual(response.data["Assistants"][0]["name"], "Alexander Wright")

        # Test Query Count Performance Optimization (N+1 Avoidance Check)
        with self.assertNumQueries(3):
            res = self.client.get(url)
            self.assertEqual(res.status_code, status.HTTP_200_OK)

    # Test 4: Payment Webhook Dynamic Transition To Success State
    def test_payment_webhook_success_transition(self):
        booking = BookingRequest.objects.create(
            parent=self.parent,
            lsa=self.lsa_1,
            start_time=self.start_time_1,
            end_time=self.end_time_1,
            status=BookingRequest.STATUS_PENDING
        )

        url = reverse('payment-webhook')
        webhook_payload = {
            "booking_id": booking.id,
            "status": "SUCCESS",
            "transaction_id": "TXN-WEBHOOK-9988"
        }

        response = self.client.post(url, webhook_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        booking.refresh_from_db()
        self.assertEqual(booking.status, BookingRequest.STATUS_CONFIRMED)
        payment = Payment.objects.get(booking=booking)
        self.assertEqual(payment.status, Payment.STATUS_SUCCESS)

    # Test 5: Payment Webhook Dynamic Transition To Failure State
    def test_payment_webhook_failure_transition(self):
        booking = BookingRequest.objects.create(
            parent=self.parent,
            lsa=self.lsa_2,
            start_time=self.start_time_2,
            end_time=self.end_time_2,
            status=BookingRequest.STATUS_PENDING
        )

        url = reverse('payment-webhook')
        webhook_payload = {
            "booking_id": booking.id,
            "status": "FAILURE",
            "transaction_id": "TXN-WEBHOOK-9989"
        }

        response = self.client.post(url, webhook_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        booking.refresh_from_db()
        self.assertEqual(booking.status, BookingRequest.STATUS_FAILED)

    # Test 6: External Payment Gateway Network Service Call Integration
    @patch('requests.post')
    def test_third_party_service_integration(self, mock_requests_post):
        mock_response = MagicMock()
        mock_response.raise_for_status.return_value = None
        mock_requests_post.return_value = mock_response

        result = ExternalPaymentGatewayService.ProcessPaymentTransaction(
            booking_id=101,
            amount=50.00
        )
        self.assertTrue(result["Success"])
        self.assertEqual(result["Status"], "SUCCESS")
