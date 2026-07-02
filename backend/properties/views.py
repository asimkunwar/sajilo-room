from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import Property
from .serializers import (
    PropertyListSerializer,
    PropertyDetailSerializer,
    PropertyImageSerializer,
)
from .permissions import IsOwner
from .filters import PropertyFilter


class PropertyCreateView(generics.CreateAPIView):
    serializer_class = PropertyDetailSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class PropertyListView(generics.ListAPIView):
    queryset = Property.objects.filter(
        available=True
    ).order_by("-created_at")

    serializer_class = PropertyListSerializer
    permission_classes = [AllowAny]

    filter_backends = [DjangoFilterBackend]
    filterset_class = PropertyFilter


class MyPropertyListView(generics.ListAPIView):
    serializer_class = PropertyListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Property.objects.filter(
            owner=self.request.user
        ).order_by("-created_at")


class PropertyDetailView(generics.RetrieveAPIView):
    queryset = Property.objects.filter(
        available=True
    )

    serializer_class = PropertyDetailSerializer
    permission_classes = [AllowAny]


class PropertyUpdateView(generics.UpdateAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializer
    permission_classes = [IsAuthenticated, IsOwner]

    def patch(self, request, *args, **kwargs):
        kwargs["partial"] = True
        return self.update(request, *args, **kwargs)


class PropertyDeleteView(generics.DestroyAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializer
    permission_classes = [IsAuthenticated, IsOwner]


class PropertyImageUploadView(generics.CreateAPIView):
    serializer_class = PropertyImageSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            property_obj = Property.objects.get(pk=pk)
        except Property.DoesNotExist:
            return Response(
                {"detail": "Property not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        # Only owner can upload images
        if property_obj.owner != request.user:
            return Response(
                {"detail": "You can only upload images to your own property."},
                status=status.HTTP_403_FORBIDDEN,
            )

        image_count = property_obj.images.count()

        # Maximum 10 images
        if image_count >= 10:
            return Response(
                {"detail": "Maximum 10 images allowed."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        data = request.data.copy()

        # First uploaded image becomes cover automatically
        if image_count == 0:
            data["is_cover"] = True

        # If uploaded image is marked as cover,
        # remove previous cover image
        if str(data.get("is_cover")).lower() == "true":
            property_obj.images.update(is_cover=False)

        serializer = PropertyImageSerializer(data=data)

        if serializer.is_valid():
            serializer.save(property=property_obj)
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )