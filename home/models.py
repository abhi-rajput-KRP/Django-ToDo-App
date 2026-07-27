from django.db import models

# Create your models here.
class Tasks(models.Model):
    task = models.CharField(max_length=100)

class Goal(models.Model):
    goal = models.CharField()