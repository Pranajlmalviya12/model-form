from django.db import models

# Create your models here.
class Employe(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    phone=models.CharField(max_length=10)
    Email=models.EmailField(unique=True)

    def __str__(self):
        return self.name