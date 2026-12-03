from datetime import datetime, time ,timedelta
from django.contrib import admin
from django.utils import timezone
from .models import Appointment

class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0
    show_change_link = True

class DateRangeFilter(admin.SimpleListFilter):
    title = 'Appointment Date'
    parameter_name = 'date_filter'

    def lookups(self, request, model_admin):
        return (
            ('past', 'Past'),
            ('today', 'Today'),
            ('future', 'Future'),
        )

    def queryset(self, request, queryset):
        now = timezone.localtime()
        today = now.date()

        if self.value() == "today":
            start = timezone.make_aware(
                datetime.combine(today, time.min)
            )
            end = start + timedelta(days=1)

            return queryset.filter(
                appointment_date__gte=start,
                appointment_date__lt=end
            )


        if self.value() == "past":
            return queryset.filter(
                appointment_date__lt=now
            )
        
        if self.value() == "future":
            return queryset.filter(
                appointment_date__gte=now
            )

        return queryset

@admin.action(description='Mark selected appointments as confirmed')
def mark_as_confirmed(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)

@admin.action(description='mark selected appointments as canceled')
def mark_as_canceled(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CANCELED)

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("appointment_date", "doctor", "patient", "duration_minutes", "status")
    list_filter = ("status","doctor", DateRangeFilter)
    search_fields = ('patient__last_name', 'patient__national_id',
                     'doctor__last_name', 'doctor__license_number')
    ordering = ("-appointment_date",)
    readonly_fields = ("created_at", "updated_at")
    actions = [mark_as_confirmed, mark_as_canceled]
    fieldsets = (
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("appointment_date", "duration_minutes", "status")}),
        ("Details", {"fields": ("reason", "perscription")}),
        ("Timestamps", {"fields": ("created_at", "updated_at")}),
    )