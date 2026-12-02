"""Формы приложения Projects."""

from django import forms

from .models import Project


TEXTAREA_ROWS = 5


class CreateOrEditProjectsForm(forms.ModelForm):
    """Форма создания и редактирования проекта."""

    class Meta:
        model = Project
        fields = ('name', 'description', 'github_url', 'status')

        labels = {
            "name": "Название",
            "description": "Описание",
            "github_url": "Ссылка на GitHub",
            "status": "Статус",
        }

        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Название проекта'}),
            'description': forms.Textarea(attrs={
                'placeholder': 'Описание проекта',
                'rows': TEXTAREA_ROWS,
            }),
            'github_url': forms.URLInput(attrs={
                'placeholder': 'https://github.com/username/repo'
            }),
        }
