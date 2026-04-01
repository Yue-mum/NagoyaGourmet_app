from django.contrib import admin
from .models import Reservation
# Register your models here.
@admin.register(Reservation)
class ReserbationAdmin(admin.ModelAdmin):
    list_display = ('shop', 'user', 'reserved_at', 'customer_count', 'status')
    list_filter = ('status',)
    search_fields = ('shop__name', 'user__name')
    list_editable = ('status',)