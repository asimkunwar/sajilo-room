from django.urls import path

from .views import (
    ReviewCreateView,
    PropertyReviewListView,
    ReviewUpdateView,
    ReviewDeleteView,
)

urlpatterns = [
    path(
        "",
        ReviewCreateView.as_view(),
        name="review-create",
    ),

    path(
        "property/<int:property_id>/",
        PropertyReviewListView.as_view(),
        name="property-reviews",
    ),

    path(
        "<int:pk>/update/",
        ReviewUpdateView.as_view(),
        name="review-update",
    ),

    path(
        "<int:pk>/delete/",
        ReviewDeleteView.as_view(),
        name="review-delete",
    ),
]