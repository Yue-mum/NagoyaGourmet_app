from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('subscription-plan/', views.PlanView.as_view(), name='plan'),#サブスクプラン表示URLパターン。
    path('register/', views.CardRegisterView.as_view(), name='card_register'),#カード登録URLパターン。
    path('complete/', views.PaymentCompleteView.as_view(), name='complete'),#支払い完了URLパターン。
    path('card/', views.CardInfoView.as_view(), name='card_info'),#カード情報URLパターン。
    path('unsubscribe/', views.UnsubscribeView.as_view(), name='unsubscribe'),#解約URLパターン。
]
