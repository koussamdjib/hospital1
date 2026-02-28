from django.core.management.base import BaseCommand
from django.db import transaction
from billing_app.models import Tariff


class Command(BaseCommand):
    help = 'Seed billing service baseline data (idempotent)'

    def handle(self, *args, **options):
        with transaction.atomic():
            self.stdout.write('Seeding tariffs...')
            Tariff.objects.update_or_create(code='CONSULT_BASE', defaults={'description': 'Consultation base tariff', 'amount': 10.00})
            Tariff.objects.update_or_create(code='LAB_BASE', defaults={'description': 'Lab base tariff', 'amount': 5.00})
            Tariff.objects.update_or_create(code='IMG_BASE', defaults={'description': 'Imaging base tariff', 'amount': 15.00})

            self.stdout.write(self.style.SUCCESS('Billing service seeding completed.'))
