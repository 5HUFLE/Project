from django.urls import path
from . import views

app_name = "events"

urlpatterns = [
    path("", views.event_list_view, name="list"),
    path("create/", views.event_create_view, name="create"),
    path("<int:pk>/", views.event_detail_view, name="detail"),
    path("<int:pk>/rsvp/", views.toggle_rsvp_view, name="toggle_rsvp"),
]