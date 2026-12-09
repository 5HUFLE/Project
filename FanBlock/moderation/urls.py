from django.urls import path
from . import views

app_name = "moderation"

urlpatterns = [
    path("", views.moderation_dashboard_view, name="dashboard"),
    path("venues/<int:venue_id>/review/", views.review_venue_view, name="review_venue"),
    path("reports/<int:report_id>/resolve/", views.resolve_report_view, name="resolve_report"),
    path("report/event/<int:event_id>/", views.report_event_view, name="report_event"),
]