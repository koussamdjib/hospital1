from django.contrib import admin
from .models import Tariff, EventOutbox


@admin.register(Tariff)
class TariffAdmin(admin.ModelAdmin):
    list_display = ('code', 'amount')


@admin.register(EventOutbox)
class EventOutboxAdmin(admin.ModelAdmin):
    list_display = ('event_type', 'processed', 'created_at')
