from django.urls import path
from . import views

app_name = 'reservations'
#reservationsは予約だよ
urlpatterns = [
    path('shop/<int:shop_pk>/create/', views.ReservationCreateView.as_view(), name='reservation_create'),#予約作成URLパターン。ショップのURLパターンと重複しないように、shop/<int:shop_pk>/create/というパターンを使用。
    path('confirm/', views.ReservationConfirmView.as_view(), name='reservation_confirm'),#予約確認URLパターン。
    path('complete/<int:pk>/', views.ReservationCompleteView.as_view(), name='reservation_complete'),#予約完了URLパターン。
    path('', views.ReservationListView.as_view(), name='list'),#予約一覧URLパターン。
    path('history/', views.ReservationHistoryView.as_view(),  name='reservation_history'),#予約履歴URLパターン。
    path('<int:pk>/', views.ReservationDetailView.as_view(),   name='reservation_detail'),#予約詳細URLパターン。
]