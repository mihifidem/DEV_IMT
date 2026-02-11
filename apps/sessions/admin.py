from django.contrib import admin
from .models import Professional, SessionBooking


@admin.register(Professional)
class ProfessionalAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'accredited')


@admin.register(SessionBooking)
class SessionBookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'professional', 'session_type', 'scheduled_date', 'status', 'payment_status')
    list_filter = ('status', 'payment_status')
