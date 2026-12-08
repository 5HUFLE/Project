from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import VenueCreateForm, VenueFilterForm
from .models import Venue
# Create your views here.

def venue_list_view(request):
    venues = Venue.objects.filter(verification_status="APPROVED").order_by("name")

    filter_form = VenueFilterForm(request.GET or None)
    if filter_form.is_valid():
        city = filter_form.cleaned_data.get("city")
        zip_code = filter_form.cleaned_data.get("zip_code")

        if city:
            venues = venues.filter(city__icontains=city)
        if zip_code:
            venues = venues.filter(zip_code__iexact=zip_code)

    return render(
        request,
        "venues/venue_list.html",
        {"venues": venues, "filter_form": filter_form},
    )


def venue_detail_view(request, pk):
    venue = get_object_or_404(Venue.objects.select_related("owner"), pk=pk)

    if (
        venue.verification_status != "APPROVED"
        and request.user != venue.owner
        and not request.user.is_staff
    ):
        messages.error(request, "This venue is not publicly available.")
        return redirect("venues:list")

    upcoming_events = venue.events.filter(
        is_removed=False,
        start_time__gte=timezone.now(),
    ).order_by("start_time")

    return render(
        request,
        "venues/venue_detail.html",
        {"venue": venue, "upcoming_events": upcoming_events},
    )


@login_required
def venue_create_view(request):
    if request.user.role != "VENUE_OWNER":
        messages.error(request, "Only venue owner accounts can register a venue.")
        return redirect("venues:list")

    if not request.user.is_verified or request.user.is_suspended:
        messages.error(
            request,
            "You must verify your email (and have an active account) to register a venue.",
        )
        return redirect("venues:list")

    if request.method == "POST":
        form = VenueCreateForm(request.POST)
        if form.is_valid():
            venue = form.save(commit=False)
            venue.owner = request.user
            venue.save()
            messages.success(
                request,
                "Venue submitted! It will appear publicly once approved by an admin.",
            )
            return redirect("venues:my_venues")
    else:
        form = VenueCreateForm()

    return render(request, "venues/venue_form.html", {"form": form})


@login_required
def my_venues_view(request):
    if request.user.role != "VENUE_OWNER":
        messages.error(request, "Only venue owner accounts have a venues dashboard.")
        return redirect("venues:list")

    venues = Venue.objects.filter(owner=request.user).order_by("-created_at")
    return render(request, "venues/my_venues.html", {"venues": venues})