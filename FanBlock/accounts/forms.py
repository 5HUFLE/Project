from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()


class SignUpForm(UserCreationForm):
    PUBLIC_ROLE_CHOICES = [
        (User.Role.FAN, "Fan / Organizer"),
        (User.Role.VENUE_OWNER, "Venue Owner"),
    ]

    role = forms.ChoiceField(choices=PUBLIC_ROLE_CHOICES, initial=User.Role.FAN)

    class Meta:
        model = User
        fields = ("username", "email", "role", "city", "zip_code")

    def clean_email(self):
        email = self.cleaned_data.get("email", "").strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def clean_city(self):
        return self.cleaned_data.get("city", "").strip().title()

    def clean_zip_code(self):
        return self.cleaned_data.get("zip_code", "").strip()


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("city", "zip_code", "favorite_clubs", "favorite_leagues")
        widgets = {
            "favorite_clubs": forms.CheckboxSelectMultiple(),
            "favorite_leagues": forms.CheckboxSelectMultiple(),
        }

    def clean_city(self):
        return self.cleaned_data.get("city", "").strip().title()

    def clean_zip_code(self):
        return self.cleaned_data.get("zip_code", "").strip()