"""Валидаторы для моделей."""

from django.core.exceptions import ValidationError


PHONE_LENGTH_WITH_8 = 11
PHONE_LENGTH_WITH_PLUS_7 = 12

PREFIX_8 = "8"
PREFIX_PLUS_7 = "+7"

ERROR_INVALID_PHONE = "Введите корректный номер телефона: 8XXXXXXXXXX или +7XXXXXXXXXX"


def phone_number(phone: str):
    """Проверяет формат номера телефона (8XXXXXXXXXX или +7XXXXXXXXXX)."""
    if phone[0] != PREFIX_8 and phone[:2] != PREFIX_PLUS_7:
        raise ValidationError(ERROR_INVALID_PHONE)
    if phone[0] == PREFIX_8 and len(phone) != PHONE_LENGTH_WITH_8:
        raise ValidationError(ERROR_INVALID_PHONE)
    if phone[:2] == PREFIX_PLUS_7 and len(phone) != PHONE_LENGTH_WITH_PLUS_7:
        raise ValidationError(ERROR_INVALID_PHONE)
