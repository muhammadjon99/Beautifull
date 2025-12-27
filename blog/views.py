from django.http import HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy

from .models import *
from django.views.generic import CreateView, UpdateView, DeleteView
# Create your views here.

def index(request):
    maxsulot = Mahsulot.objects.all()
    asosiy = Asosiy.objects.all()
    haqida = Haqida.objects.all()[0]
    fikrlar = Fikrlar.objects.all()
    malumot = {
        'maxsulot': maxsulot,
        'asosiy': asosiy,
        'haqida': haqida,
        'fikrlar': fikrlar,
    }
    return render(request, 'sahifalar/index.html', context=malumot)

def about(request):
    return render(request, 'sahifalar/about.html')

def contact(request):
    return render(request, 'sahifalar/contact.html')

def client(request):
    return render(request, 'sahifalar/client.html')

def products(request):
    return render(request, 'sahifalar/products.html')



def mahsulot_detail(request,slug):
    mahsulot = Mahsulot.objects.get(slug = slug)
    context = {'product':mahsulot}
    return render(request, 'detail/mahsulot_detail.html', context)


class MahsulotCreate(CreateView):
    model = Mahsulot
    template_name = 'sahifalar/create.html'
    fields = '__all__'
    success_url = reverse_lazy('index')

class MahsulotDelete(DeleteView):
    model = Mahsulot
    template_name = 'sahifalar/product_confirm_delete.html'
    fields = '__all__'
    success_url = reverse_lazy('index')

class MahsulotUpdate(UpdateView):
    model = Mahsulot
    template_name = 'sahifalar/update.html'
    success_url = reverse_lazy('index')










