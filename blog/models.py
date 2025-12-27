from django.db import models
from django.db.models import CharField, TextField, ImageField
from django.forms import EmailField
from django.urls import reverse


# Create your models here.
class Asosiy(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()
    img = models.ImageField(upload_to='asosiy/')
    def __str__(self):
        return self.title


class Mahsulot(models.Model):
    name = models.CharField(max_length=50)
    review = models.TextField()
    img = models.ImageField(upload_to='mahsulot/')
    price = models.DecimalField(max_digits=10,decimal_places=2)
    slug = models.SlugField()

    def get_absolute_url(self):
        return reverse('detail', args=[self.slug])

    def __str__(self):
        return self.name


class Haqida(models.Model):
    bio = models.TextField()
    img = models.ImageField(upload_to='haqida/')
    def __str__(self):
        return self.bio



class Fikrlar(models.Model):
    name = CharField(max_length=100)
    comment = TextField()
    img = models.ImageField(upload_to='komment/')
    def __str__(self):
        return self.name

class Contact(models.Model):
    name = CharField(max_length=100)
    email = EmailField()
    message = models.TextField()
    phone = CharField(max_length=20)
    def __str__(self):
        return self.name


