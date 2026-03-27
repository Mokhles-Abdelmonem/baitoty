from django.db import models

class Category(models.Model):
    name = models.CharField(max_length = 100, verbose_name="اسم القسم")

    def __str__(self):
        return self.name
    

class Accessories(models.Model):

  Category = models.ForeignKey(Category , on_delete=models.CASCADE , verbose_name="اسم القسم")
  name = models.CharField(max_length=100 , verbose_name= ' اسم المنتج')
  price = models.DecimalField(max_digits=10, decimal_places=2 ,  verbose_name= 'السعر')
  description = models.TextField()

#   image = models.ImageField(upload_to='img.png/', null=True, blank=True, verbose_name= "صور المنتج")


  def __str__(self):
     return self.name











# Create your models here.
