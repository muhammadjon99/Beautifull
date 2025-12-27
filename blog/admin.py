from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Asosiy)
class AsosiyAdmin(admin.ModelAdmin):
    list_display = ('text', 'title',)
    search_fields = ('title',)
    list_filter = ('title',)


@admin.register(Haqida)
class HaqidaAdmin(admin.ModelAdmin):
    list_display = ('bio',)
    search_fields = ('bio',)
    list_filter = ('bio',)


@admin.register(Fikrlar)
class FikrlarAdmin(admin.ModelAdmin):
    list_display = ('name', 'comment')
    list_filter = ('name',)
    search_fields = ('name',)


@admin.register(Mahsulot)
class MahsulotAdmin(admin.ModelAdmin):
    list_display = ('name', 'review', 'price')
    search_fields = ('name',)
    list_filter = ('name',)
    prepopulated_fields = {'slug': ('name','price')}