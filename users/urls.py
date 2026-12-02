"""Маршруты приложения Users."""

from . import views

from django.urls import path


app_name = "users"

urlpatterns = [
    path("list/", views.users_list, name="list"),
    path("register/", views.users_register, name="register"),
    path("login/", views.users_login, name="login"),
    path("logout/", views.users_logout, name="logout"),
    path("edit-profile/", views.edit_profile, name="edit_profile"),
    path("change-password/", views.change_password, name="change_password"),
    path("<int:user_id>/", views.user_detail, name="detail"),
]
