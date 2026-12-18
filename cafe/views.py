from django.shortcuts import render, redirect, get_object_or_404
from .models import FoodItem
from .serializers import FoodItemSerializer

from rest_framework import viewsets
from rest_framework.permissions import AllowAny


# API ViewSet
class FoodItemViewSet(viewsets.ModelViewSet):
    queryset = FoodItem.objects.all()
    serializer_class = FoodItemSerializer
    permission_classes = [AllowAny]


# Display all items
def item_list(request):
    items = FoodItem.objects.all()
    return render(request, 'cafe/item_list.html', {'items': items})


# Add item
def add_item(request):

    if request.method == 'POST':

        item_name = request.POST.get('item_name')
        price = request.POST.get('price')
        food_type = request.POST.get('food_type')
        description = request.POST.get('description')

        FoodItem.objects.create(
            item_name=item_name,
            price=price,
            food_type=food_type,
            description=description
        )

        return redirect('item_list')

    return render(request, 'cafe/item_form.html')


# Edit item
def edit_item(request, id):

    item = get_object_or_404(FoodItem, id=id)

    if request.method == 'POST':

        item.item_name = request.POST.get('item_name')
        item.price = request.POST.get('price')
        item.food_type = request.POST.get('food_type')
        item.description = request.POST.get('description')

        item.save()

        return redirect('item_list')

    return render(request, 'cafe/item_form.html', {'item': item})


# Delete item
def delete_item(request, id):

    item = get_object_or_404(FoodItem, id=id)

    if request.method == 'POST':
        item.delete()
        return redirect('item_list')

    return render(request, 'cafe/item_confirm_delete.html', {'item': item})