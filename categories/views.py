# categories/views.py
from django.contrib import messages
from django.db.models import Count
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView

from core.mixins import PaginatedListMixin
from .forms import CategoryForm
from .models import Category


class CategoryListView(PaginatedListMixin, ListView):
    model = Category
    template_name = "categories/category_list.html"
    context_object_name = "categories"
    title = "Категории"
    page_title = "Список категорий"

    def get_queryset(self):
        return Category.objects.annotate(
            source_count=Count("sources")
        ).order_by("name")


class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = "categories/category_form.html"
    success_url = reverse_lazy("categories:list")

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Категория создана.")
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Новая категория"
        return context


class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = "categories/category_form.html"
    pk_url_kwarg = "category_id"
    success_url = reverse_lazy("categories:list")

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Категория обновлена.")
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = f"Редактирование: {self.object.name}"
        context["category"] = self.object
        return context