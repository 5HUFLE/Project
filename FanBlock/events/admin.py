from django.contrib import admin
from .models import Event, RSVP
# Register your models here.
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "event_type",
        "organizer",
        "city",
        "zip_code",
        "start_time",
        "is_removed",
    )
    list_filter = ("event_type", "is_removed", "city", "league", "club")
    search_fields = ("title", "location_name", "city", "zip_code", "organizer__username")
    readonly_fields = ("created_at",)


@admin.register(RSVP)
class RSVPAdmin(admin.ModelAdmin):
    list_display = ("user", "event", "created_at")
    list_filter = ("created_at",)
    search_fields = ("user__username", "event__title")
    readonly_fields = ("created_at",)