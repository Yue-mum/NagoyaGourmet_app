from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views import View
from shops.models import Shop
from .models import Favorite

class FavoriteSwitchView(View):
    @method_decorator(login_required)
    def post(self, request, shop_pk):
        if not request.user.is_paid:
            return redirect('payments:plan')
        
        shop = get_object_or_404(Shop, pk=shop_pk, status=Shop.STATUS_ACTIVE)

        fav, created = Favorite.objects.get_or_create(user=request.user, shop=shop)
        if not created:
            fav.delete()
        return redirect('shops:detail', pk=shop_pk)
    
class FavoriteListView(View):
    @method_decorator(login_required)
    def get(self, request):
        favorites = Favorite.objects.filter(user=request.user).select_related('shop').order_by('-created_at')
        return render(request, 'favorites/list.html', {'favorites': favorites})
