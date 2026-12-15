# core/mixins.py
from django.views.generic import ListView


class DataMixin:
    """Примесь для добавления заголовка страницы в контекст."""
    title = None
    page_title = None

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.title:
            context['title'] = self.title
        if self.page_title:
            context['page_title'] = self.page_title
        return context


class PaginatedListMixin(DataMixin):
    """Примесь для ListView с пагинацией и сохранением GET-параметров."""
    paginate_by = 5

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.copy()
        query.pop('page', None)
        context['query_params'] = query.urlencode()
        return context