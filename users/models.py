print("MODELS LOADED")
from django.db import models

class Profile(models.Model):
    username = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    interests = models.TextField()
    vibe = models.CharField(max_length=50)

    def __str__(self):
        return self.username