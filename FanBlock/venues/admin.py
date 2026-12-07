from django.contrib import admin
from django.utils import timezone
from .models import Venue
# Register your models here.
@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "owner",
        "city",
        "zip_code",
        "verification_status",
        "approved_by",
        "created_at",
    )
    list_filter = ("verification_status", "city")
    search_fields = ("name", "address", "city", "zip_code", "owner__username")
    readonly_fields = ("created_at", "updated_at", "approved_at")
    actions = ["approve_venues"]

    @admin.action(description="Approve selected venues")
    def approve_venues(self, request, queryset):
        queryset.update(
            verification_status=Venue.VerificationStatus.APPROVED,
            approved_by=request.user,
            approved_at=timezone.now(),
        )