from django.urls import path
from .views import (
    PropertyCreateView,
    PropertyListView,
    MyPropertyListView,
    PropertyDetailView,
    PropertyUpdateView,
    PropertyDeleteView,
    PropertyImageUploadView
)

urlpatterns = [
    path("", PropertyListView.as_view(), name="property-list"),
    path("create/", PropertyCreateView.as_view(), name="property-create"),
    path("my/", MyPropertyListView.as_view(), name="my-properties"),
    path("<int:pk>/", PropertyDetailView.as_view(), name="property-detail"),
    path("<int:pk>/update/", PropertyUpdateView.as_view(), name="property-update"),
    path("<int:pk>/delete/", PropertyDeleteView.as_view(), name="property-delete"),
    path(
    "<int:pk>/images/",
    PropertyImageUploadView.as_view(),
    name="property-image-upload",
),
    
]