from django.urls import path, re_path
from .views import *

urlpatterns = [
    path('home.html', travel_list, name='travel_list'),
    path('<int:pk>.html', travel_detail, name='travel_detail'),
]
