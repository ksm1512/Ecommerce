from django.db import models

class logintable(models.Model):
    email=models.EmailField()
    password=models.EmailField(max_length=50)
