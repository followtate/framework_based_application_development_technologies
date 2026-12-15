from django.urls import path
from . import views

app_name = "lists"

urlpatterns = [
    path("", views.ReadingListView.as_view(), name="list"),
    path("<int:list_id>/", views.ReadingListDetailView.as_view(), name="detail"),
    path("create/", views.ReadingListCreateView.as_view(), name="create"),
    path("<int:list_id>/edit/", views.ReadingListUpdateView.as_view(), name="update"),
    path("<int:list_id>/add/", views.ReadingListItemCreateView.as_view(), name="item_create"),
]