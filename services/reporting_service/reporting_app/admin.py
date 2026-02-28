from django.contrib import admin
from .models import AggregatedIndicator, EventOutbox


@admin.register(AggregatedIndicator)
class AggregatedIndicatorAdmin(admin.ModelAdmin):
    list_display = ('name', 'value')


@admin.register(EventOutbox)
class EventOutboxAdmin(admin.ModelAdmin):
    list_display = ('event_type', 'processed', 'created_at')
