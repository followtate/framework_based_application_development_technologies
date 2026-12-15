from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView

from core.mixins import PaginatedListMixin
from .forms import ReadingListForm, ReadingListItemForm
from .models import ReadingList, ReadingListItem


class ReadingListView(LoginRequiredMixin, PaginatedListMixin, ListView):
    model = ReadingList
    template_name = "reading_lists/list_list.html"
    context_object_name = "lists"
    title = "Списки литературы"
    page_title = "Мои списки"

    def get_queryset(self):
        return (
            ReadingList.objects.filter(owner=self.request.user)
            .select_related("owner")
            .annotate(
                total_sources=Count("items"),
                completed_sources=Count(
                    "items",
                    filter=Q(items__status=ReadingListItem.ReadingStatus.DONE),
                ),
            )
            .order_by("-created_at")
        )


class ReadingListDetailView(LoginRequiredMixin, DetailView):
    model = ReadingList
    template_name = "reading_lists/list_detail.html"
    context_object_name = "reading_list"
    pk_url_kwarg = "list_id"

    def get_queryset(self):
        return ReadingList.objects.filter(owner=self.request.user).select_related("owner")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["items"] = self.object.items.select_related("source", "category")
        context["title"] = f"Список: {self.object.title}"
        return context


class ReadingListCreateView(LoginRequiredMixin, CreateView):
    model = ReadingList
    form_class = ReadingListForm
    template_name = "reading_lists/list_form.html"
    success_url = reverse_lazy("lists:list")

    def form_valid(self, form):
        form.instance.owner = self.request.user  # владелец — текущий пользователь
        response = super().form_valid(form)
        messages.success(self.request, "Список создан.")
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Новый список"
        return context


class ReadingListUpdateView(LoginRequiredMixin, UpdateView):
    model = ReadingList
    form_class = ReadingListForm
    template_name = "reading_lists/list_form.html"
    pk_url_kwarg = "list_id"
    success_url = reverse_lazy("lists:list")

    def get_queryset(self):
        return ReadingList.objects.filter(owner=self.request.user)

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Список обновлён.")
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = f"Редактирование: {self.object.title}"
        context["reading_list"] = self.object
        return context


class ReadingListItemCreateView(LoginRequiredMixin, CreateView):
    model = ReadingListItem
    form_class = ReadingListItemForm
    template_name = "reading_lists/item_form.html"

    def dispatch(self, request, *args, **kwargs):
        self.reading_list = get_object_or_404(
            ReadingList, id=kwargs["list_id"], owner=request.user
        )
        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["reading_list"] = self.reading_list
        return kwargs

    def form_valid(self, form):
        form.instance.reading_list = self.reading_list
        response = super().form_valid(form)
        messages.success(self.request, "Источник добавлен в список.")
        return response

    def get_success_url(self):
        return reverse_lazy("lists:detail", kwargs={"list_id": self.reading_list.id})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["reading_list"] = self.reading_list
        context["title"] = "Добавить источник в список"
        return context