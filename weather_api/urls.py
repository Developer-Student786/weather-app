from django.urls import path
from .views import get_weather, weather_home


urlpatterns = [
  path('',weather_home, name= 'weather_home'),
  path('api/weather/', get_weather, name = 'get_weather'),
]