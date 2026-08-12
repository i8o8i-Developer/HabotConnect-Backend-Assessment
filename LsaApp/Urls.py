# Business Routing Dispatcher For LsaApp API Endpoints
from django.urls import path
from .Views import BookingCreateAPIView, LsaSearchAPIView, PaymentWebhookAPIView

# URL Patterns Registry Mapping REST Endpoints To View Controllers
urlpatterns = [
    # Endpoint Path For Booking Session Reservation Creation
    path('bookings/', BookingCreateAPIView.as_view(), name='booking-create'),

    # Endpoint Path For Optimized Learning Support Assistant Skill Search
    path('lsas/search/', LsaSearchAPIView.as_view(), name='lsa-search'),

    # Endpoint Path For External Payment Gateway Event Webhook Notifications
    path('payments/webhook/', PaymentWebhookAPIView.as_view(), name='payment-webhook'),
]
