from django.db import models

class Category(models.Model):
    name = models.CharField('カテゴリ名', max_length=50, unique=True)
    created_at = models.DateTimeField('作成日時', auto_now_add=True)
    updated_at =models.DateTimeField('更新日時', auto_now=True)

    class Meta:#Metaは、モデルの動作や設定を追加で指定するためのクラスです。
        verbose_name = 'カテゴリ'#verbose_nameは、モデルの単数形の名前を指定するための属性です。管理サイトなどでモデルを表示するときに使われます。
        verbose_name_plural = 'カテゴリ一覧'#モデルの複数形の名前をしてい。指定しない場合はvarbose_name+sで表示される
        ordering = ['name']#リストを昇順で並べる。あいうえお順
    def __str__(self):
        return self.name
    
AREA_CHOICCES = [
    ('nagoya_center', '名古屋市中心部'),
    ('chikusa',  '千種区'),
    ('higashi',  '東区'),
    ('kita',     '北区'),
    ('nishi',    '西区'),
    ('nakamura', '中村区'),
    ('naka',     '中区'),
    ('showa',    '昭和区'),
    ('mizuho',   '瑞穂区'),
    ('atsuta',   '熱田区'),
    ('nakagawa', '中川区'),
    ('minato',   '港区'),
    ('minami',   '南区'),
    ('moriyama', '守山区'),
    ('midori',   '緑区'),
    ('meito',    '名東区'),
    ('tempaku',  '天白区'),
]

BUDGET_CHOICES = [
    (1000,  '〜¥1,000'),
    (2000,  '〜¥2,000'),
    (3000,  '〜¥3,000'),
    (5000,  '〜¥5,000'),
    (10000, '〜¥10,000'),
]

# ショップモデルは、飲食店の情報を管理するためのモデルで、店舗名やエリア、予算、カテゴリなどのフィールドを定義しています。
class Shop(models.Model):
    STATUS_ACTIVE = 0
    STATUS_STOP = 1
    STATUS_CHOICES = [
        (STATUS_ACTIVE, '公開'),
        (STATUS_STOP, '非公開'),
    ]
    #カテゴリを１店舗につき一つのみ紐づけさせるために、ForeignKeyを使ってCategoryモデルとShopモデルを関連付ける。
    #ForeignKeyはほかのモデルと一対多の関係を作るフィールド。
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, verbose_name='カテゴリ',)
    name = models.CharField('店舗名', max_length=100)
    image = models.ImageField('店舗画像', upload_to='shops/', blank=True, null=True)
    address = models.CharField('住所', max_length=200)
    area = models.CharField('エリア', max_length=20, choices=AREA_CHOICCES, default='nagoya_center')
    phone = models.CharField('電話番号', max_length=20, blank=True, null=True)
    open_time = models.CharField('営業時間', max_length=100, blank=True)
    close_time = models.CharField('定休日', max_length=100, blank=True)
    budget = models.IntegerField('予算', choices=BUDGET_CHOICES, default=1000)
    description = models.TextField('店舗説明', blank=True)
    status = models.IntegerField('公開状態', choices=STATUS_CHOICES, default=STATUS_ACTIVE)
    created_at = models.DateTimeField('作成日時', auto_now_add=True)
    updated_at = models.DateTimeField('更新日時', auto_now=True)


    class Meta:
        verbose_name = '店舗'
        verbose_name_plural = '店舗一覧'
        ordering = ['-created_at']#新しい順に並べる

    def __str__(self):
        return self.name
    
    #集計用
    def avg_rating(self):
        from reviews.models import Review
        reviews = Review.objects.filter(shop=self)#特定の店舗に関連するレビューを取得
        if reviews.exists():
            avg = reviews.aggregate(models.Avg('rating'))['rating__avg']#レビューの平均評価を計算。式は、レビューのratingフィールドの平均値を計算して、rating__avgというキーで取得する。
            return round(avg, 1)#平均評価を小数点以下1桁に丸める。
        return None
    def review_count(self):
        from reviews.models import Review
        return Review.objects.filter(shop=self).count()#特定の店舗に関連するレビューの数をカウントして返す。