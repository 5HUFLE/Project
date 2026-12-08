from django.shortcuts import render , redirect
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth.views import LoginView
from django.core.mail import send_mail
from django.urls import reverse
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from .forms import ProfileUpdateForm, SignUpForm
from django.views.decorators.http import require_POST
# Create your views here.


User = get_user_model()


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("accounts:profile")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)
            verify_url = request.build_absolute_uri(
                reverse("accounts:verify_email", kwargs={"uidb64": uid, "token": token})
            )
            send_mail(
                subject="Verify your FanBlock account",
                message=f"Click this link to verify your email:\n\n{verify_url}",
                from_email=None,
                recipient_list=[user.email],
            )
            messages.success(
                request,
                "Account created! Check your terminal/email for the verification link.",
            )
            return redirect("accounts:login")
    else:
        form = SignUpForm()

    return render(request, "accounts/signup.html", {"form": form})


def verify_email_view(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        if user.is_verified:
            messages.info(request, "Your email is already verified.")
        else:
            user.is_verified = True
            user.save(update_fields=["is_verified"])
            messages.success(request, "Email verified! You can now log in and create events.")
    else:
        messages.error(request, "Verification link is invalid or expired.")

    return redirect("accounts:login")


def _send_verification_email(request, user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    verify_url = request.build_absolute_uri(
        reverse("accounts:verify_email", kwargs={"uidb64": uid, "token": token})
    )
    send_mail(
        subject="Verify your FanBlock account",
        message=f"Click this link to verify your email:\n\n{verify_url}",
        from_email=None,
        recipient_list=[user.email],
    )

class FanBlockLoginView(LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True

    def form_valid(self, form):
        user = form.get_user()
        if user.is_suspended:
            messages.error(self.request, "This account has been suspended.")
            return redirect("accounts:login")
        return super().form_valid(form)


@login_required
def profile_view(request):
    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("accounts:profile")
    else:
        form = ProfileUpdateForm(instance=request.user)

    organized_events = request.user.organized_events.filter(
        is_removed=False
    ).order_by("start_time")

    user_rsvps = (
        request.user.rsvps.select_related("event")
        .filter(event__is_removed=False)
        .order_by("event__start_time")
    )

    return render(
        request,
        "accounts/profile.html",
        {
            "form": form,
            "organized_events": organized_events,
            "user_rsvps": user_rsvps,
        },
    )

@login_required
@require_POST
def resend_verification_view(request):
    if request.user.is_verified:
        messages.info(request, "Your email is already verified.")
    else:
        _send_verification_email(request, request.user)
        messages.success(
            request,
            "Verification email resent! Check your terminal/email for the link.",
        )
    return redirect("accounts:profile")