from django.contrib import admin
from .models import *
from django.contrib.auth.admin import UserAdmin
from appointmentApp.admin import AppointmentInline

# Register your models here.
@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("first_name","last_name",'license_number', 'phone')
    list_filter = ("specialties",)
    search_fields = ('first_name','last_name','license_number')
    ordering = ('last_name',)
    fieldsets = (
        ("account", {"fields": ("username","first_name", "last_name", "email","is_active")}),
        ("doctor", {"fields": ("license_number", "phone", "specialties")}),
    )

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("first_name","last_name",'national_id', 'phone', 'birth_date')
    search_fields = ('first_name','last_name','national_id')
    ordering = ('last_name',)
    inlines = [AppointmentInline]
    fieldsets = (
        ("account", {"fields": ("username","first_name", "last_name", "email","is_active")}),
        ("patient", {"fields": ("national_id", "phone", "birth_date")}),
    )

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = (UserAdmin.add_fieldsets + (
        ("Information", {"fields": ("first_name", "last_name")}),  
    ))