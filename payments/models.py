from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
# Create your models here.

#StripeのAPIを使用してクレジットカード情報を保存するためのモデル。
#参照するデータのみ保存する。カード番号や有効期限などの機密情報は保存しない。
class CreditCard(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='credit_card',
        verbose_name='会員',
    )
    #Stripeの顧客IDを保存する。
    stripe_customer_id = models.CharField('Stripe 顧客ID', max_length=100)
    #カードの下4桁を保存する。
    card_last4 = models.CharField('カード下4桁', max_length=4)
    brand = models.CharField('カードブランド', max_length=20)
    exp_month = models.IntegerField('有効期限（月）', validators=[MinValueValidator(2), MaxValueValidator(12)])
    exp_year = models.IntegerField('有効期限（年）', validators=[MinValueValidator(4), MaxValueValidator(4)])
    created_at = models.DateTimeField('作成日時', auto_now_add=True)
    updated_at = models.DateTimeField('更新日時', auto_now=True)

    class Meta:
        verbose_name = 'クレジットカード'
    def __str__(self):
        return f'{self.user.name} - {self.brand} ****{self.card_last4}'
    
#Subscriptionの有料会員契約を管理する
class Subscription(models.Model):
    STATUS_ACTIVE = 0
    STATUS_CANCELLED = 1
    STATUS_CHOICES = [
        (STATUS_ACTIVE, '有効'),
        (STATUS_CANCELLED ,'キャンセル')
    ]
    #解約時にこのIDでStripeのサブスクをキャンセルするために保存する。
    stripe_subscription_id = models.CharField(
        'Stripe サブスクID',
        max_length=100,
        blank=True,
    )
    #ForeignKeyを使って1人が複数の契約を持てるようにする
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='subscriptions',
        verbose_name='会員',
    )

    amount = models.IntegerField('月額', default=300)
    status = models.IntegerField('ステータス', choices=STATUS_CHOICES, default=STATUS_ACTIVE,)
    start_date = models.DateField('開始日', auto_now_add=True)
    #解約をしないまではnullのままにする。解約したら解約日を保存する。
    end_date = models.DateField('終了日', null=True, blank=True)
    created_at = models.DateTimeField('作成日時', auto_now_add=True)
    updated_at = models.DateTimeField('更新日時', auto_now=True)

    class Meta:
        verbose_name = 'サブスクリプション'
        verbose_name_plural = 'サブスクリプション一覧'
        ordering = ['-created_at']
    def __str__(self):
        return (
            f'{self.user.name} - '
            f'{self.get_status_display()} - '
            f'￥{self.amount}/月'
        )
    
#決済履歴を保存する。
class Payment(models.Model):
    STATUS_SUCCESS = 0
    STATUS_FAILED = 1
    STATUS_CHOICES = [
        (STATUS_SUCCESS, '成功'),
        (STATUS_FAILED, '失敗'),
    ]
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='payments',
        verbose_name='会員',
    )
    #subscription契約に紐づける
    subscription = models.ForeignKey(
        Subscription,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='payments',
        verbose_name='サブスクリプション',
    )
    amount = models.IntegerField('金額', default=300)
    status = models.IntegerField(
        '決済状態',
        choices=STATUS_CHOICES,
        default=STATUS_SUCCESS,
    )
    #Stripeの支払いIDで照合や返金のさいに使う
    stripe_payment_id = models.CharField(
        'Stripe 決済ID',
        max_length=100,
        blank=True,
    )
    paid_at = models.DateTimeField('支払日時', auto_now_add=True)
    created_at = models.DateTimeField('作成日時', auto_now_add=True)

    class Meta:
        verbose_name = '決済履歴'
        verbose_name_plural = '決済履歴一覧'
        ordering = ['-paid_at']
    def __str__(self):
        return ( 
            f'{self.user.name} - '
            f'￥{self.amount} - '
            f'{self.get_status_display()} - '
            f'{self.paid_at:%Y/%m%d}'

        )
