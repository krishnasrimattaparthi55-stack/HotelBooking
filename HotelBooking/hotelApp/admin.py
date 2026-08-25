from django.contrib import admin

from .models import Booking, Hotel, Room


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')
    search_fields = ('name', 'location')


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'hotel', 'room_type', 'price', 'capacity', 'is_active')
    list_filter = ('hotel', 'room_type', 'is_active')
    search_fields = ('room_number', 'hotel__name')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('guest_name', 'user', 'room', 'check_in', 'check_out', 'status', 'total_price')
    list_filter = ('status', 'check_in', 'room__hotel')
    search_fields = ('guest_name', 'user__username', 'room__room_number', 'room__hotel__name')
