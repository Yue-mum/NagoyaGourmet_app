from django.urls import path
from . import views

app_name = 'shops'

urlpatterns = [
    path('', views.ShopListView.as_view(), name='list'),#ショップ一覧URLパターン。
    path('top/', views.TopView.as_view(), name='top'),#ショップトップURLパターン。
    path('<int:pk>/', views.ShopDetailView.as_view(), name='detail'),#ショップ詳細URLパターン。
]