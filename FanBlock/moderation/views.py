from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.views.decorators.http import require_POST
from events.models import Event
from venues.models import Venue
from .forms import EventReportForm
from .models import EventReport
# Create your views here.


@login_required
def report_event_view(request, event_id):
    if request.user.is_suspended:
        messages.error(request, "Suspended accounts cannot submit reports.")
        return redirect("events:list")

    event = get_object_or_404(Event, pk=event_id, is_removed=False)

    if EventReport.objects.filter(reporter=request.user, event=event).exists():
        messages.info(request, "You have already reported this event.")
        return redirect("events:detail", pk=event.pk)

    if request.method == "POST":
        form = EventReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            report.reporter = request.user
            report.event = event
            report.save()
            messages.success(request, "Report submitted for moderator review.")
            return redirect("events:detail", pk=event.pk)
    else:
        form = EventReportForm()

    return render(
        request,
        "moderation/report_form.html",
        {"form": form, "event": event},
    )


@staff_member_required
def moderation_dashboard_view(request):
    pending_venues = (
        Venue.objects.filter(verification_status="PENDING")
        .select_related("owner")
        .order_by("created_at")
    )
    open_reports = (
        EventReport.objects.filter(status=EventReport.Status.OPEN)
        .select_related("reporter", "event")
        .order_by("created_at")
    )
    return render(
        request,
        "moderation/dashboard.html",
        {
            "pending_venues": pending_venues,
            "open_reports": open_reports,
        },
    )


@staff_member_required
@require_POST
def review_venue_view(request, venue_id):
    venue = get_object_or_404(Venue, pk=venue_id)
    action = request.POST.get("action")

    if action == "approve":
        venue.verification_status = "APPROVED"
        venue.approved_by = request.user
        venue.approved_at = timezone.now()
        venue.save()
        messages.success(request, f"Approved venue: {venue.name}")
    elif action == "reject":
        venue.verification_status = "REJECTED"
        venue.save()
        messages.warning(request, f"Rejected venue: {venue.name}")

    return redirect("moderation:dashboard")


@staff_member_required
@require_POST
def resolve_report_view(request, report_id):
    report = get_object_or_404(EventReport, pk=report_id)
    action = request.POST.get("action")

    if action == "dismiss":
        report.status = EventReport.Status.DISMISSED
        messages.info(request, f"Dismissed report #{report.pk}.")
    elif action == "remove_event":
        report.event.is_removed = True
        report.event.save()
        report.status = EventReport.Status.RESOLVED
        messages.success(request, f"Removed event '{report.event.title}'.")
    elif action == "suspend_organizer":
        organizer = getattr(report.event, "organizer", None) or getattr(
            report.event, "created_by", None
        )
        if organizer and not organizer.is_staff:
            organizer.is_suspended = True
            organizer.save()
            report.status = EventReport.Status.RESOLVED
            messages.warning(request, f"Suspended user '{organizer.username}'.")
        else:
            messages.error(request, "Cannot suspend this account.")
            return redirect("moderation:dashboard")
    else:
        return redirect("moderation:dashboard")

    report.reviewed_by = request.user
    report.reviewed_at = timezone.now()
    report.save()
    return redirect("moderation:dashboard")