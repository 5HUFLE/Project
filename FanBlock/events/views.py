from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.utils import timezone
from django.views.decorators.http import require_POST
from .forms import EventCreateForm, EventFilterForm
from .models import Event, RSVP
# Create your views here.

def event_list_view(request):
    events = (
        Event.objects.filter(is_removed=False, start_time__gte=timezone.now())
        .select_related("organizer", "venue", "league", "club")
        .annotate(rsvp_count=Count("rsvps"))
        .order_by("start_time")
    )

    filter_form = EventFilterForm(request.GET or None)
    if filter_form.is_valid():
        event_type = filter_form.cleaned_data.get("event_type")
        city = filter_form.cleaned_data.get("city")
        zip_code = filter_form.cleaned_data.get("zip_code")
        league = filter_form.cleaned_data.get("league")
        club = filter_form.cleaned_data.get("club")

        if event_type:
            events = events.filter(event_type=event_type)
        if city:
            events = events.filter(city__icontains=city)
        if zip_code:
            events = events.filter(zip_code__iexact=zip_code)
        if league:
            events = events.filter(league=league)
        if club:
            events = events.filter(club=club)

    return render(
        request,
        "events/event_list.html",
        {"events": events, "filter_form": filter_form},
    )


def event_detail_view(request, pk):
    event = get_object_or_404(
        Event.objects.select_related("organizer", "venue", "league", "club"),
        pk=pk,
        is_removed=False,
    )
    rsvp_count = event.rsvps.count()
    user_has_rsvped = (
        request.user.is_authenticated
        and event.rsvps.filter(user=request.user).exists()
    )

    return render(
        request,
        "events/event_detail.html",
        {
            "event": event,
            "rsvp_count": rsvp_count,
            "user_has_rsvped": user_has_rsvped,
        },
    )


@login_required
def event_create_view(request):
    if not request.user.can_create_events:
        messages.error(
            request,
            "You must verify your email (and have an active account) to create events.",
        )
        return redirect("events:list")

    if request.method == "POST":
        form = EventCreateForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()
            messages.success(request, "Event created!")
            return redirect("events:detail", pk=event.pk)
    else:
        form = EventCreateForm()

    return render(request, "events/event_form.html", {"form": form})


@login_required
@require_POST
def toggle_rsvp_view(request, pk):
    if request.user.is_suspended:
        messages.error(request, "Suspended accounts cannot RSVP to events.")
        return redirect("events:detail", pk=pk)

    event = get_object_or_404(Event, pk=pk, is_removed=False)
    existing_rsvp = RSVP.objects.filter(event=event, user=request.user).first()

    if existing_rsvp:
        existing_rsvp.delete()
        messages.info(request, "Your RSVP has been cancelled.")
    else:
        RSVP.objects.create(event=event, user=request.user)
        messages.success(request, "You are RSVPed for this event!")

    return redirect("events:detail", pk=event.pk)