from rest_framework import serializers

from .models import Property, PropertyImage


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = [
            "id",
            "image",
            "is_cover",
            "uploaded_at",
        ]
        read_only_fields = [
            "id",
            "uploaded_at",
        ]

    def validate_image(self, value):
        import os

        # Maximum file size: 5 MB
        if value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError(
                "Image size must not exceed 5 MB."
            )

        allowed_extensions = [
            ".jpg",
            ".jpeg",
            ".png",
            ".webp",
        ]

        ext = os.path.splitext(value.name)[1].lower()

        if ext not in allowed_extensions:
            raise serializers.ValidationError(
                "Only JPG, JPEG, PNG and WEBP images are allowed."
            )

        return value


class PropertyListSerializer(serializers.ModelSerializer):
    cover_image = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = [
            "id",
            "property_type",
            "title",
            "price",
            "district",
            "municipality",
            "available",
            "wifi",
            "parking",
            "attached_bathroom",
            "cover_image",
        ]

    def get_cover_image(self, obj):
        request = self.context.get("request")

        cover = obj.images.filter(is_cover=True).first()

        if cover:
            if request:
                return request.build_absolute_uri(cover.image.url)
            return cover.image.url

        return None


class PropertyDetailSerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(
        many=True,
        read_only=True,
    )

    class Meta:
        model = Property

        fields = [
            "id",
            "owner",

            "property_type",
            "title",
            "description",

            "price",

            "district",
            "municipality",
            "ward",
            "address",

            "gender_preference",
            "available",

            # Amenities
            "wifi",
            "parking",
            "water_supply",
            "electricity",
            "security",
            "attached_bathroom",

            # Included in Rent
            "water_included",
            "electricity_included",
            "wifi_included",

            "created_at",
            "updated_at",

            "images",
        ]

        read_only_fields = [
            "id",
            "owner",
            "created_at",
            "updated_at",
        ]