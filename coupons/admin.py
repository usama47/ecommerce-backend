from django.contrib import admin
from .models import Coupon


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ['code', 'discount_type', 'discount_value', 'active', 'used_count', 'usage_limit', 'created_at']
    list_filter = ['active', 'discount_type', 'created_at']
    filter_horizontal = ['applicable_products']
