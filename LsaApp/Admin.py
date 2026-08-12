# Django Administration Portal Configuration Engine Module
from django.contrib import admin
from .Models import Skill, Parent, LsaProfile, BookingRequest, Payment

# Admin Interface Configuration For Skill Entity
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'description']
    search_fields = ['name']


# Admin Interface Configuration For Parent Account Profile
@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'phone', 'created_at']
    search_fields = ['name', 'email']


# Admin Interface Configuration For Learning Support Assistant Profile
@admin.register(LsaProfile)
class LsaProfileAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'hourly_rate', 'is_available', 'created_at']
    search_fields = ['name']
    list_filter = ['is_available', 'skills']


# Admin Interface Configuration For Booking Request Session
@admin.register(BookingRequest)
class BookingRequestAdmin(admin.ModelAdmin):
    list_display = ['id', 'parent', 'lsa', 'start_time', 'end_time', 'status', 'created_at']
    list_filter = ['status', 'start_time']
    search_fields = ['parent__name', 'lsa__name']


# Admin Interface Configuration For Payment Transaction Record
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['id', 'booking', 'amount', 'status', 'transaction_id', 'created_at']
    list_filter = ['status']
    search_fields = ['transaction_id', 'booking__id']
