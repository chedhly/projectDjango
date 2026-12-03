from django.utils import timezone

from django.db import models
from accountApp.models import Doctor, Patient
from django.core.exceptions import ValidationError

# Create your models here.
class Appointment(models.Model):
    reason = models.TextField()
    perscription = models.FileField(blank=True,upload_to='prescriptions/')
    class Status (models.TextChoices):
        PENDING= "Pending", "pending"
        CONFIRMED= "Confirmed", "confirmed"
        CANCELED= "Canceled", "canceled"
    status = models.CharField(max_length=10, choices=Status.choices,default=Status.PENDING)
    duration_minutes = models.IntegerField(default=30)
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name='appointments')
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE,related_name='appointments')
    class Meta:
        ordering = ['-appointment_date']
        constraints = [
            models.UniqueConstraint(fields=['doctor', 'appointment_date'], name='unique_appointment_doctor_date'),
        ]
    def __str__(self):
        return f"Appointment with Dr. {self.doctor.username} for {self.patient.username} on {self.appointment_date.strftime('%Y-%m-%d %H:%M')}"
    def clean(self):
        super().clean()

        if self.appointment_date and self.appointment_date < timezone.now():
            raise ValidationError({
                "appointment_date": "Appointment date cannot be in the past."
            })