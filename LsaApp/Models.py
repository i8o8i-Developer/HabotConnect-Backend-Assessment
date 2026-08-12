# Database Model Definitions For Learning Support Assistant Management Engine
from django.db import models

# Skill Specialization Entity Model
class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="Skill Specialization Name Title")
    description = models.TextField(blank=True, default="", help_text="Skill Detailed Description Text")

    class Meta:
        verbose_name = "Skill Specialization"
        verbose_name_plural = "Skill Specializations"
        ordering = ['name']

    def __str__(self):
        return f"Skill Specialization Entity: {self.name}"


# Parent Account Entity Model
class Parent(models.Model):
    name = models.CharField(max_length=255, help_text="Full Legal Name Of Parent Account Holder")
    email = models.EmailField(unique=True, help_text="Primary Electronic Mail Contact Address")
    phone = models.CharField(max_length=20, blank=True, default="", help_text="Primary Telephone Contact Number")
    created_at = models.DateTimeField(auto_now_add=True, help_text="Record Timestamp Creation Date")

    class Meta:
        verbose_name = "Parent Profile Account"
        verbose_name_plural = "Parent Profile Accounts"
        ordering = ['-created_at']

    def __str__(self):
        return f"Parent Account Profile: {self.name}"


# Learning Support Assistant Entity Model
class LsaProfile(models.Model):
    name = models.CharField(max_length=255, help_text="Full Name Of Learning Support Assistant")
    bio = models.TextField(blank=True, default="", help_text="Professional Biography Background Information")
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2, help_text="Hourly Service Rate Amount")
    skills = models.ManyToManyField(Skill, related_name='lsas', help_text="Associated Specialization Skill Sets")
    is_available = models.BooleanField(default=True, help_text="General Active Service Availability Status Flag")
    created_at = models.DateTimeField(auto_now_add=True, help_text="Record Creation Timestamp Value")

    class Meta:
        verbose_name = "Learning Support Assistant Profile"
        verbose_name_plural = "Learning Support Assistant Profiles"
        ordering = ['-created_at']

    def __str__(self):
        return f"Learning Support Assistant Profile: {self.name}"


# Booking Request Session Entity Model
class BookingRequest(models.Model):
    # Booking Status State Choices
    STATUS_PENDING = 'PENDING'
    STATUS_CONFIRMED = 'CONFIRMED'
    STATUS_FAILED = 'FAILED'
    STATUS_CANCELLED = 'CANCELLED'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending Payment Confirmation'),
        (STATUS_CONFIRMED, 'Booking Confirmed Active'),
        (STATUS_FAILED, 'Payment Verification Failed'),
        (STATUS_CANCELLED, 'Booking Reservation Cancelled'),
    ]

    parent = models.ForeignKey(Parent, on_delete=models.CASCADE, related_name='booking_requests', help_text="Associated Parent Account Entity")
    lsa = models.ForeignKey(LsaProfile, on_delete=models.CASCADE, related_name='booking_requests', help_text="Assigned Learning Support Assistant Entity")
    start_time = models.DateTimeField(help_text="Session Reserved Start Datetime Timestamp")
    end_time = models.DateTimeField(help_text="Session Reserved End Datetime Timestamp")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING, help_text="Current Lifecycle Booking Status Code")
    created_at = models.DateTimeField(auto_now_add=True, help_text="Booking Record Creation Timestamp")

    class Meta:
        verbose_name = "Booking Request Session"
        verbose_name_plural = "Booking Request Sessions"
        ordering = ['-start_time']
        indexes = [
            models.Index(fields=['lsa', 'start_time', 'end_time', 'status']),
        ]

    def __str__(self):
        return f"Booking Request #{self.id} For Assistant {self.lsa.name}"


# Payment Transaction Entity Model
class Payment(models.Model):
    # Payment Status Choices
    STATUS_PENDING = 'PENDING'
    STATUS_SUCCESS = 'SUCCESS'
    STATUS_FAILURE = 'FAILURE'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Payment Processing Pending'),
        (STATUS_SUCCESS, 'Payment Transaction Successful'),
        (STATUS_FAILURE, 'Payment Transaction Failed'),
    ]

    booking = models.OneToOneField(BookingRequest, on_delete=models.CASCADE, related_name='payment', help_text="Target Associated Booking Request Entity")
    amount = models.DecimalField(max_digits=10, decimal_places=2, help_text="Total Financial Payment Amount Charged")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING, help_text="Payment Gateway Status Resolution")
    transaction_id = models.CharField(max_length=100, unique=True, help_text="Unique Foreign Gateway Transaction Identifier Code")
    created_at = models.DateTimeField(auto_now_add=True, help_text="Transaction Log Creation Timestamp")

    class Meta:
        verbose_name = "Payment Transaction Log"
        verbose_name_plural = "Payment Transaction Logs"
        ordering = ['-created_at']

    def __str__(self):
        return f"Payment Transaction #{self.transaction_id} Status {self.status}"
