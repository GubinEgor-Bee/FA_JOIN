"""View-функции приложения Users."""

from django.contrib.auth import (
    authenticate,
    get_user_model,
    login,
    logout,
    update_session_auth_hash,
)
from django.contrib.auth.forms import PasswordChangeForm
from django.shortcuts import get_object_or_404, redirect, render

from core.utils import paginate
from .forms import UserEditProfileForm, UserLoginForm, UserRegisterForm


User = get_user_model()

FILTER_OWNERS_OF_FAVORITE = 'owners-of-favorite-projects'
FILTER_OWNERS_OF_PARTICIPATING = 'owners-of-participating-projects'
FILTER_INTERESTED_IN_MY = 'interested-in-my-projects'
FILTER_PARTICIPANTS_OF_MY = 'participants-of-my-projects'


def users_list(request):
    """Список пользователей с возможностью фильтрации."""
    participants = User.objects.all().order_by("-id")
    active_skill = None
    active_filter = None

    if request.user.is_authenticated:
        if active_filter := request.GET.get("filter"):
            if active_filter == FILTER_OWNERS_OF_FAVORITE:
                projects = request.user.favorites.all()
                participants = (
                    User.objects.filter(owned_projects__in=projects)
                    .distinct()
                    .order_by("id")
                )

            elif active_filter == FILTER_OWNERS_OF_PARTICIPATING:
                projects = request.user.participated_projects.all()
                participants = (
                    User.objects.filter(owned_projects__in=projects)
                    .distinct()
                    .order_by("id")
                )

            elif active_filter == FILTER_INTERESTED_IN_MY:
                projects = request.user.owned_projects.all()
                participants = (
                    User.objects.filter(favorites__in=projects)
                    .distinct()
                    .order_by("id")
                )

            elif active_filter == FILTER_PARTICIPANTS_OF_MY:
                projects = request.user.owned_projects.all()
                participants = (
                    User.objects.filter(participated_projects__in=projects)
                    .distinct()
                    .order_by("id")
                )

            else:
                active_filter = None

    page_obj = paginate(request, participants)
    return render(
        request,
        "users/participants.html",
        {
            "page_obj": page_obj,
            "active_filter": active_filter,
            "active_skill": active_skill,
        },
    )


def user_detail(request, user_id):
    """Детальная страница пользователя."""
    user = get_object_or_404(
        User.objects.prefetch_related("owned_projects"),
        pk=user_id
    )
    return render(request, "users/user-details.html", {"user": user})


def users_register(request):
    """Регистрация нового пользователя."""
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("users:login")
    else:
        form = UserRegisterForm()
    return render(request, "users/register.html", {"form": form})


def users_login(request):
    """Авторизация пользователя."""
    if request.method == "POST":
        form = UserLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            user = authenticate(request, email=email, password=password)

            if user:
                login(request, user)
                return redirect("project:list")
            form.add_error(None, "Неверный имейл или пароль")
    else:
        form = UserLoginForm()
    return render(request, "users/login.html", {"form": form})


def edit_profile(request):
    """Редактирование профиля текущего пользователя."""
    instance = request.user
    if request.method == "POST":
        form = UserEditProfileForm(
            request.POST, request.FILES, instance=instance
        )
        if form.is_valid():
            form.save()
            return redirect("users:detail", user_id=request.user.id)
    else:
        form = UserEditProfileForm(instance=instance)
    return render(request, "users/edit_profile.html", {"form": form})


def change_password(request):
    """Смена пароля текущего пользователя."""
    if request.method == "POST":
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect("users:detail", user_id=request.user.id)
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, "users/change_password.html", {"form": form})


def users_logout(request):
    """Выход из аккаунта."""
    logout(request)
    return redirect("project:list")
