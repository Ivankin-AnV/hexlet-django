# hexlet_django_blog/urls.py
from django.contrib import admin
from django.urls import path
from hexlet_django_blog import views  # импортируем наши view

urlpatterns = [
    path("", views.index, name="index"),  # главная страница
    path("about/", views.about, name="about"),  # страница "О нас"
    path("admin/", admin.site.urls),  # админка
]