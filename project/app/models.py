from django.db import models

# Create your models here.
class Student(models.Model):
    Name = models.CharField(max_length=50)
    Email = models.EmailField()
    Contect = models.IntegerField()
    Image = models.ImageField(upload_to='images/')
    Resume = models.FileField(upload_to='document/')