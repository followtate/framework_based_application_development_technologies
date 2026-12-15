"""Формы для категорий."""

from django import forms

from .models import Category


class CategoryForm(forms.ModelForm):
    """Создание и редактирование категории."""

    class Meta:
        model = Category
        fields = ("name", "description", "sources")
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Название категории",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Описание (необязательно)",
            }),
            "sources": forms.SelectMultiple(attrs={
                "class": "form-select",
                "size": 8,
            }),
        }
        labels = {
            "name": "Название",
            "description": "Описание",
            "sources": "Источники",
        }

    def clean_name(self):
        """Название: минимум 2 символа, без дублей."""
        name = self.cleaned_data["name"].strip()
        if len(name) < 2:
            raise forms.ValidationError(
                "Название должно содержать минимум 2 символа."
            )
        qs = Category.objects.filter(name__iexact=name)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError(
                "Категория с таким названием уже существует."
            )
        return name