
from django.db import models

class FoodItem(models.Model):
    FOOD_TYPE = [
        ('Veg', 'Veg'),
        ('Non-Veg', 'Non-Veg'),
    ]

    item_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    food_type = models.CharField(max_length=10, choices=FOOD_TYPE)
    description = models.TextField()

    def __str__(self):
        return self.item_name
