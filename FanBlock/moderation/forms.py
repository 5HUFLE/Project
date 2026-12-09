from django import forms
from .models import EventReport


class EventReportForm(forms.ModelForm):
    class Meta:
        model = EventReport
        fields = ["reason", "details"]
        widgets = {
            "details": forms.Textarea(
                attrs={"rows": 4, "placeholder": "Explain why you are reporting this event..."}
            )
        }