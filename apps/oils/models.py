from django.db import models

 

class Brand(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Oil(models.Model):
    name = models.CharField(max_length=100)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    price = models.FloatField()
    image = models.ImageField(upload_to='oils/', null=True, blank=True)

    def __str__(self):
        return self.name