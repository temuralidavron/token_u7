from django.db import models

# Create your models here.

class Category(models.Model):
    title = models.CharField(max_length=100)

class MenuItem(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE,blank=True,null=True)
    title = models.CharField(max_length=100)
    ingredients = models.TextField()
    description = models.TextField()
    price = models.DecimalField(decimal_places=5, max_digits=10)

    def __str__(self):
        return self.title

    # def save(self, *args, **kwargs):




