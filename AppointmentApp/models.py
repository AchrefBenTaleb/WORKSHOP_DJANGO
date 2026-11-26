from django.db import models

# Create your models here.
class status(models.TextChoices):
    PENDING = 'Pending','Pending'
    Confirmed = 'Confirmed','Confirmed'
    Cancelled= 'Cancelled','Cancelled'
class Appointment(models.Model):
    reason=models.TextField()
    duration_minutes=models.DurationField()
    appointment_ddate=models.DateTimeField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    status=models.CharField(max_length=10,choices=status.choices,default=status.PENDING)