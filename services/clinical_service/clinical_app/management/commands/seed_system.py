from django.core.management.base import BaseCommand
from django.db import transaction
from clinical_app.models import VisitType, ICD10Code


class Command(BaseCommand):
    help = 'Seed clinical service baseline data (idempotent)'

    def handle(self, *args, **options):
        with transaction.atomic():
            visit_types = ['OPD', 'Emergency', 'MCH', 'TB', 'Chronic']
            for vt in visit_types:
                VisitType.objects.update_or_create(name=vt)

            # Seed a small set of common ICD10 Ethiopian-relevant codes (examples)
            icd_samples = [
                ('A15', 'Respiratory tuberculosis, bacteriologically and histologically confirmed'),
                ('B20', 'Human immunodeficiency virus [HIV] disease'),
                ('I10', 'Essential (primary) hypertension'),
            ]
            for code, desc in icd_samples:
                ICD10Code.objects.update_or_create(code=code, defaults={'description': desc})

            self.stdout.write(self.style.SUCCESS('Clinical service seeding completed.'))
