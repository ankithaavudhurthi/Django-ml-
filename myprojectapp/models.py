from django.db import models

# Create your models here.
#table is created in models.py
# creating tables
#now take permission from admin.py

class UserDetails(models.Model):
    username=models.CharField(max_length=50)
    email=models.EmailField()
    password=models.CharField(max_length=40)
    dob=models.DateField()