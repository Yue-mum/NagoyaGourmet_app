from django.contrib import admin
from .models import Category, Shop

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
@admin.register(Shop)
class ShopAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'area', 'budget', 'status', 'created_at')
    list_filter = ('category', 'area', 'budget', 'status')
    search_fields = ('name', 'address')
    list_editable = ('status',)