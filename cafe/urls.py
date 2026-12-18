from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()

router.register('items', views.FoodItemViewSet)

urlpatterns = [

    path('', views.item_list, name='item_list'),

    path('add/', views.add_item, name='add_item'),

    path('edit/<int:id>/', views.edit_item, name='edit_item'),

    path('delete/<int:id>/', views.delete_item, name='delete_item'),

    path('api/', include(router.urls)),

]