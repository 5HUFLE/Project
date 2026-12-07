from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Club, League, User

# Register your models here.

@admin.register(League)
class LeagueAdmin(admin.ModelAdmin):
    list_display = ("name", "country")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "country")


@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ("name", "league", "country")
    list_filter = ("league", "country")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "country")


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        "username",
        "email",
        "role",
        "city",
        "zip_code",
        "is_verified",
        "is_suspended",
        "is_staff",
    )
    list_filter = ("role", "is_verified", "is_suspended", "is_staff")
    search_fields = ("username", "email", "city", "zip_code")
    fieldsets = BaseUserAdmin.fieldsets + (
        (
            "FanBlock Profile & Trust",
            {
                "fields": (
                    "role",
                    "is_verified",
                    "is_suspended",
                    "city",
                    "zip_code",
                    "favorite_clubs",
                    "favorite_leagues",
                )
            },
        ),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        (
            "FanBlock Profile & Trust",
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "role",
                    "city",
                    "zip_code",
                    "is_verified",
                ),
            },
        ),
    )
    filter_horizontal = ("favorite_clubs", "favorite_leagues")