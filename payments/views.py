import stripe
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views import View
from django.conf import settings
from django.contrib import messages
from .models import CreditCard, Subscription, Payment

# Stripe の API キーをセットする
# これ以降の stripe.XXX.create() などはすべてこのキーで認証される
stripe.api_key = settings.STRIPE_SECRET_KEY

# PlanView（有料プラン案内ページ）
class PlanView(View):

    def get(self, request):
        # 未ログインでもアクセスできる（ログイン不要の案内ページ）
        return render(request, 'payments/plan.html')


# CardRegisterView（クレジットカード登録・有料会員登録）
class CardRegisterView(View):

    @method_decorator(login_required)
    def get(self, request):
        # すでに有料会員の場合はマイページへ
        if request.user.is_paid:
            return redirect('mypage:top')

        return render(request, 'payments/card_register.html', {
            # 公開キーはテンプレートで Stripe.js の初期化に使う
            'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
        })

    @method_decorator(login_required)
    def post(self, request):
        # Stripe.js がカード情報をトークンに変換して送ってくる
        # request.POST には stripeToken（トークン文字列）だけが入っている
        token = request.POST.get('stripeToken')
        user  = request.user

        try:
            # ① Stripe 上に Customer（顧客）を作成する
            # source=token でカードを登録する
            customer = stripe.Customer.create(
                email  = user.email,
                source = token,
            )

            # ② Stripe 上に Subscription（定期課金）を作成する
            # items に price_id を指定することで毎月 ¥300 が課金される
            subscription = stripe.Subscription.create(
                customer = customer.id,
                items    = [{'price': settings.STRIPE_PRICE_ID}],
            )

            # ③ カード情報（表示用）を取得する
            # customer.sources.data[0] で最初に登録したカード情報を取得
            card_info = customer.sources.data[0]

            # ④ 自分の DB に customer_id と表示用情報を保存する
            # update_or_create = あれば更新、なければ作成
            CreditCard.objects.update_or_create(
                user     = user,
                defaults = {
                    'stripe_customer_id': customer.id,
                    'card_last4':  card_info.last4,
                    'brand':       card_info.brand,
                    'exp_month':   str(card_info.exp_month),
                    'exp_year':    str(card_info.exp_year),
                }
            )

            # ⑤ Subscription レコードを DB に保存
            sub = Subscription.objects.create(
                user                   = user,
                stripe_subscription_id = subscription.id,
                amount                 = settings.SUBSCRIPTION_AMOUNT,
            )

            # ⑥ Payment レコードを DB に保存（最初の決済履歴）
            Payment.objects.create(
                user         = user,
                subscription = sub,
                amount       = settings.SUBSCRIPTION_AMOUNT,
            )

            # ⑦ ユーザーを有料会員に昇格させる
            user.member_type = user.MEMBER_TYPE_PAID
            user.save()

            return redirect('payments:complete')

        except stripe.error.CardError as e:
            # カードエラー（残高不足・有効期限切れなど）
            messages.error(request, f'カードエラー: {e.user_message}')
            return render(request, 'payments/card_register.html', {
                'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
            })

        except stripe.error.StripeError as e:
            # その他の Stripe エラー
            messages.error(request, 'エラーが発生しました。しばらくしてから再試行してください。')
            return render(request, 'payments/card_register.html', {
                'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
            })


# PaymentCompleteView（有料会員登録完了）
class PaymentCompleteView(View):

    @method_decorator(login_required)
    def get(self, request):
        return render(request, 'payments/complete.html')

# CardInfoView（カード情報確認）
class CardInfoView(View):

    @method_decorator(login_required)
    def get(self, request):
        # getattr で credit_card がなければ None を返す
        card = getattr(request.user, 'credit_card', None)
        return render(request, 'payments/card_info.html', {'card': card})

# UnsubscribeView（有料会員解約）
class UnsubscribeView(View):

    @method_decorator(login_required)
    def post(self, request):
        import datetime
        user = request.user

        try:
            # 有効なサブスクリプションを取得
            sub = Subscription.objects.filter(
                user   = user,
                status = Subscription.STATUS_ACTIVE,
            ).latest('created_at')

            # Stripe 側のサブスクリプションを停止する
            if sub.stripe_subscription_id:
                stripe.Subscription.delete(sub.stripe_subscription_id)

            # DB のサブスクリプションを解約済みにする
            sub.status   = Subscription.STATUS_CANCELLED
            sub.end_date = datetime.date.today()
            sub.save()

        except Subscription.DoesNotExist:
            pass

        # ユーザーを無料会員に戻す
        user.member_type = user.MEMBER_TYPE_FREE
        user.save()

        messages.success(request, '有料会員を解約しました。')
        return redirect('mypage:top')