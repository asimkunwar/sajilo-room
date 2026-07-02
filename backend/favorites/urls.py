from django.urls import path

from .views import (
    FavoriteCreateView,
    FavoriteListView,
    FavoriteDeleteView,
)

urlpatterns = [
    path("", FavoriteListView.as_view(), name="favorite-list"),
    path("add/", FavoriteCreateView.as_view(), name="favorite-add"),
    path("<int:pk>/delete/", FavoriteDeleteView.as_view(), name="favorite-delete"),
]