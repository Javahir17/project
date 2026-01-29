from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.db import models


# Create your models here.
class Best(models.Model):
    image = models.ImageField()
    title = models.CharField(max_length=50)

    review = models.IntegerField(validators=[MinValueValidator(1),
                                             MaxValueValidator(5)], default=1)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    text = models.TextField(null=True, blank=True)




    def __str__(self):
        return self.title



class Category(models.Model):
    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title

class Product(models.Model):
    image = models.ImageField()
    title = models.CharField(max_length=50)
    category = models.ForeignKey(to="Category",
                                 on_delete=models.CASCADE)
    review = models.IntegerField(validators=[MinValueValidator(1),
                                             MaxValueValidator(5)], default=1)
    price = models.DecimalField(max_digits=9, decimal_places=2)


    def __str__(self):
        return self.title

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name