"""Административная панель для пользователей."""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Административная модель пользователя."""

    list_display = ("username", "email", "full_name", "is_staff", "date_joined")
    list_filter = ("is_staff", "is_superuser", "is_active", "groups")
    search_fields = ("username", "email", "full_name")
    ordering = ("username",)

    fieldsets = BaseUserAdmin.fieldsets + (
        ("Дополнительно", {"fields": ("full_name",)}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ("Дополнительно", {"fields": ("full_name",)}),
    )