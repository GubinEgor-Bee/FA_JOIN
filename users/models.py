from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models

from core.validators import git_hub_url
from .validators import phone_number


MAX_NAME_LENGTH = 124
MAX_SURNAME_LENGTH = 124
MAX_PHONE_LENGTH = 12
MAX_ABOUT_LENGTH = 256


class UserManager(BaseUserManager):
    """Кастомный менеджер для модели User (логин по email)."""

    def create_user(
            self, email, name, surname, phone, password=None, **extra_fields
    ):
        """Создаёт и возвращает обычного пользователя."""
        if not email:
            raise ValueError('Email обязателен')
        if not name:
            raise ValueError('Имя обязательно')
        if not surname:
            raise ValueError('Фамилия обязательна')
        if not phone:
            raise ValueError('Телефон обязателен')

        email = self.normalize_email(email)
        user = self.model(
            email=email,
            name=name,
            surname=surname,
            phone=phone,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(
            self, email, name, surname, phone, password=None, **extra_fields
    ):
        """Создаёт и возвращает суперпользователя."""
        extra_fields.setdefault('is_staff', True)

        return self.create_user(
            email, name, surname, phone, password, **extra_fields
        )


class User(AbstractBaseUser):
    """Кастомная модель пользователя (логин по email)."""

    email = models.EmailField(unique=True)
    name = models.CharField(max_length=MAX_NAME_LENGTH)
    surname = models.CharField(max_length=MAX_SURNAME_LENGTH)
    avatar = models.ImageField(upload_to='avatars/')
    phone = models.CharField(
        max_length=MAX_PHONE_LENGTH,
        unique=True,
        null=True,
        blank=True,
        validators=(phone_number,)
    )
    github_url = models.URLField(blank=True, validators=(git_hub_url,))
    about = models.TextField(max_length=MAX_ABOUT_LENGTH, blank=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    favorites = models.ManyToManyField(
        'projects.Project',
        blank=True,
        related_name='interested_users'
    )

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name', 'surname', 'phone']

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ['id']

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        """Проверяет наличие конкретного права."""
        return self.is_staff

    def has_module_perms(self, app_label):
        """Проверяет доступ к модулю приложения."""
        return self.is_staff
