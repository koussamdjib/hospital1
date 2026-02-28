from django.contrib import admin
from .models import LabTestType, ImagingType, EventOutbox


@admin.register(LabTestType)
class LabTestTypeAdmin(admin.ModelAdmin):
    list_display = ('code', 'name')


@admin.register(ImagingType)
class ImagingTypeAdmin(admin.ModelAdmin):
    list_display = ('code', 'name')


@admin.register(EventOutbox)
class EventOutboxAdmin(admin.ModelAdmin):
    list_display = ('event_type', 'processed', 'created_at')
