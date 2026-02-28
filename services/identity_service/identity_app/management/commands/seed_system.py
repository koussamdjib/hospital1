from django.core.management.base import BaseCommand
from django.db import transaction, IntegrityError
from identity_app.models import Role
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = 'Idempotent seeding for Ethiopia HIS baseline data'

    def handle(self, *args, **options):
        try:
            with transaction.atomic():
                self.stdout.write('Seeding roles...')
                roles = [
                    'Admin', 'Doctor', 'Nurse', 'Lab Tech', 'Pharmacist', 'Cashier'
                ]
                for r in roles:
                    Role.objects.update_or_create(name=r, defaults={'description': f'{r} role'})

                User = get_user_model()
                self.stdout.write('Ensuring superuser admin exists...')
                admin_username = 'admin'
                admin_pw = 'Admin@123'
                admin_email = 'admin@example.local'
                if not User.objects.filter(username=admin_username).exists():
                    User.objects.create_superuser(admin_username, admin_email, admin_pw)
                    self.stdout.write('Created superuser admin')
                else:
                    self.stdout.write('Superuser admin already present')

                self.stdout.write(self.style.SUCCESS('Seeding completed.'))
        except IntegrityError:
            self.stdout.write(self.style.ERROR('Seeding failed due to integrity error'))
