from django.db import models
from accounts.models import User


class Property(models.Model):

    class PropertyType(models.TextChoices):
        ROOM = "ROOM", "Room"
        HOSTEL = "HOSTEL", "Hostel"

    class GenderPreference(models.TextChoices):
        MALE = "MALE", "Male"
        FEMALE = "FEMALE", "Female"
        ANYONE = "ANYONE", "Anyone"

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="properties",
    )

    property_type = models.CharField(
        max_length=10,
        choices=PropertyType.choices,
    )

    title = models.CharField(max_length=255)

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    district = models.CharField(max_length=100)

    municipality = models.CharField(max_length=100)

    ward = models.PositiveIntegerField()

    address = models.CharField(max_length=255)

    gender_preference = models.CharField(
        max_length=10,
        choices=GenderPreference.choices,
        default=GenderPreference.ANYONE,
    )

    available = models.BooleanField(default=True)
    
    # Amenities
    wifi = models.BooleanField(default=False)

    parking = models.BooleanField(default=False)

    water_supply = models.BooleanField(default=True)

    electricity = models.BooleanField(default=True)

    security = models.BooleanField(default=False)

    attached_bathroom = models.BooleanField(default=False)


# Included in Rent
    water_included = models.BooleanField(default=False)

    electricity_included = models.BooleanField(default=False)

    wifi_included = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
    
class Meta:
        verbose_name = "Property"
        verbose_name_plural = "Properties"
        
class PropertyImage(models.Model):
    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.ImageField(
        upload_to="properties/"
    )

    is_cover = models.BooleanField(default=False)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.property.title} Image"