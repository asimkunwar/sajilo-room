from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Favorite
from .serializers import FavoriteSerializer

from properties.models import Property


class FavoriteCreateView(generics.CreateAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        property_id = request.data.get("property")

        if not property_id:
            return Response(
                {"detail": "Property is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            property_obj = Property.objects.get(pk=property_id)
        except Property.DoesNotExist:
            return Response(
                {"detail": "Property not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        # Prevent owner from favoriting own property
        if property_obj.owner == request.user:
            return Response(
                {"detail": "You cannot favorite your own property."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        favorite, created = Favorite.objects.get_or_create(
            user=request.user,
            property=property_obj,
        )

        if not created:
            return Response(
                {"detail": "Property already in favorites."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer = self.get_serializer(favorite)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class FavoriteListView(generics.ListAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(
            user=self.request.user
        ).order_by("-created_at")


class FavoriteDeleteView(generics.DestroyAPIView):
    serializer_class = FavoriteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(
            user=self.request.user
        )