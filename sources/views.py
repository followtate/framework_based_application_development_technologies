# sources/views.py
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
)

from categories.models import Category
from core.mixins import DataMixin, PaginatedListMixin
from .forms import SourceForm, SourceFilterForm
from .models import Source

ALLOWED_SORT_FIELDS = {
    "title": "title",
    "author": "author",
    "year": "year",
    "type": "type",
}


class SourceListView(PaginatedListMixin, ListView):
    model = Source
    template_name = "sources/source_list.html"
    context_object_name = "sources"
    title = "Источники"
    page_title = "Список источников"

    def get_queryset(self):
        queryset = super().get_queryset()
        self.filter_form = SourceFilterForm(self.request.GET)
        if self.filter_form.is_valid():
            q = self.filter_form.cleaned_data.get("q", "").strip()
            if q:
                queryset = queryset.filter(
                    Q(title__icontains=q) | Q(author__icontains=q)
                )
            source_type = self.filter_form.cleaned_data.get("type", "").strip()
            if source_type:
                queryset = queryset.filter(type=source_type)
            year_from = self.filter_form.cleaned_data.get("year_from")
            if year_from:
                queryset = queryset.filter(year__gte=year_from)
            sort_key = self.filter_form.cleaned_data.get("sort", "title")
            order_field = ALLOWED_SORT_FIELDS.get(sort_key, "title")
            queryset = queryset.order_by(order_field)
        return queryset.exclude(year__lt=1900)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["filter_form"] = self.filter_form
        context["types"] = Source.SourceType.choices
        return context


class SourceDetailView(DetailView):
    model = Source
    template_name = "sources/source_detail.html"
    context_object_name = "source"
    pk_url_kwarg = "source_id"

    def get_queryset(self):
        return Source.objects.prefetch_related("categories")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = f"Источник: {self.object.title}"
        return context


class SourceSearchView(DataMixin, ListView):
    model = Source
    template_name = "sources/search.html"
    context_object_name = "sources"
    title = "Поиск источников"

    def get_queryset(self):
        query = self.request.GET.get("q", "").strip()
        if query:
            return Source.objects.filter(
                Q(title__icontains=query) | Q(author__icontains=query)
            ).order_by("title")
        return Source.objects.none()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "").strip()
        return context


class StatsView(DataMixin, TemplateView):
    template_name = "sources/stats.html"
    title = "Статистика"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["by_type"] = (
            Source.objects.values("type")
            .annotate(count=Count("id"))
            .order_by("-count")
        )
        context["top_categories"] = (
            Category.objects.annotate(count=Count("sources"))
            .filter(count__gte=1)
            .order_by("-count", "name")
        )
        return context


class SourceCreateView(LoginRequiredMixin, CreateView):
    model = Source
    form_class = SourceForm
    template_name = "sources/source_form.html"
    success_url = reverse_lazy("sources:list")

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f"Источник «{self.object.title}» создан.")
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Новый источник"
        return context


class SourceUpdateView(LoginRequiredMixin, UpdateView):
    model = Source
    form_class = SourceForm
    template_name = "sources/source_form.html"
    pk_url_kwarg = "source_id"
    success_url = reverse_lazy("sources:list")

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Источник обновлён.")
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = f"Редактирование: {self.object.title}"
        context["source"] = self.object
        return context


class SourceDeleteView(LoginRequiredMixin, DeleteView):
    model = Source
    template_name = "sources/source_confirm_delete.html"
    pk_url_kwarg = "source_id"
    success_url = reverse_lazy("sources:list")

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Источник удалён.")
        return response