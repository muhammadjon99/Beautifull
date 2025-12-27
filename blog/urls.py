from django.urls import path
from .views import *


urlpatterns = [
    path('', index, name="index"),
    path('about/', about, name="about"),
    path('contact/', contact, name="contact"),
    path('client/', client, name="client"),
    path('products/', products, name="products"),
    path('mahsulot/<slug:slug>',mahsulot_detail,name="detail"),
    path('create/', MahsulotCreate.as_view(), name="create"),
    path('update/<int:id>', MahsulotUpdate.as_view(), name="update"),
    path('delete/<int:id>', MahsulotDelete.as_view(), name="delete"),
]

