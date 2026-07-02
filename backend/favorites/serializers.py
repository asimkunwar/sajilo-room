from rest_framework import serializers

from .models import Favorite
from properties.serializers import PropertyListSerializer


class FavoriteSerializer(serializers.ModelSerializer):
    property = PropertyListSerializer(read_only=True)

    class Meta:
        model = Favorite
        fields = [
            "id",
            "property",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
        ]