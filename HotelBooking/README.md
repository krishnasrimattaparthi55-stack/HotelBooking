# HotelBooking

A Django hotel booking project with:

- User registration, login, and logout
- Hotel and room listing
- City/hotel search and room type filter
- Date-based room booking
- Booking history
- Booking cancellation
- Admin management for hotels, rooms, and bookings

## Run

From this folder:

```bash
python manage.py migrate
python manage.py seed_hotels
python manage.py createsuperuser
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

Admin:

```text
http://127.0.0.1:8000/admin/
```

Use the admin panel to add hotels and rooms before booking.
