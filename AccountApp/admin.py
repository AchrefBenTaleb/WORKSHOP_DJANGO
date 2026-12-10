from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.admin import AppointmentInline

from .models import Doctor, Patient, Specialty, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "first_name", "last_name", "email", "is_active")
    list_filter = ("is_active", "is_staff", "is_superuser")
    search_fields = ("username", "first_name", "last_name", "email")
    ordering = ("last_name", "first_name", "username")

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {
            "fields": ("first_name", "last_name", "email"),
        }),
    )


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    list_filter = ("name",)
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        "username",
        "first_name",
        "last_name",
        "license_number",
        "phone",
    )
    list_filter = ("specialties", "is_active")
    search_fields = (
        "username",
        "first_name",
        "last_name",
        "email",
        "license_number",
        "phone",
        "specialties__name",
    )
    ordering = ("last_name", "first_name", "username")
    filter_horizontal = ("specialties",)

    fieldsets = (
        ("Compte", {
            "fields": ("username", "first_name", "last_name", "email"),
        }),
        ("Médecin", {
            "fields": ("license_number", "phone", "specialties"),
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj is not None:
            return ("license_number",)
        return ()


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        "username",
        "first_name",
        "last_name",
        "national_id",
        "phone",
        "birth_date",
    )
    list_filter = ("is_active", "date_joined")
    search_fields = (
        "username",
        "first_name",
        "last_name",
        "email",
        "national_id",
        "phone",
    )
    ordering = ("last_name", "first_name", "username")
    inlines = [AppointmentInline]

    fieldsets = (
        ("Compte", {
            "fields": ("username", "first_name", "last_name", "email"),
        }),
        ("Patient", {
            "fields": ("national_id", "phone", "birth_date"),
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj is not None:
            return ("national_id",)
        return ()