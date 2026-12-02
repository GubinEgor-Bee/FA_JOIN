"""Формы приложения Users."""

from django import forms
from django.contrib.auth import get_user_model

from .utils import validate_phone_unique


User = get_user_model()


class UserRegisterForm(forms.ModelForm):
    """Форма регистрации нового пользователя."""

    password = forms.CharField(label="Пароль", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ("name", "surname", "email", "password")

        labels = {
            "name": "Имя",
            "surname": "Фамилия",
        }

    def save(self, commit=True):
        """Сохраняет пользователя с хешированием пароля."""
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user


class UserLoginForm(forms.Form):
    """Форма авторизации пользователя."""

    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)


class UserEditProfileForm(forms.ModelForm):
    """Форма редактирования профиля пользователя."""

    class Meta:
        model = User
        fields = ("name", "surname", "avatar", "about", "phone", "github_url")

        labels = {
            "name": "Имя",
            "surname": "Фамилия",
            "about": "Обо мне",
            "phone": "Номер телефона",
            "github_url": "Ссылка на профиль GitHub",
        }

    def clean_phone(self):
        """Валидация номера через функцию validate_phone_unique."""
        return validate_phone_unique(
            phone=self.cleaned_data.get("phone"),
            exclude_user=self.instance,
        )
