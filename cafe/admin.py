from django.contrib import admin
from .models import FoodItem


@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):

    list_display = ('id', 'item_name', 'price', 'food_type')

    list_filter = ('food_type',)

    search_fields = ('item_name',)