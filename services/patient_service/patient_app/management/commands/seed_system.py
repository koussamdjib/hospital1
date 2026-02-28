from django.core.management.base import BaseCommand
from django.db import transaction
from patient_app.models import Patient


class Command(BaseCommand):
    help = 'Seed patient service baseline data (idempotent)'

    def handle(self, *args, **options):
        with transaction.atomic():
            self.stdout.write('Seeding locations and insurance types...')
            # Seed Ethiopia administrative placeholders via Patient records metadata
            # Create a dummy patient to store hospital info if not exists
            hospital_name = 'Aysha District Hospital'
            if not Patient.objects.filter(first_name=hospital_name).exists():
                Patient.objects.create(first_name=hospital_name, mother_name='Hospital', gender='N/A')

            # Insurance types will be referenced as strings; ensure at least one patient example
            self.stdout.write(self.style.SUCCESS('Patient service seeding completed.'))
