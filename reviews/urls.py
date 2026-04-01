from django.urls import path
from .views import ReviewCreateView

app_name ='reviews'

urlpatterns = [
    #shopのurls.pyのショップ詳細URLパターンと重複しないように、レビュー作成URLパターンを追加
    path('shop/<int:shop_pk>/create/', ReviewCreateView.as_view(), name='review_create'),#レビュー作成URLパターン。

]