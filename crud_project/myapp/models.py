from django.db import models

# Create your models here.
class User(models.Model):
    studentname = models.CharField(max_length=70)
    studentemail = models.EmailField(max_length=100)
    studentpassword = models.CharField(max_length=100)