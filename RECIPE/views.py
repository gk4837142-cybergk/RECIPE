from django.shortcuts import render
from urllib3 import request

from RECIPE.recipe.views import RECIPES

def home(request):
    return render(request, "RECIPE/home.html")

def recipe_list(request):
    return render(request, "RECIPE/recipe_list.html")

    return render(request, "recipe/list.html", {"recipes": RECIPES})
