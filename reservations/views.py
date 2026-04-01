from datetime import datetime
from django import forms
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.utils import timezone
from django.views import View
from shops.models import Shop
from .models import Reservation


# ReservationForm（予約フォーム）
class ReservationForm(forms.ModelForm):

    reserved_at = forms.DateTimeField(
        label='来店日時',
        # type="datetime-local" は HTML5 の日時入力ウィジェット
        # 例: 2025-06-15T19:00 のような形式で送られてくる
        widget=forms.DateTimeInput(
            attrs={'type': 'datetime-local'},
        ),
        input_formats=['%Y-%m-%dT%H:%M'],
    )

    class Meta:
        model  = Reservation
        fields = ['reserved_at', 'customer_count', 'request']
        labels = {
            'customer_count': '人数',
            'request': 'ご要望・備考',
        }
        widgets = {
            'request': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_reserved_at(self):
        """
        clean_<フィールド名>() = 特定フィールドのバリデーション
        ここでは「過去の日時を指定していないか」をチェックする
        """
        dt = self.cleaned_data['reserved_at']
        if dt < timezone.now():
            raise forms.ValidationError('過去の日時は指定できません')
        return dt


# ReservationCreateView（予約フォーム入力）
class ReservationCreateView(View):

    @method_decorator(login_required)
    def get(self, request, shop_pk):
        shop = get_object_or_404(Shop, pk=shop_pk, status=Shop.STATUS_ACTIVE)

        if not request.user.is_paid:
            return redirect('payments:plan')

        form = ReservationForm()
        return render(
            request,
            'reservations/create.html',
            {'shop': shop, 'form': form},
        )

    @method_decorator(login_required)
    def post(self, request, shop_pk):
        shop = get_object_or_404(Shop, pk=shop_pk, status=Shop.STATUS_ACTIVE)

        if not request.user.is_paid:
            return redirect('payments:plan')

        form = ReservationForm(request.POST)

        if form.is_valid():
            # DB にはまだ保存せず、セッションに一時保存する
            # → 確認ページで「戻って修正」ができるようにするため
            # isoformat() = datetime を文字列に変換（セッションに保存できる形式に）
            request.session['reservation_data'] = {
                'shop_pk':      shop_pk,
                'reserved_at':  form.cleaned_data['reserved_at'].isoformat(),
                'customer_count': form.cleaned_data['customer_count'],
                'request': form.cleaned_data['request'],
            }
            return redirect('reservations:confirm')

        return render(
            request,
            'reservations/create.html',
            {'shop': shop, 'form': form},
        )


# ReservationConfirmView（予約確認）
class ReservationConfirmView(View):

    @method_decorator(login_required)
    def get(self, request):
        # セッションにデータがなければ一覧へ戻す
        data = request.session.get('reservation_data')
        if not data:
            return redirect('shops:list')

        shop = get_object_or_404(Shop, pk=data['shop_pk'])
        return render(
            request,
            'reservations/confirm.html',
            {'shop': shop, 'data': data},
        )

    @method_decorator(login_required)
    def post(self, request):
        data = request.session.get('reservation_data')
        if not data:
            return redirect('shops:list')

        shop = get_object_or_404(Shop, pk=data['shop_pk'])

        # セッションのデータを使って DB に保存する
        # fromisoformat() = isoformat() で変換した文字列を datetime に戻す
        reservation = Reservation.objects.create(
            user         = request.user,
            shop         = shop,
            reserved_at  = datetime.fromisoformat(data['reserved_at']),
            customer_count = data['customer_count'],
            request = data['request'],
        )

        # 保存したらセッションのデータを削除する
        del request.session['reservation_data']

        return redirect('reservations:complete', pk=reservation.pk)


# ReservationCompleteView（予約完了）
class ReservationCompleteView(View):

    @method_decorator(login_required)
    def get(self, request, pk):
        # 自分の予約だけ表示する（他人の予約 ID を直打ちさせない）
        reservation = get_object_or_404(
            Reservation,
            pk=pk,
            user=request.user,
        )
        return render(
            request,
            'reservations/complete.html',
            {'reservation': reservation},
        )

# ReservationListView（予約一覧 ＝ 今後の予約）
class ReservationListView(View):

    @method_decorator(login_required)
    def get(self, request):
        # 予約中（STATUS_ACTIVE）のもの だけ表示
        reservations = Reservation.objects.filter(
            user   = request.user,
            status = Reservation.STATUS_ACTIVE,
        ).select_related('shop').order_by('reserved_at')

        return render(
            request,
            'reservations/list.html',
            {'reservations': reservations},
        )

# ReservationHistoryView（予約履歴 ＝ キャンセル・来店済みの予約）
class ReservationHistoryView(View):

    @method_decorator(login_required)
    def get(self, request):
        # キャンセル・来店済みのものを表示
        reservations = Reservation.objects.filter(
            user=request.user,
        ).exclude(
            status=Reservation.STATUS_ACTIVE,
        ).select_related('shop').order_by('-reserved_at')

        return render(
            request,
            'reservations/history.html',
            {'reservations': reservations},
        )

# ReservationDetailView（予約詳細）
class ReservationDetailView(View):

    @method_decorator(login_required)
    def get(self, request, pk):
        reservation = get_object_or_404(
            Reservation,
            pk=pk,
            user=request.user,
        )
        return render(
            request,
            'reservations/detail.html',
            {'reservation': reservation},
        )

# ReservationCancelView（予約キャンセル）
class ReservationCancelView(View):

    @method_decorator(login_required)
    def post(self, request, pk):
        # 自分の「予約中」の予約だけキャンセルできる
        reservation = get_object_or_404(
            Reservation,
            pk=pk,
            user   = request.user,
            status = Reservation.STATUS_ACTIVE,
        )
        reservation.status = Reservation.STATUS_CANCELLED
        reservation.save()

        return redirect('reservations:list')