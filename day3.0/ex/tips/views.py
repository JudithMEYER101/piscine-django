import random
import time

from django.conf import settings
from django.contrib.auth import get_user_model, login, logout
from django.shortcuts import redirect, render
from .forms import LoginForm, RegisterForm, TipForm
from .models import Tip
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404



User = get_user_model()


def get_display_username(request):
    if request.user.is_authenticated:
        return request.user.username

    now = int(time.time())

    username = request.session.get("anonymous_username")
    expires_at = request.session.get("anonymous_username_expires_at", 0)

    if not username or now >= expires_at:
        username = random.choice(settings.ANONYMOUS_USERNAMES)
        request.session["anonymous_username"] = username
        request.session["anonymous_username_expires_at"] = now + 42

    return username


def home(request):
    tip_form = None

    if request.user.is_authenticated:
        if request.method == "POST":
            tip_form = TipForm(request.POST)

            if tip_form.is_valid():
                tip = tip_form.save(commit=False)
                tip.author = request.user
                tip.save()
                return redirect("home")
        else:
            tip_form = TipForm()

    tips = Tip.objects.all().order_by("-created_at")

    return render(request, "tips/home.html", {
        "display_username": get_display_username(request),
        "tip_form": tip_form,
        "tips": tips,
    })


def register_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
            )
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "tips/register.html", {
        "form": form,
        "display_username": get_display_username(request),
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            login(request, form.user)
            return redirect("home")
    else:
        form = LoginForm()

    return render(request, "tips/login.html", {
        "form": form,
        "display_username": get_display_username(request),
    })


def logout_view(request):
    logout(request)
    return redirect("home")

@login_required
def upvote_tip(request, tip_id):
    tip = get_object_or_404(Tip, id=tip_id)

    if request.user in tip.upvotes.all():
        tip.upvotes.remove(request.user)
    else:
        tip.downvotes.remove(request.user)
        tip.upvotes.add(request.user)

    return redirect("home")


@login_required
def downvote_tip(request, tip_id):
    tip = get_object_or_404(Tip, id=tip_id)

    if request.user == tip.author or request.user.can_downvote_tip():
        if request.user in tip.downvotes.all():
            tip.downvotes.remove(request.user)
        else:
            tip.upvotes.remove(request.user)
            tip.downvotes.add(request.user)

    return redirect("home")


@login_required
def delete_tip(request, tip_id):
    tip = get_object_or_404(Tip, id=tip_id)

    if request.user == tip.author or request.user.can_delete_tip():
        tip.delete()

    return redirect("home")