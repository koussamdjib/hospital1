from django.core.management.base import BaseCommand
from django.db import transaction
from reporting_app.models import AggregatedIndicator


class Command(BaseCommand):
    help = 'Seed reporting service baseline data (idempotent)'

    def handle(self, *args, **options):
        with transaction.atomic():
            indicators = [
                ('total_visits', 0.0),
                ('total_payments', 0.0),
                ('total_pharmacy_dispensed', 0.0),
            ]
            for name, value in indicators:
                AggregatedIndicator.objects.update_or_create(name=name, defaults={'value': value})

            self.stdout.write(self.style.SUCCESS('Reporting service seeding completed.'))
