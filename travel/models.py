from django.db import models

# Create your models here.
from django.contrib.auth.models import User

class Itinerary(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    destination = models.CharField(max_length=100)
    duration = models.IntegerField()
    preferences = models.CharField(max_length=200)
    budget = models.CharField(max_length=50, default='')
    generated_plan = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.destination