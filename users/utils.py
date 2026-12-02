"""Вспомогательные функции приложения Users."""

from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model

User = get_user_model()

PREFIX_8 = '8'
PREFIX_PLUS_7 = '+7'


def validate_phone_unique(phone: str, exclude_user=None) -> str:
    """Нормализует номер телефона и проверяет уникальность."""
    if not phone:
        return phone

    if phone[0] == PREFIX_8:
        phone = PREFIX_PLUS_7 + phone[1:]

    if User.objects.filter(phone=phone).exclude(pk=exclude_user.pk).exists():
        raise ValidationError("Номер телефона уже зарегистрирован")

    return phone
