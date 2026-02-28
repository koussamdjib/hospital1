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


class VisitType(BaseModel):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class ICD10Code(BaseModel):
    code = models.CharField(max_length=20)
    description = models.CharField(max_length=500)

    def __str__(self):
        return f"{self.code} {self.description}"
