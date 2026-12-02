"""View-функции приложения Projects."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from core.utils import paginate
from .forms import CreateOrEditProjectsForm
from .models import Project


def projects_list(request):
    """Список всех проектов, отсортированных от новых к старым с пагинацией."""
    projects = (
        Project.objects
        .select_related("owner")
        .all()
        .order_by("-created_at")
    )
    page_obj = paginate(request, projects)
    return render(
        request, "projects/project_list.html", {"page_obj": page_obj}
    )


@login_required
def projects_favorites(request):
    """Список избранных проектов текущего пользователя."""
    projects = (
        request.user
        .favorites
        .select_related("owner")
        .prefetch_related('participants')
        .all()
    )
    return render(
        request, "projects/favorite_projects.html", {"projects": projects}
    )


def project_detail(request, project_id):
    """Детальная страница проекта."""
    project = get_object_or_404(
        Project.objects.select_related("owner")
        .prefetch_related("participants"),
        pk=project_id
    )
    return render(
        request, "projects/project-details.html", {"project": project}
    )


def create_project(request):
    """Создание нового проекта. Автор автоматически становится участником."""
    if request.user.is_authenticated:
        if request.method == "POST":
            form = CreateOrEditProjectsForm(request.POST)
            if form.is_valid():
                project = form.save(commit=False)
                project.owner = request.user
                project.save()
                project.participants.add(request.user)
                return redirect("project:detail", project_id=project.id)
        else:
            form = CreateOrEditProjectsForm()
        return render(
            request,
            "projects/create-project.html",
            {"form": form, "is_edit": False}
        )
    else:
        return redirect("users:login")


def edit_project(request, project_id):
    """Редактирование проекта. Только для автора."""
    project = get_object_or_404(Project, pk=project_id)

    if request.user != project.owner:
        return redirect('project:detail', project_id=project.id)

    if request.method == "POST":
        form = CreateOrEditProjectsForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect("project:detail", project_id=project.id)

    else:
        form = CreateOrEditProjectsForm(instance=project)
    return render(
        request,
        "projects/create-project.html",
        {"form": form, "is_edit": True}
    )
