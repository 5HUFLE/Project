from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class League(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    country = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Club(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    country = models.CharField(max_length=100, blank=True)
    league = models.ForeignKey(
        League,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="clubs",
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class User(AbstractUser):
    class Role(models.TextChoices):
        FAN = "FAN", "Fan / Organizer"
        VENUE_OWNER = "VENUE_OWNER", "Venue Owner"
        ADMIN = "ADMIN", "Administrator"

    email = models.EmailField(unique=True)
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.FAN,
    )
    is_verified = models.BooleanField(default=False)
    is_suspended = models.BooleanField(default=False)
    
    favorite_clubs = models.ManyToManyField(
        Club,
        blank=True,
        related_name="fans",
    )
    favorite_leagues = models.ManyToManyField(
        League,
        blank=True,
        related_name="fans",
    )
    city = models.CharField(max_length=100, blank=True)
    zip_code = models.CharField(max_length=20, blank=True)

    @property
    def is_admin_role(self):
        return self.role == self.Role.ADMIN or self.is_superuser

    @property
    def can_create_events(self):
        return self.is_active and self.is_verified and not self.is_suspended

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"