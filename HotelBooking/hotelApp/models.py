from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class Hotel(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image_url = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Room(models.Model):
    SINGLE = 'single'
    DOUBLE = 'double'
    DELUXE = 'deluxe'
    SUITE = 'suite'

    ROOM_TYPES = [
        (SINGLE, 'Single'),
        (DOUBLE, 'Double'),
        (DELUXE, 'Deluxe'),
        (SUITE, 'Suite'),
    ]

    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms')
    room_number = models.CharField(max_length=10)
    room_type = models.CharField(max_length=20, choices=ROOM_TYPES, default=DOUBLE)
    price = models.PositiveIntegerField()
    capacity = models.PositiveIntegerField(default=2)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('hotel', 'room_number')
        ordering = ['hotel__name', 'room_number']

    def __str__(self):
        return f'{self.hotel.name} - Room {self.room_number}'

    def is_available(self, check_in, check_out):
        return not self.bookings.filter(
            status=Booking.CONFIRMED,
            check_in__lt=check_out,
            check_out__gt=check_in,
        ).exists()


class Booking(models.Model):
    CONFIRMED = 'confirmed'
    CANCELLED = 'cancelled'

    STATUS_CHOICES = [
        (CONFIRMED, 'Confirmed'),
        (CANCELLED, 'Cancelled'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookings')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings')
    guest_name = models.CharField(max_length=100)
    check_in = models.DateField()
    check_out = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=CONFIRMED)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.guest_name} - {self.room}'

    @property
    def nights(self):
        return (self.check_out - self.check_in).days

    @property
    def total_price(self):
        return self.nights * self.room.price

    def clean(self):
        if self.check_in and self.check_out and self.check_out <= self.check_in:
            raise ValidationError('Check-out date must be after check-in date.')
