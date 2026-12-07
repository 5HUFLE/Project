from django.contrib.auth.views import LogoutView
from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [
    path("signup/", views.signup_view, name="signup"),
    path("verify/<uidb64>/<token>/", views.verify_email_view, name="verify_email"),
    path("login/", views.FanBlockLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("profile/", views.profile_view, name="profile"),
    path("verify/resend/", views.resend_verification_view, name="resend_verification"),
]