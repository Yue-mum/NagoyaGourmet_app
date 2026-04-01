from django.db import models
from django.conf import settings
# Create your models here.
class Review(models.Model):
    RATING_CHOICES = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5'),
    ]
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='投稿者',

    )
    shop = models.ForeignKey(
        'shops.Shop',
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='店舗',
    )
    rating = models.IntegerField('評価', choices=RATING_CHOICES)
    comment = models.TextField('コメント')
    created_at = models.DateTimeField('作成日時', auto_now_add=True)
    updated_at = models.DateTimeField('更新日時', auto_now=True)

    class Meta:
        verbose_name = 'レビュー'
        verbose_name_plural = 'レビュー一覧'
        ordering = ['-created_at']
        unique_together = ('user', 'shop')#同じユーザーが同じ店舗に複数のレビューを投稿できないようにするための制約。unique_togetherは、指定したフィールドの組み合わせがデータベース内で一意であることを保証するためのオプションです。ここでは、userとshopの組み合わせが一意であることを意味します。つまり、同じユーザーが同じ店舗に対して複数のレビューを投稿することはできません。

    def __str__(self):
        return f'{self.shop.name} - {self.user.name} ({self.rating}★)'
