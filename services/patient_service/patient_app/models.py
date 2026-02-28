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


class Patient(BaseModel):
    first_name = models.CharField(max_length=150)
    father_name = models.CharField(max_length=150, blank=True)
    grandfather_name = models.CharField(max_length=150, blank=True)
    mother_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=32)
    date_of_birth = models.DateField(null=True, blank=True)
    phone = models.CharField(max_length=32, blank=True)
    region = models.CharField(max_length=150, blank=True)
    zone = models.CharField(max_length=150, blank=True)
    woreda = models.CharField(max_length=150, blank=True)
    kebele = models.CharField(max_length=150, blank=True)
    insurance_type = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.father_name}"
