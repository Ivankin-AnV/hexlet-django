# hexlet_django_blog/views.py
from django.shortcuts import render

def index(request):
    """Обработчик главной страницы"""
    return render(
        request,
        "index.html",
        context={
            "who": "World",
        },
    )

def about(request):
    """Обработчик страницы 'О нас'"""
    return render(request, "about.html")