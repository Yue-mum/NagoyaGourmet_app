from django import forms
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views import View
from shops.models import Shop
from .models import Review


# レビュー投稿フォーム
class ReviewForm(forms.ModelForm):

    class Meta:
        model  = Review
        fields = ['rating', 'comment']
        widgets = {
            # RadioSelect = ラジオボタンで評価を選ぶ
            'rating':  forms.RadioSelect(),
            'comment': forms.Textarea(attrs={'rows': 5}),
        }
        labels = {
            'rating':  '評価',
            'comment': 'コメント',
        }

# レビュー投稿ビュー
class ReviewCreateView(View):

    @method_decorator(login_required)
    def get(self, request, shop_pk):
        shop = get_object_or_404(Shop, pk=shop_pk, status=Shop.STATUS_ACTIVE)

        # ① 有料会員でない場合は有料プラン案内へ
        if not request.user.is_paid:
            return redirect('payments:plan')

        # ② すでにこの店舗にレビューを投稿済みの場合は詳細ページへ
        # exists() = レコードが1件でも存在するか True/False で返す
        already_reviewed = Review.objects.filter(
            user=request.user,
            shop=shop,
        ).exists()

        if already_reviewed:
            return redirect('shops:detail', pk=shop_pk)

        form = ReviewForm()
        return render(
            request,
            'reviews/review_create.html',
            {'shop': shop, 'form': form},
        )

    @method_decorator(login_required)
    def post(self, request, shop_pk):
        shop = get_object_or_404(Shop, pk=shop_pk, status=Shop.STATUS_ACTIVE)

        # POST でも同じくチェックする
        # GET と POST の間に状態が変わる可能性があるため
        if not request.user.is_paid:
            return redirect('payments:plan')

        form = ReviewForm(request.POST)

        if form.is_valid():
            # commit=False でまだ DB に保存しない
            review = form.save(commit=False)
            # user と shop は URL・セッションから取得するのでフォームには含めない
            review.user = request.user
            review.shop = shop
            review.save()

            return redirect('shops:detail', pk=shop_pk)

        return render(
            request,
            'reviews/review_create.html',
            {'shop': shop, 'form': form},
        )