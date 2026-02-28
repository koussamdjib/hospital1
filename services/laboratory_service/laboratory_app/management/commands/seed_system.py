from django.core.management.base import BaseCommand
from django.db import transaction
from laboratory_app.models import LabTestType, ImagingType


class Command(BaseCommand):
    help = 'Seed laboratory service baseline data (idempotent)'

    def handle(self, *args, **options):
        with transaction.atomic():
            self.stdout.write('Seeding 20 lab tests...')
            for i in range(1, 21):
                code = f'LT{i:03}'
                name = f'Lab Test {i}'
                LabTestType.objects.update_or_create(code=code, defaults={'name': name})

            self.stdout.write('Seeding 10 imaging types...')
            for i in range(1, 11):
                code = f'IM{i:03}'
                name = f'Imaging Type {i}'
                ImagingType.objects.update_or_create(code=code, defaults={'name': name})

            self.stdout.write(self.style.SUCCESS('Laboratory service seeding completed.'))
