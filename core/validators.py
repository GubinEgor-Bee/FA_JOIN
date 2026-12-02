"""Общие валидаторы проекта."""

import re

from django.core.exceptions import ValidationError


ERROR_INVALID_GITHUB = 'Введите корректную ссылку на GitHub.'
GITHUB_URL_PATTERN = r'^https?://(www\.)?github\.com(/|$)'


def git_hub_url(value: str):
    """Проверяет, что ссылка ведёт на GitHub."""
    if not re.match(GITHUB_URL_PATTERN, value):
        raise ValidationError(ERROR_INVALID_GITHUB)
