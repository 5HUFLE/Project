from django.db import models
from django.conf import settings
from accounts.models import Club, League
from venues.models import Venue

# Create your models here.
class Event(models.Model):
    class EventType(models.TextChoices):
        WATCH_PARTY = "WATCH_PARTY", "Watch Party"
        FAN_MEETUP = "FAN_MEETUP", "Fan Meetup"
        PRE_MATCH = "PRE_MATCH", "Pre-Match Gathering"

    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="organized_events",
    )
    venue = models.ForeignKey(
        Venue,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="events",
    )
    event_type = models.CharField(
        max_length=20,
        choices=EventType.choices,
        default=EventType.WATCH_PARTY,
    )
    title = models.CharField(max_length=150)
    description = models.TextField()
    location_name = models.CharField(max_length=150)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20, blank=True)

    club = models.ForeignKey(
        Club,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="events",
    )
    league = models.ForeignKey(
        League,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="events",
    )

    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    is_removed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["start_time"]

    def __str__(self):
        return f"{self.title} - {self.city}"


class RSVP(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="rsvps",
    )
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="rsvps",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "event"],
                name="unique_user_event_rsvp",
            )
        ]

    def __str__(self):
        return f"{self.user.username} -> {self.event.title}"