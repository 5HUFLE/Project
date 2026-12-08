from django.urls import path
from . import views

app_name = "venues"
urlpatterns = [
    path("", views.venue_list_view, name="list"),
    path("create/", views.venue_create_view, name="create"),
    path("my/", views.my_venues_view, name="my_venues"),
    path("<int:pk>/", views.venue_detail_view, name="detail"),
]