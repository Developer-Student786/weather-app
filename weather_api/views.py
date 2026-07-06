from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import CityWeather
from .serializers import CityWeatherSerializer
from .services import fetch_weather


# Create your views here.
CITIES = [
   # 🔥 INDIA'S TOP 10 HOTTEST (May 2026 data)
    'Etawah', 'Abohar', 'Sambalpur', 'Raurkela', 'Ganganagar',
    'Mathura', 'Jaisalmer', 'Bharatpur', 'Bilaspur', 'Sirsa',
    
    # 🌍 GLOBAL CITIES
    'Abu Dhabi', 'Agra', 'Ahmedabad', 'Amritsar', 'Amsterdam',
    'Athens', 'Auckland', 'Baghdad', 'Bangkok', 'Beijing',
    'Belgrade', 'Berlin', 'Bhopal', 'Bogotá', 'Boston',
    'Brisbane', 'Bucharest', 'Budapest', 'Buenos Aires', 'Cairo',
    'Cape Town', 'Chennai', 'Chicago', 'Copenhagen', 'Delhi',
    'Denver', 'Dhaka', 'Dubai', 'Dublin', 'Edinburgh',
    'Frankfurt', 'Guangzhou', 'Hanoi', 'Ho Chi Minh City', 'Hong Kong',
    'Houston', 'Hyderabad', 'Istanbul', 'Jakarta', 'Johannesburg',
    'Kolkata', 'Kuala Lumpur', 'Kuwait City', 'Lagos', 'Lahore',
    'Las Vegas', 'Lisbon', 'London', 'Los Angeles', 'Madrid',
    'Manila', 'Melbourne', 'Mexico City', 'Miami', 'Montreal',
    'Moscow', 'Mumbai', 'Nairobi', 'New York City', 'Osaka',
    'Paris', 'Perth', 'Phoenix', 'Pune', 'Reykjavik',
    'Rio de Janeiro', 'Riyadh', 'Rome', 'San Francisco', 'Santiago',
    'São Paulo', 'Seattle', 'Seoul', 'Shanghai', 'Singapore',
    'Stockholm', 'Surat', 'Sydney', 'Taipei', 'Tokyo',
    'Toronto', 'Vancouver', 'Vienna', 'Warsaw', 'Zurich'
]
def weather_home(request):
   city = request.GET.get('city') or request.GET.get('city_dropdown','Delhi')
   weather_data = None
   error = None
   
   data = fetch_weather(city)

   if data:
      city_weather, created = CityWeather.objects.update_or_create(
         city = city,
         defaults={
            'temperature': data['temperature'],
            'description': data['description'],
            'icon': data['icon']
         }
      )
      weather_data = {
         'city': city_weather.city,
         'temperature':city_weather.temperature,
         'description':city_weather.description,
         'last_updated': city_weather.last_updated,
      }
   else:
      error = f"City '{city}' not found or API error."
   try:
      city_weather = CityWeather.objects.get(city=city)
      weather_data = {
         'city': city_weather.city,
         'temperature':city_weather.temperature,
         'description':city_weather.description, 
         'last_updated': city_weather.last_updated
      }
   except CityWeather.DoesNotExist:
      data = fetch_weather(city)
      if data:
         city_weather =CityWeather.objects.create(**data)
         weather_data = {
               'city': city_weather.city,
               'temperature': city_weather.temperature,
               'description': city_weather.description,
               'last_updated': city_weather.last_updated
         }
      else:
         error = f"City '{city}' not found."
   context = {
      'weather': weather_data,
      'error' : error,
      'cities': CITIES,
      'selected_city':city,
      
   }
   return render(request,'weather/weather.html',context)


@api_view(['GET'])

def get_weather(request):
  city = request.query_params.get('city','Delhi')

  try:
     city_weather =CityWeather.objects.get(city=city)
     serializer = CityWeatherSerializer(city_weather)
     return Response({'source':'database', 'data':serializer.data})
  except CityWeather.DoesNotExist:
     data = fetch_weather(city)
     if data:
        city_weather = CityWeather.objects.create(**data)
        serializer = CityWeatherSerializer(city_weather)
        return Response({'source': 'api', 'data':serializer.data})
     return Response({'error': 'City not found'}, status=404)
