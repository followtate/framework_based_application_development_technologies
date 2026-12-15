"""Модель пользователя-владельца списков литературы."""

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Пользователь системы — владелец списков литературы."""

    full_name = models.CharField(
        max_length=150,
        verbose_name="ФИО",
        blank=True,
    )

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        ordering = ["username"]

    def __str__(self) -> str:
        return f"{self.full_name or self.username} ({self.username})"