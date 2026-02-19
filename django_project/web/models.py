from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    department = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    notify = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name
