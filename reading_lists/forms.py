"""Формы для списков литературы."""

from django import forms

from .models import ReadingList, ReadingListItem


class ReadingListForm(forms.ModelForm):
    class Meta:
        model = ReadingList
        fields = ("title", "status")  # owner убрали
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Название списка",
            }),
            "status": forms.Select(attrs={"class": "form-select"}),
        }

class ReadingListItemForm(forms.ModelForm):
    """Добавление источника в список."""

    class Meta:
        model = ReadingListItem
        fields = ("source", "category", "status")
        widgets = {
            "source": forms.Select(attrs={"class": "form-select"}),
            "category": forms.Select(attrs={"class": "form-select"}),
            "status": forms.Select(attrs={"class": "form-select"}),
        }
        labels = {
            "source": "Источник",
            "category": "Категория",
            "status": "Статус чтения",
        }

    def __init__(self, *args, **kwargs):
        self.reading_list = kwargs.pop("reading_list", None)
        super().__init__(*args, **kwargs)
        if self.reading_list:
            existing = self.reading_list.items.values_list(
                "source_id", flat=True
            )
            self.fields["source"].queryset = (
                self.fields["source"].queryset.exclude(id__in=existing)
            )

    def clean(self):
        cleaned = super().clean()
        source = cleaned.get("source")
        if source and self.reading_list:
            if self.reading_list.items.filter(source=source).exists():
                self.add_error(
                    "source", "Этот источник уже есть в списке."
                )
        return cleaned