from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment


class DateRangeFilter(admin.SimpleListFilter):
    title = "date du rendez-vous"
    parameter_name = "date_range"

    def lookups(self, request, model_admin):
        return (
            ("today", "Aujourd'hui"),
            ("week", "Cette semaine"),
            ("upcoming", "À venir"),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()

        if self.value() == "today":
            return queryset.filter(appointment_date__date=today)

        if self.value() == "week":
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start, end))

        if self.value() == "upcoming":
            return queryset.filter(appointment_date__gte=timezone.now())

        return queryset


class AppointmentInline(admin.StackedInline):
    model = Appointment
    fk_name = "patient"
    extra = 0
    fields = (
        "appointment_date",
        "doctor",
        "reason",
        "status",
        "duration_minutes",
        "prescription",
    )
    autocomplete_fields = ("doctor",)
    ordering = ("-appointment_date",)
    show_change_link = True
    verbose_name = "rendez-vous"
    verbose_name_plural = "historique des rendez-vous"


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "appointment_date",
        "doctor",
        "patient",
        "duration_minutes",
        "status",
    )
    list_filter = ("status", "doctor", DateRangeFilter)
    search_fields = (
        "patient__last_name",
        "patient__national_id",
        "doctor__last_name",
        "doctor__license_number",
    )
    ordering = ("-appointment_date",)
    list_select_related = ("doctor", "patient")
    autocomplete_fields = ("doctor", "patient")
    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("Participants", {
            "fields": ("doctor", "patient"),
        }),
        ("Planification", {
            "fields": ("appointment_date", "duration_minutes", "status"),
        }),
        ("Dossier", {
            "fields": ("reason", "prescription"),
        }),
        ("Suivi", {
            "fields": ("created_at", "updated_at"),
        }),
    )