from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Recipe Home")

def detail(request, recipe_id):
    return HttpResponse(f"Recipe ID: {recipe_id}")
from django.shortcuts import render

# Static data (no database)
RECIPES = [
    {"id": 1, "name": "Spaghetti Bolognese", "details": "Classic Italian pasta with meat sauce."},
    {"id": 2, "name": "Chicken Curry", "details": "Spicy and flavorful Indian-style curry."},
    {"id": 3, "name": "Vegetable Stir Fry", "details": "Quick and healthy mixed veggie stir fry."},
]

def home(request):
    return render(request, "recipe/home.html")


def recipe_list(request):
    return render(request, "recipe/list.html", {"recipes": RECIPES})

def recipe_detail(request, recipe_id):
    recipe = next((r for r in RECIPES if r["id"] == recipe_id), None)
    return render(request, "recipe/list.html", {"recipe": RECIPES})
