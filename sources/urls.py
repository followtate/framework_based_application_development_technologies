from django.urls import path
from . import views

app_name = "sources"

urlpatterns = [
    path("", views.SourceListView.as_view(), name="list"),
    path("search/", views.SourceSearchView.as_view(), name="search"),
    path("stats/", views.StatsView.as_view(), name="stats"),
    path("<int:source_id>/", views.SourceDetailView.as_view(), name="detail"),
    path("create/", views.SourceCreateView.as_view(), name="create"),
    path("<int:source_id>/edit/", views.SourceUpdateView.as_view(), name="update"),
    path("<int:source_id>/delete/", views.SourceDeleteView.as_view(), name="delete"),
]