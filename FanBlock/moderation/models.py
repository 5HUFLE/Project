from django.db import models
from django.conf import settings
from events.models import Event
# Create your models here.

class EventReport(models.Model):
    class Reason(models.TextChoices):
        FAKE_EVENT = "FAKE_EVENT", "Fake Event"
        SPAM = "SPAM", "Spam"
        HARASSMENT = "HARASSMENT", "Harassment"
        MISLEADING_VENUE = "MISLEADING_VENUE", "Misleading Venue"
        OTHER = "OTHER", "Other"

    class Status(models.TextChoices):
        OPEN = "OPEN", "Open"
        RESOLVED = "RESOLVED", "Resolved"
        DISMISSED = "DISMISSED", "Dismissed"

    reporter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="submitted_reports",
    )
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="reports",
    )
    reason = models.CharField(
        max_length=25,
        choices=Reason.choices,
    )
    details = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.OPEN,
    )
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reviewed_reports",
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["reporter", "event"],
                name="unique_reporter_event_report",
            )
        ]

    def __str__(self):
        return f"Report on {self.event.title} ({self.get_status_display()})"