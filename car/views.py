from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpRequest
from .models import Brand, Car, Comment
from .forms import CommentForm, CarsForm, CarsFormEdit

def all_brands_cars(request):
    brands = Brand.objects.all()
    cars = Car.objects.all()
    return render(request, 'car/all_brands_cars.html', {'brands': brands, 'cars': cars})

def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    comments = Comment.objects.filter(cars=car)
    return render(request, 'car/car_detail.html', {'car': car, "form": CommentForm(), 'comments': comments})

def cars_by_brand(request, brand_id):
    brand = get_object_or_404(Brand, id=brand_id)
    cars = Car.objects.filter(brand=brand)
    return render(request, 'car/cars_by_brand.html', {'brand': brand, 'cars': cars})

def save_comment(request: HttpRequest, car_id: int):
    if request.method == "POST":
        form = CommentForm(data=request.POST)
        if form.is_valid():
            Comment.objects.create(
                text=form.cleaned_data["text"],
                cars_id=car_id,
                user=request.user
            )
    return redirect("car_detail", car_id=car_id)

def save_car(request: HttpRequest):
    if not request.user.is_staff:
        return redirect("home")
    if request.method == "POST":
        form = CarsForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = CarsForm()
    return render(request, "car/add-cars.html", {"form": form})

def delete_car(request: HttpRequest):
    if not request.user.is_staff:
        return redirect("home")
    cars = Car.objects.all()
    return render(request, "car/delete-cars.html", {"cars": cars})

def delete_car_by_id(request: HttpRequest, car_id: int):
    if not request.user.is_staff:
        return redirect("home")
    car = get_object_or_404(Car, id=car_id)
    if request.method == "POST":
        car.delete()
        return redirect("home")
    return render(request, "car/delete_car_by_id.html", {"car": car})

def edit_car(request: HttpRequest):
    if not request.user.is_staff:
        return redirect("home")
    cars = Car.objects.all()
    return render(request, "car/edit-cars.html", {"cars": cars})

def edit_car_by_id(request: HttpRequest, car_id: int):
    if not request.user.is_staff:
        return redirect("home")
    car = get_object_or_404(Car, id=car_id)
    if request.method == "POST":
        car.save()
        return redirect("home")
    return render(request, "car/edit_car_by_id.html", {"car": car, "form": CarsFormEdit})