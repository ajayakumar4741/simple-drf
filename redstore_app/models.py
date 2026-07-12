from django.db import models

# Create your models here.

class Dress_tbl(models.Model):
    dress_name = models.CharField(max_length=25)
    brand_name = models.CharField(max_length=25)
    price = models.PositiveIntegerField()
    desc = models.TextField()