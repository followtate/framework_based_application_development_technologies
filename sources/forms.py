"""Формы для источников."""

from datetime import date

from django import forms

from .models import Source


class SourceForm(forms.ModelForm):
    """Создание и редактирование источника."""

    class Meta:
        model = Source
        fields = ("title", "author", "year", "type", "cover")
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Название источника",
            }),
            "author": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Автор",
            }),
            "year": forms.NumberInput(attrs={
                "class": "form-control",
                "min": 0,
            }),
            "type": forms.Select(attrs={"class": "form-select"}),
            "cover": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }
        labels = {
            "title": "Название",
            "author": "Автор",
            "year": "Год издания",
            "type": "Тип",
            "cover": "Обложка",
        }
        help_texts = {
            "title": "Полное название книги, статьи или ссылки",
            "year": "Год издания (не позже следующего года)",
        }

    def clean_year(self):
        """Проверить корректность года."""
        year = self.cleaned_data["year"]
        if year < 0 or year > date.today().year + 1:
            raise forms.ValidationError(
                "Год должен быть в диапазоне от 0 до следующего года."
            )
        return year

    def clean(self):
        """Для книги автор обязателен."""
        cleaned = super().clean()
        author = cleaned.get("author", "").strip()
        source_type = cleaned.get("type")
        if source_type == "книга" and not author:
            self.add_error("author", "Для книги автор обязателен.")
        return cleaned


class SourceFilterForm(forms.Form):
    """Форма фильтрации и поиска источников."""

    q = forms.CharField(
        required=False,
        label="Поиск",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Название или автор",
        }),
    )
    type = forms.ChoiceField(
        required=False,
        label="Тип",
        choices=[("", "Все типы")] + list(Source.SourceType.choices),
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    year_from = forms.IntegerField(
        required=False,
        label="Год от",
        min_value=0,
        widget=forms.NumberInput(attrs={"class": "form-control"}),
    )
    sort = forms.ChoiceField(
        required=False,
        label="Сортировка",
        choices=[
            ("title", "По названию"),
            ("author", "По автору"),
            ("year", "По году"),
        ],
        widget=forms.Select(attrs={"class": "form-select"}),
    )