from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookingForm, SignupForm
from .models import Booking, Hotel, Room


def home(request):
    query = request.GET.get('q', '').strip()
    room_type = request.GET.get('type', '').strip()

    hotels = Hotel.objects.prefetch_related('rooms').all()
    rooms = Room.objects.select_related('hotel').filter(is_active=True)

    if query:
        hotels = hotels.filter(Q(name__icontains=query) | Q(location__icontains=query))
        rooms = rooms.filter(Q(hotel__name__icontains=query) | Q(hotel__location__icontains=query))

    if room_type:
        rooms = rooms.filter(room_type=room_type)

    return render(request, 'hotelApp/home.html', {
        'hotels': hotels,
        'rooms': rooms,
        'query': query,
        'room_type': room_type,
        'room_types': Room.ROOM_TYPES,
    })


def hotel_detail(request, hotel_id):
    hotel = get_object_or_404(Hotel, id=hotel_id)
    rooms = hotel.rooms.filter(is_active=True)
    return render(request, 'hotelApp/hotel_detail.html', {'hotel': hotel, 'rooms': rooms})


def signup(request):
    form = SignupForm()
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully.')
            return redirect('home')
    return render(request, 'hotelApp/signup.html', {'form': form})


@login_required
def book_room(request, room_id):
    room = get_object_or_404(Room, id=room_id, is_active=True)
    form = BookingForm()

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.room = room

            if not room.is_available(booking.check_in, booking.check_out):
                form.add_error(None, 'This room is already booked for the selected dates.')
            else:
                booking.save()
                messages.success(request, 'Booking saved successfully.')
                return redirect('booking_history')

    return render(request, 'hotelApp/booking.html', {'form': form, 'room': room})


@login_required
def booking_history(request):
    bookings = Booking.objects.select_related('room', 'room__hotel').filter(user=request.user)
    return render(request, 'hotelApp/booking_history.html', {'bookings': bookings})


@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if request.method == 'POST' and booking.status == Booking.CONFIRMED:
        booking.status = Booking.CANCELLED
        booking.save()
        messages.success(request, 'Booking cancelled successfully.')
    return redirect('booking_history')
