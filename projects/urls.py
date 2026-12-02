"""Маршруты приложения Projects."""

from django.urls import path

from . import views
from .api_projects import api


app_name = "project"

urlpatterns = [
    path("list/", views.projects_list, name="list"),
    path("favorites/", views.projects_favorites, name="favorites"),
    path("create-project/", views.create_project, name="create_project"),
    path("<int:project_id>/", views.project_detail, name="detail"),
    path("<int:project_id>/edit/", views.edit_project, name="edit_project"),
    path(
        "<int:project_id>/toggle-favorite/",
        api.toggle_favorite,
        name="toggle_favorite"
    ),
    path(
        "<int:project_id>/toggle-participate/",
        api.toggle_participate,
        name="toggle_participate"
    ),
    path(
        "<int:project_id>/complete/",
        api.projects_complete,
        name="complete"
    ),
]
