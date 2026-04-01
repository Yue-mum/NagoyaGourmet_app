"""
サンプルデータ投入スクリプト
実行方法: python manage.py shell < seed.py
"""
import os
import django

# Django の設定を読み込む
# manage.py shell から実行するときは不要だが
# 直接 python seed.py で実行する場合のために書いておく
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# モデルを import する
from accounts.models import User
from shops.models import Category, Shop
from admin_panel.models import ServiceSettings

print('=' * 40)
print('サンプルデータを投入します...')
print('=' * 40)


# ServiceSettings（サービス設定）
# get_or_create(pk=1) で「なければ作成、あればスキップ」
obj, created = ServiceSettings.objects.get_or_create(
    pk=1,
    defaults={
        'service_name':  '名古屋グルメ金鯱',
        'contact_email': 'info@kinkachi.example.com',
        'terms': (
            '名古屋グルメ金鯱 利用規約\n\n'
            '第1条（目的）\n'
            '本サービスは名古屋のB級グルメ情報の提供を目的とします。\n\n'
            '第2条（会員登録）\n'
            '会員登録は無料で行えます。\n'
            '登録にはメールアドレスの認証が必要です。\n\n'
            '第3条（有料会員）\n'
            '有料会員は月額300円でご利用いただけます。\n'
            '予約・レビュー投稿・お気に入り機能が利用可能になります。\n\n'
            '第4条（退会）\n'
            '退会はいつでも可能です。\n'
            '退会後はすべてのデータが削除されます。\n\n'
            '第5条（禁止事項）\n'
            '虚偽の情報の登録、他のユーザーへの迷惑行為を禁止します。'
        ),
    }
)
status = '作成しました' if created else 'すでに存在します（スキップ）'
print(f'  ✅ ServiceSettings: {status}')


# Category（カテゴリ）
category_names = [
    '味噌料理',
    '手羽先',
    'ひつまぶし',
    'モーニング',
    '台湾ラーメン',
    'スパゲッティ',
    '天むす',
    'きしめん',
]

categories = {}
for name in category_names:
    cat, created = Category.objects.get_or_create(name=name)
    categories[name] = cat

def get_category(name):
    category = categories.get(name)
    if category is None:
        category, _ = Category.objects.get_or_create(name=name)
        categories[name] = category
    return category

print(f'  ✅ Category: {len(categories)}件')


# Shop（店舗）
shops_data = [
    {
        'name':        '矢場とん 矢場町本店',
        'category':    get_category('味噌料理'),
        'address':     '名古屋市中区大須3-6-18',
        'area':        'naka',
        'phone':       '052-252-8810',
        'open_time':   '11:00〜21:00',
        'close_time':  '無休',
        'budget':      2000,
        'description': (
            '名古屋名物みそかつの老舗。'
            '揚げたてのとんかつに甘辛い八丁味噌ダレがかかった一品は、'
            '名古屋を訪れたら必ず食べたい定番グルメです。'
        ),
    },
    {
        'name':        '世界の山ちゃん 錦本店',
        'category':    get_category('手羽先'),
        'address':     '名古屋市中区錦3-20-21',
        'area':        'naka',
        'phone':       '052-962-3466',
        'open_time':   '17:00〜24:00',
        'close_time':  '月曜日',
        'budget':      3000,
        'description': (
            '秘伝のスパイスが効いた「幻の手羽先」が名物。'
            '甘辛くてビールとの相性抜群。'
            '名古屋飯の代名詞として全国に知られています。'
        ),
    },
    {
        'name':        'あつた蓬莱軒 本店',
        'category':    get_category('ひつまぶし'),
        'address':     '名古屋市熱田区神戸町503',
        'area':        'atsuta',
        'phone':       '052-671-8686',
        'open_time':   '11:30〜14:00 / 17:00〜21:00',
        'close_time':  '水曜・第2・4木曜',
        'budget':      5000,
        'description': (
            '創業明治6年。名古屋ひつまぶし発祥の老舗。'
            'うなぎをそのまま・薬味で・お茶漬けでと'
            '三度楽しむ伝統の食べ方が有名です。'
        ),
    },
    {
        'name':        'コメダ珈琲店 名古屋駅前店',
        'category':    get_category('モーニング'),
        'address':     '名古屋市中村区名駅4-7-1',
        'area':        'nakamura',
        'phone':       '052-551-1111',
        'open_time':   '7:00〜22:00',
        'close_time':  '無休',
        'budget':      1000,
        'description': (
            '名古屋発祥の喫茶チェーン。'
            'ドリンク代だけでトーストや卵が付く'
            'お得なモーニングサービスが人気です。'
        ),
    },
    {
        'name':        'スパゲッティハウス ヨコイ 住吉本店',
        'category':    get_category('スパゲッティ'),
        'address':     '名古屋市中区栄3-10-11 サントウビル2F',
        'area':        'naka',
        'phone':       '052-241-5571',
        'open_time':   '【火曜日】ランチのみ：11:00～15:00(L.O.14:30) /【水～土曜日】ランチ：11:00～15:00(L.O.14:30) / ディナー：17:00～21:00(L.O.20:30) / 【日曜日】ランチのみ：11:00～15:00(L.O.14:30)',
        'close_time':  '月曜日',
        'budget':      2000,
        'description': (
            '名古屋発祥のスパゲッティハウス。'
            '独自のソースとアルデンテの麺が特徴の一品。'
            '名古屋めしの代表格として人気があります。'
        ),
    },
    {
        'name':        '風来坊 栄店',
        'category':    get_category('手羽先'),
        'address':     '名古屋市中区栄4丁目5番8号 グルメビル「エアリ」1階',
        'area':        'naka',
        'phone':       '052-241-8016',
        'open_time':   '【月～木】17:00～23:00 （フードLO 22:30, ドリンクLO 22:45）/ 【金・土】17:00～24:00 （フード、ドリンクLO 23:30）',
        'close_time':  '日曜日',
        'budget':      3000,
        'description': (
            '名古屋名物の手羽先を提供する人気店。'
            '秘伝のタレとスパイシーな味付けが特徴で、'
            'ビールとの相性も抜群です。'
        ),
    },
    {
        'name':        '鯱もと 大須本店',
        'category':    get_category('天むす'),
        'address':     '名古屋市中区大須4-10-82',
        'area':        'naka',
        'phone':       '052-241-1330',
        'open_time':   '9:00〜18:00',
        'close_time':  '火曜日',
        'budget':      1000,
        'description': (
            '海老天入りのおむすび「天むす」の名店。'
            '大須観音の近くに店を構え、'
            '食べ歩きにもぴったりの名古屋名物です。'
        ),
    },
    {    web: gunicorn config.wsgi --log-file -
    release: python manage.py migrate
        'name':        '名古屋城 きしめん亭',
        'category':    get_category('きしめん'),
        'address':     '名古屋市中区本丸1-1（名古屋城内）',
        'area':        'naka',
        'phone':       '052-222-3223',
        'open_time':   '9:00〜16:30',
        'close_time':  '月曜日',
        'budget':      1000,
        'description': (
            '名古屋城内で食べる正統派きしめん。'
            '平打ち麺とかつおだしの風味豊かなスープが絶品。'
            '観光の合間にぜひ立ち寄りたい一杯です。'
        ),
    },
]

