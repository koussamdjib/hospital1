import uuid
from django.db import models


class BaseModel(models.Model):
    uuid = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    hospital_id = models.UUIDField(null=True, blank=True)
    version = models.IntegerField(default=1)
    sync_status = models.CharField(max_length=32, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.CharField(max_length=150, null=True, blank=True)

    class Meta:
        abstract = True


class Role(BaseModel):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class AuditLog(BaseModel):
    user = models.CharField(max_length=150, null=True, blank=True)
    action = models.CharField(max_length=100)
    object_type = models.CharField(max_length=100)
    object_id = models.CharField(max_length=100)
    data = models.JSONField(null=True, blank=True)


class SyncQueue(BaseModel):
    service = models.CharField(max_length=100)
    payload = models.JSONField()
    processed = models.BooleanField(default=False)


class ChangeLog(BaseModel):
    model = models.CharField(max_length=200)
    object_id = models.CharField(max_length=200)
    changes = models.JSONField()
