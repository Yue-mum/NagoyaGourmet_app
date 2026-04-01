"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from config import settings
from django.conf.urls.static import static
from django.views.generic.base import RedirectView
from shops.views import TopView

urlpatterns = [
    #path('', RedirectView.as_view(url='/admin/', permanent=False)),
    path('', TopView.as_view(), name='top'),
    path('favicon.ico', RedirectView.as_view(url=settings.STATIC_URL + 'img/favicon.svg', permanent=True)),
    path('admin/', admin.site.urls),
    #各アプリへのURL
    path('accounts/',  include('accounts.urls')),
    path('shops/', include('shops.urls')),
    path('reviews/', include('reviews.urls')),
    path('reservations/', include('reservations.urls')),
    path('favorites/', include('favorites.urls')),
    path('payments/', include('payments.urls')),
    path('mypage/', include('accounts.mypage_urls')),
    path('admin_panel/', include('admin_panel.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) #MEDIA_URLとMEDIA_ROOTを使用して、メディアファイルへのURLパターンを追加
