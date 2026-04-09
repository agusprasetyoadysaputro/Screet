from unicodedata import name
from django.urls import path
from . import views
from django.http import HttpResponse


urlpatterns = [
    path('', views.index, name='index'),
    path('home', views.home, name='home'),
    path('kontak', views.kontak, name='kontak'),
    path('awal', views.awal, name='awal'),
]