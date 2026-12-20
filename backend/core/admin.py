from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (
    CustomUser,
    PatientProfile,
    DoctorProfile,
    LabProfile,
    Appointment,
    LabTestOrder,
    Sample,
    LabReport,
    Prescription,
    DoctorPatientLink,
    AppointmentRequest,
    PatientCase,
    CaseReportRequest,
    CaseTimelineEvent,
    FollowUpTask,
    Notification,
    EmailOTP,
)


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "role",
        "phone",
        "is_active",
    )

    list_filter = ("role", "is_active", "is_staff")
    search_fields = ("username", "email", "first_name", "last_name", "phone")

    fieldsets = UserAdmin.fieldsets + (
        ("LIMS Information", {
            "fields": ("middle_name", "role", "phone", "abha_id")
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("LIMS Information", {
            "fields": (
                "first_name",
                "middle_name",
                "last_name",
                "email",
                "role",
                "phone",
                "abha_id",
            )
        }),
    )


@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ("patient_unique_id", "full_name", "phone", "gender", "blood_group")
    search_fields = ("patient_unique_id", "full_name", "phone")
    list_filter = ("gender", "blood_group")


@admin.register(DoctorProfile)
class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ("doctor_unique_id", "full_name", "specialization", "registration_no")
    search_fields = ("doctor_unique_id", "full_name", "specialization", "registration_no")


@admin.register(LabProfile)
class LabProfileAdmin(admin.ModelAdmin):
    list_display = ("lab_unique_id", "name", "license_no")
    search_fields = ("lab_unique_id", "name", "license_no")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "lab", "date_time", "status")
    list_filter = ("status",)


@admin.register(LabTestOrder)
class LabTestOrderAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "lab", "test_name", "date", "status")
    list_filter = ("status",)


@admin.register(Sample)
class SampleAdmin(admin.ModelAdmin):
    list_display = ("barcode", "sample_type", "collection_date", "status", "patient")
    search_fields = ("barcode", "sample_type")
    list_filter = ("status",)


@admin.register(LabReport)
class LabReportAdmin(admin.ModelAdmin):
    list_display = ("sample", "patient", "is_flagged", "is_visible_to_patient", "approved_at")
    list_filter = ("is_flagged", "is_visible_to_patient")


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "created_at")


@admin.register(DoctorPatientLink)
class DoctorPatientLinkAdmin(admin.ModelAdmin):
    list_display = ("doctor", "patient", "requested_by", "status", "created_at")
    list_filter = ("status", "requested_by")


@admin.register(AppointmentRequest)
class AppointmentRequestAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "date", "time_slot", "status")
    list_filter = ("status", "date")


@admin.register(PatientCase)
class PatientCaseAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "disease_name", "created_at", "updated_at")
    search_fields = ("patient__full_name", "doctor__full_name", "disease_name")


@admin.register(CaseReportRequest)
class CaseReportRequestAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "test_name", "status", "created_at")
    list_filter = ("status",)


@admin.register(CaseTimelineEvent)
class CaseTimelineEventAdmin(admin.ModelAdmin):
    list_display = ("case", "event_type", "actor_role", "created_at")
    list_filter = ("event_type",)


@admin.register(FollowUpTask)
class FollowUpTaskAdmin(admin.ModelAdmin):
    list_display = ("title", "patient", "doctor", "due_date", "status")
    list_filter = ("status", "due_date")


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("title", "target_role", "patient", "doctor", "lab", "is_read", "created_at")
    list_filter = ("target_role", "is_read")


@admin.register(EmailOTP)
class EmailOTPAdmin(admin.ModelAdmin):
    list_display = ("email", "created_at")
    search_fields = ("email",)
