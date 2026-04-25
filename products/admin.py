from django.contrib import admin
from .models import Products,Category
# Register your models here.

admin.site.register(Products)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id",'name')

