from django.db import models
from django.conf import settings
# Create your models here.
class Reservation(models.Model):
    STATUS_ACTIVE = 0
    STATUS_CANCELLED = 1
    STATUS_VISITED = 2
    STATUS_CHOICES = [
        (STATUS_ACTIVE, '予約中'),
        (STATUS_CANCELLED, 'キャンセル'),
        (STATUS_VISITED, '来店済み'),
    ]
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reservations',
        verbose_name='会員',
    )
    shop = models.ForeignKey(
        'shops.Shop',
        on_delete=models.CASCADE,
        related_name='reservations',
        verbose_name='店舗',
    )
    reserved_at = models.DateTimeField(verbose_name='予約日時')
    customer_count = models.PositiveIntegerField(verbose_name='人数', default=1)#0以上にしたいからPositiveintegerField
    request = models.TextField('要望', blank=True)
    status = models.IntegerField(
        'ステータス',
        choices=STATUS_CHOICES,
        default=STATUS_ACTIVE,
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='作成日時')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新日時')
    class Meta:
        verbose_name = '予約'
        verbose_name_plural = '予約一覧'
        ordering = ['-reserved_at']
    def __str__(self):
        return (f'{self.shop.name} / 'f'{self.user.name} / 'f'{self.reserved_at:%Y-%m-%d %H %M}')