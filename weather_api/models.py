from django.db import models


# Create your models here.

class CityWeather(models.Model):
    city = models.CharField(max_length=100,unique=True)
    temperature = models.FloatField()
    description = models.CharField(max_length=200)
    icon = models.CharField(max_length=10)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.city} - {self.temperature}°C"
