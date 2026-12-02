"""API-эндпоинты приложения Projects."""

from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from projects.models import Project


STATUS_OPEN = "open"
STATUS_CLOSED = "closed"

RESPONSE_STATUS_KEY = "status"


@api_view(['POST'])
def toggle_favorite(request, project_id):
    """Добавление/удаление проекта в избранное."""
    if request.user.is_authenticated:
        project = get_object_or_404(
            Project, pk=project_id
        )
        is_favorites_project = request.user.favorites.filter(
            pk=project.id
        ).exists()

        if is_favorites_project:
            request.user.favorites.remove(project)
            favorited = False
        else:
            request.user.favorites.add(project)
            favorited = True
        return Response({
            RESPONSE_STATUS_KEY: "ok",
            "favorited": favorited
        })

    return Response(
        {RESPONSE_STATUS_KEY: "error"},
        status=status.HTTP_401_UNAUTHORIZED
    )


@api_view(["POST"])
def projects_complete(request, project_id):
    """Завершение проекта автором."""
    project = get_object_or_404(
        Project, pk=project_id
    )
    if (
        request.user.is_authenticated
        and request.user == project.owner
        and project.status.lower() == STATUS_OPEN
    ):

        project.status = STATUS_CLOSED
        project.save()

        return Response({
            RESPONSE_STATUS_KEY: "ok",
            "project_status": STATUS_CLOSED
        })

    return Response(
        {RESPONSE_STATUS_KEY: "error"},
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(["POST"])
def toggle_participate(request, project_id):
    """Добавление/удаление пользователя в участники проекта."""
    project = get_object_or_404(
        Project, pk=project_id
    )
    if not request.user.is_authenticated:
        return Response(
            {RESPONSE_STATUS_KEY: "error"},
            status=status.HTTP_401_UNAUTHORIZED
        )
    is_participant_project = project.participants.filter(
        pk=request.user.id
    ).exists()
    if is_participant_project:
        project.participants.remove(request.user)
        participant = False
    else:
        project.participants.add(request.user)
        participant = True
    return Response({
        RESPONSE_STATUS_KEY: "ok",
        "participant": participant
    })
