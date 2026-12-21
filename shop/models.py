from django.db import models


class Product(models.Model):
    class Tier(models.TextChoices):
        LIGHT = "LIGHT", "Light"
        MEDIUM = "MEDIUM", "Medium"
        HEAVY = "HEAVY", "Heavy"
        ELITE = "ELITE", "Elite"

    name = models.CharField(max_length=120)
    tier = models.CharField(max_length=10, choices=Tier.choices, default=Tier.LIGHT)
    resistance = models.CharField(max_length=40, help_text='e.g. "15-35 LBS"')
    image_url = models.CharField(max_length=500, blank=True, help_text="Absolute URL or a static path such as images/ascent-light.png")
    price = models.DecimalField(max_digits=8, decimal_places=2)
    reviews_count = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name
