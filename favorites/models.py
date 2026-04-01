from django.db import models
from django.conf import settings
# Create your models here.
class Favorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,#ユーザーモデルを参照するための外部キー。settings.AUTH_USER_MODELは、Djangoの設定で定義されたユーザーモデルを指す定数です。
        on_delete=models.CASCADE,
        related_name='favorite',
        verbose_name='会員'
    )
    shop = models.ForeignKey(
        'shops.Shop',#shopsアプリのShopモデルを参照するための外部キー。'shops.Shop'は、文字列で指定されたモデルの参照方法で、Djangoがこの文字列を解決して実際のモデルクラスを見つけます。
        on_delete=models.CASCADE,
        related_name='favorite',
        verbose_name='店舗'

    )
    created_at = models.DateTimeField(auto_now_add=True,)
    class Meta:
        verbose_name = 'お気に入り'
        verbose_name_plural = 'お気に入り一覧'
        ordering = ['-created_at']
        unique_together = ('user', 'shop')
    def __str__(self):
        return f'{self.user.name} -> {self.shop.name}'
    