created_count = 0
for data in shops_data:
    # name が一致する店舗がなければ作成する
    shop, created = Shop.objects.get_or_create(
        name=data['name'],
        defaults=data,
    )
    if created:
        created_count += 1

print(f'  ✅ Shop: {created_count}件作成 / {len(shops_data)}件中')

# ④ User（管理者アカウント）
ADMIN_EMAIL    = 'admin@kinkachi.example.com'
ADMIN_PASSWORD = 'admin1234'

if not User.objects.filter(email=ADMIN_EMAIL).exists():
    User.objects.create_superuser(
        email    = ADMIN_EMAIL,
        password = ADMIN_PASSWORD,
        name     = '管理者',
    )
    print(f'  ✅ 管理者アカウント作成: {ADMIN_EMAIL} / {ADMIN_PASSWORD}')
else:
    print(f'  ✅ 管理者アカウント: すでに存在します（スキップ）')

# ⑤ User（有料会員テストアカウント）
PAID_EMAIL    = 'paid@example.com'
PAID_PASSWORD = 'test1234'

if not User.objects.filter(email=PAID_EMAIL).exists():
    u = User.objects.create_user(
        email    = PAID_EMAIL,
        password = PAID_PASSWORD,
        name     = 'テスト有料会員',
    )
    # メール認証済みにする
    u.is_email_verified = True
    # 有料会員に設定する
    u.member_type = User.MEMBER_TYPE_PAID
    u.save()
    print(f'  ✅ 有料会員アカウント作成: {PAID_EMAIL} / {PAID_PASSWORD}')
else:
    print(f'  ✅ 有料会員アカウント: すでに存在します（スキップ）')

# ⑥ User（無料会員テストアカウント）
FREE_EMAIL    = 'free@example.com'
FREE_PASSWORD = 'test1234'

if not User.objects.filter(email=FREE_EMAIL).exists():
    u = User.objects.create_user(
        email    = FREE_EMAIL,
        password = FREE_PASSWORD,
        name     = 'テスト無料会員',
    )
    u.is_email_verified = True
    u.save()
    print(f'  ✅ 無料会員アカウント作成: {FREE_EMAIL} / {FREE_PASSWORD}')
else:
    print(f'  ✅ 無料会員アカウント: すでに存在します（スキップ）')

# 完了メッセージ
print()
print('=' * 40)
print('✅ サンプルデータの投入が完了しました')
print('=' * 40)
print()
print('【ログイン情報】')
print(f'  管理者:   {ADMIN_EMAIL} / {ADMIN_PASSWORD}')
print(f'  有料会員: {PAID_EMAIL} / {PAID_PASSWORD}')
print(f'  無料会員: {FREE_EMAIL} / {FREE_PASSWORD}')
print()
print('【アクセス先】')
print('  サイト:     http://127.0.0.1:8000/')
print('  管理者画面: http://127.0.0.1:8000/admin_panel/')