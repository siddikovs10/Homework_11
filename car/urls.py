from django.urls import path
from .views import (
    all_brands_cars, car_detail, cars_by_brand,
    save_comment, save_car, delete_car,
    edit_car, delete_car_by_id, edit_car_by_id
)

urlpatterns = [
    path('', all_brands_cars, name='home'),
    path('car/add/', save_car, name="add_car"),
    path('car/delete/', delete_car, name="delete_car"),
    path('car/delete/<int:car_id>/', delete_car_by_id, name="delete_car_by_id"),
    path('car/edit/', edit_car, name="edit_car"),
    path('car/edit/<int:car_id>/', edit_car_by_id, name="edit_car_by_id"),
    path('car/<int:car_id>/', car_detail, name='car_detail'),
    path('brand/<int:brand_id>/', cars_by_brand, name='cars_by_brand'),
    path('comment/save/<int:car_id>/', save_comment, name="save_comment"),
]
