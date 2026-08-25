from django.core.management.base import BaseCommand

from hotelApp.models import Hotel, Room


class Command(BaseCommand):
    help = 'Create sample hotels and rooms.'

    def handle(self, *args, **options):
        hotels = [
            {
                'name': 'Taj Hotel',
                'location': 'Vijayawada',
                'description': 'Premium city hotel with comfortable rooms and quick access to business areas.',
                'rooms': [
                    ('101', Room.DELUXE, 2500, 2),
                    ('102', Room.SUITE, 3000, 3),
                ],
            },
            {
                'name': 'Grand Hotel',
                'location': 'Hyderabad',
                'description': 'Modern hotel for family stays, business trips, and weekend travel.',
                'rooms': [
                    ('201', Room.DOUBLE, 4000, 2),
                    ('202', Room.SUITE, 5500, 4),
                ],
            },
            {
                'name': 'Lake View Inn',
                'location': 'Visakhapatnam',
                'description': 'Relaxed coastal stay with clean rooms and simple booking.',
                'rooms': [
                    ('301', Room.SINGLE, 1800, 1),
                    ('302', Room.DOUBLE, 2800, 2),
                ],
            },
        ]

        for hotel_data in hotels:
            hotel, _ = Hotel.objects.get_or_create(
                name=hotel_data['name'],
                location=hotel_data['location'],
                defaults={'description': hotel_data['description']},
            )
            for room_number, room_type, price, capacity in hotel_data['rooms']:
                Room.objects.get_or_create(
                    hotel=hotel,
                    room_number=room_number,
                    defaults={
                        'room_type': room_type,
                        'price': price,
                        'capacity': capacity,
                    },
                )

        self.stdout.write(self.style.SUCCESS('Sample hotels and rooms created.'))
