"""Сигналы приложения Users."""

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import User
from .services import generate_avatar_for_user


@receiver(post_save, sender=User)
def create_user_avatar(sender, instance, created, **kwargs):
    """Генерирует аватарку только при создании нового пользователя."""
    if created and not instance.avatar:
        avatar_content = generate_avatar_for_user(instance)
        instance.avatar.save(
            f'{instance.name}_avatar.png',
            avatar_content,
            save=True
        )
