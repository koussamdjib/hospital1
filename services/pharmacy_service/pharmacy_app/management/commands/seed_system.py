from django.core.management.base import BaseCommand
from django.db import transaction
from pharmacy_app.models import Medication


class Command(BaseCommand):
    help = 'Seed pharmacy service baseline data (idempotent)'

    def handle(self, *args, **options):
        with transaction.atomic():
            self.stdout.write('Seeding 50 medications...')
            for i in range(1, 51):
                code = f'MED{i:03}'
                name = f'Medication {i}'
                Medication.objects.update_or_create(code=code, defaults={'name': name, 'stock': 100})

            self.stdout.write(self.style.SUCCESS('Pharmacy service seeding completed.'))
