from django.urls import path

from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('hotels/<int:hotel_id>/', views.hotel_detail, name='hotel_detail'),
    path('signup/', views.signup, name='signup'),
    path('book/<int:room_id>/', views.book_room, name='book_room'),
    path('bookings/', views.booking_history, name='booking_history'),
    path('bookings/<int:booking_id>/cancel/', views.cancel_booking, name='cancel_booking'),
]
