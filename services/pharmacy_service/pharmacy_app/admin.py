from django.contrib import admin
from .models import Medication, EventOutbox


@admin.register(Medication)
class MedicationAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'stock')


@admin.register(EventOutbox)
class EventOutboxAdmin(admin.ModelAdmin):
    list_display = ('event_type', 'processed', 'created_at')
