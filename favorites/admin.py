from django.contrib import admin
from .models import Favorite
# Register your models here.
@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'shop', 'created_at')
    search_fields = ('user__name', 'shop__name')
    #user__nameは、Favoriteモデルのuserフィールドが参照するUserモデルのnameフィールドを検索対象に含めること