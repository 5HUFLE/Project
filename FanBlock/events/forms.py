from django import forms
from accounts.models import Club, League
from venues.models import Venue
from .models import Event


class EventFilterForm(forms.Form):
    event_type = forms.ChoiceField(
        choices=[("", "All event types")] + list(Event.EventType.choices),
        required=False,
    )
    city = forms.CharField(required=False, max_length=100)
    zip_code = forms.CharField(required=False, max_length=20)
    league = forms.ModelChoiceField(
        queryset=League.objects.all(),
        required=False,
        empty_label="All leagues",
    )
    club = forms.ModelChoiceField(
        queryset=Club.objects.all(),
        required=False,
        empty_label="All clubs",
    )


class EventCreateForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = [
            "event_type",
            "title",
            "description",
            "venue",
            "location_name",
            "address",
            "city",
            "zip_code",
            "league",
            "club",
            "start_time",
            "end_time",
        ]
        widgets = {
            "start_time": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "end_time": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["venue"].queryset = Venue.objects.filter(
            verification_status="APPROVED"
        )
        self.fields["venue"].required = False

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get("start_time")
        end_time = cleaned_data.get("end_time")

        if start_time and end_time and end_time <= start_time:
            self.add_error("end_time", "End time must be after the start time.")

        return cleaned_data