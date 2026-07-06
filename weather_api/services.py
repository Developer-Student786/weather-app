import requests
from django.conf import settings

def fetch_weather(city):
  url =f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={settings.WEATHER_API_KEY}&units=metric"
  try:
      response = requests.get(url)
      response.raise_for_status()
      data = response.json()
      return {
         'city': data['name'],
         'temperature': data['main']['temp'],
         'description':data['weather'][0]['description'],
         'icon': data['weather'][0]['icon']
      }
  except:
     return None