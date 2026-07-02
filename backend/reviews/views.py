from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response

from .models import Review
from .serializers import ReviewSerializer
from properties.models import Property
from rest_framework import serializers

class ReviewCreateView(generics.CreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        property_id = self.request.data.get("property")

        try:
            property_obj = Property.objects.get(id=property_id)
        except Property.DoesNotExist:
            raise serializers.ValidationError(
                {"property": "Property not found."}
            )

        if property_obj.owner == self.request.user:
            raise serializers.ValidationError(
                {"detail": "You cannot review your own property."}
            )

        serializer.save(
            user=self.request.user,
            property=property_obj,
        )

class PropertyReviewListView(generics.ListAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Review.objects.filter(
            property_id=self.kwargs["property_id"]
        ).order_by("-created_at")
        
class ReviewUpdateView(generics.UpdateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Review.objects.filter(
            user=self.request.user
        )
        
class ReviewDeleteView(generics.DestroyAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Review.objects.filter(
            user=self.request.user
        )