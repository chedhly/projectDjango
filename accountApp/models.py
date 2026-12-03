from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, MaxLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

# Create your models here.

number_validators=RegexValidator(regex=r'^\d{8}$', message='must be 8 digits')

def validate_birth_date(value):
    if value >= timezone.localdate():
        raise ValidationError('Birth date must be in the past.')
        

class User(AbstractUser):
    pass
class Specialty(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name = 'Specialty'
        verbose_name_plural = 'Specialties'
    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True,validators=[MinLengthValidator(6),MaxLengthValidator(6)])
    phone = models.CharField(max_length=8,validators=[number_validators])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    specialties=models.ManyToManyField(Specialty, related_name='doctors')
    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'
    def __str__(self):
        return self.username

class Patient(User):
    national_id = models.CharField(max_length=8, unique=True,validators=[number_validators])
    phone = models.CharField(max_length=8,validators=[number_validators])
    birth_date = models.DateField(validators=[validate_birth_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'
