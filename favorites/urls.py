from django.urls import path 
from .views import FavoriteSwitchView, FavoriteListView

app_name = 'favorites'

urlpatterns = [
    path('', FavoriteListView.as_view(), name='list'),#お気に入り一覧URLパターン。
    path('switch/<int:shop_pk>/', FavoriteSwitchView.as_view(), name='switch'),#お気に入りトグルURLパターン。ショップのURLパターンと重複しないように、toggle/<int:shop_pk>/というパターンを使用。
    
]