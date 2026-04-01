from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.db.models import Q, Avg
from .models import Shop, Category, AREA_CHOICCES, BUDGET_CHOICES
from reviews.models import Review
from favorites.models import Favorite

class TopView(View):
    def get(self, request):
        return render(request, 'shops/top.html')
    
class ShopListView(View):
    def get(self, request):
        q = request.GET.get('q', '')
        category_id = request.GET.get('category', '')
        area = request.GET.get('area', '')
        budget = request.GET.get('budget', '')
        sort = request.GET.get('sort', '')
        #公開店舗のみ取得
        shops = Shop.objects.filter(status=Shop.STATUS_ACTIVE)

        if q:
            shops = shops.filter(name__icontains=q)
        if category_id:
            shops = shops.filter(category_id=category_id)
        if area:
            shops = shops.filter(area=area)
        if budget:
            shops = shops.filter(budget__lte=int(budget))
        
        valid_sorts = ['-created_at', 'created_at', '-avg_rating', 'budget', '-budget']
        if sort not in valid_sorts:
            sort = '-created_at'
        if sort == '-avg_rating':
            shops = shops.annotate(
                avg=Avg('reviews__rating')
            ).order_by('-avg')
        else:
            shops = shops.order_by(sort)

        categories = Category.objects.all()

        context = {
            'shops': shops,
            'categories': categories,
            'area_choices': AREA_CHOICCES,
            'budget_choices': BUDGET_CHOICES,
            'q': q,
            'selected_category': category_id,
            'selected_area': area,
            'selected_budget': budget,
            'selected_sort': sort,
        }
        return render(request, 'shops/shop_list.html', context)
    
class ShopDetailView(View):
    def get(self, request, pk):
        #公開店舗のみ取得
        shop = get_object_or_404(Shop, pk=pk, status=Shop.STATUS_ACTIVE)
        reviews = Review.objects.filter(shop=shop).select_related('user').order_by('-created_at')
        is_favorite = False
        if request.user.is_authenticated:
            is_favorited=Favorite.objects.filter(user=request.user, shop=shop,).exists()
        context = {
            'shop': shop,
            'reviews': reviews,
            'is_favorite': is_favorited,
        }
        return render(request, 'shops/shop_detail.html', context)