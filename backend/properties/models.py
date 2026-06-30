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

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
    
    class Meta:
        verbose_name = "Property"
        verbose_name_plural = "Properties"