from rest_framework import serializers
from .models import Coupon


class CouponSerializer(serializers.ModelSerializer):
    class Meta:
        model = Coupon
        fields = ['id', 'code', 'discount_type', 'discount_value', 'start_date', 'end_date',
                  'minimum_cart_value', 'usage_limit', 'used_count', 'active', 'apply_to_all']
        read_only_fields = ['id', 'used_count']


class CouponValidateSerializer(serializers.Serializer):
    code = serializers.CharField()
    cart_total = serializers.DecimalField(max_digits=10, decimal_places=2, required=False, default=0)
