from django.contrib import admin
from .models import EventReport
# Register your models here.

@admin.register(EventReport)
class EventReportAdmin(admin.ModelAdmin):
    list_display = (
        "event",
        "reporter",
        "reason",
        "status",
        "reviewed_by",
        "created_at",
    )
    list_filter = ("status", "reason")
    search_fields = ("event__title", "reporter__username", "details")
    readonly_fields = ("created_at", "reviewed_at")