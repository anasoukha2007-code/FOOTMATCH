from django.contrib import admin
from .models import FootballField, TimeSlot, Reservation

@admin.register(FootballField)
class FootballFieldAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "price_per_hour", "is_active")
    list_filter = ("city", "is_active")
    search_fields = ("name", "city", "address")

@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ("field", "date", "start_time", "end_time", "is_available")
    list_filter = ("date", "is_available", "field__city")
    search_fields = ("field__name", "field__city")

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("player", "slot", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("player__username", "slot__field__name")
    list_editable = ("status",)
