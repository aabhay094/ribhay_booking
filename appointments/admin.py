"""
EDIT GUIDE: Yaha se admin panel (/admin) me dikhne wale columns/filters
control hote hain. Riya ya tum jab bhi /admin login kroge, yahi list_display
wale columns table me dikhenge.
"""
from django.contrib import admin
from .models import Appointment, Developer


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'project_type', 'created_at')
    list_filter = ('project_type', 'created_at')
    search_fields = ('name', 'email', 'phone')
    readonly_fields = ('created_at',)


@admin.register(Developer)
class DeveloperAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'order')
    ordering = ('order',)
