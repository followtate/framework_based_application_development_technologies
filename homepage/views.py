# homepage/views.py
from django.db.models import Count
from django.shortcuts import render
from django.views.generic import TemplateView

from categories.models import Category
from reading_lists.models import ReadingList
from sources.models import Source


class IndexView(TemplateView):
    template_name = "homepage/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["stats"] = {
            "sources_count": Source.objects.count(),
            "categories_count": Category.objects.count(),
            "lists_count": ReadingList.objects.count(),
            "by_type": Source.objects.values("type")
            .annotate(count=Count("id"))
            .order_by("-count"),
        }
        context["title"] = "Главная"
        return context


def page_not_found(request, exception):
    return render(request, "404.html", status=404)