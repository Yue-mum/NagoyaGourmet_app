from django.contrib import admin
from .models import CreditCard, Subscription, Payment
# Register your models here.
@admin.register(CreditCard)
class CreditCardAdmin(admin.ModelAdmin):
    list_display = ('user', 'brand', 'card_last4', 'exp_month', 'exp_year', 'created_at')
    search_fields = ('user__name', 'user__email')
    #Stripeの顧客IDやカード情報は管理画面で編集できないようにする。
    readonly_fields = ('stripe_customer_id', 'card_last4', 'brand', 'exp_month', 'exp_year')

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'status', 'start_date', 'end_date')
    list_filter = ('status',)
    search_fields = ('user__name', 'user__email')
    #StripeのサブスクIDは管理画面で編集できないようにする。
    readonly_fields = ('stripe_subscription_id',)
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'status', 'paid_at')
    list_filter = ('status',)
    search_fields = ('user__name', 'user__email')
    #Stripeの支払いIDは管理画面で編集できないようにする。
    readonly_fields = ('stripe_payment_id',)