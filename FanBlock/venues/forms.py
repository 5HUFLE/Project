from django import forms
from .models import Venue


class VenueFilterForm(forms.Form):
    city = forms.CharField(required=False, max_length=100)
    zip_code = forms.CharField(required=False, max_length=20)


class VenueCreateForm(forms.ModelForm):
    class Meta:
        model = Venue
        fields = [
            "name",
            "description",
            "address",
            "city",
            "zip_code",
            "services_and_offers",
            "association_proof",
        ]