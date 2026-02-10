from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Coupon
from .serializers import CouponSerializer, CouponValidateSerializer


class CouponViewSet(viewsets.ModelViewSet):
    queryset = Coupon.objects.filter(active=True)
    serializer_class = CouponSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'code'


class CouponValidateAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = CouponValidateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        code = serializer.validated_data['code'].upper()
        cart_total = float(serializer.validated_data.get('cart_total', 0))
        
        try:
            coupon = Coupon.objects.get(code=code, active=True)
        except Coupon.DoesNotExist:
            return Response(
                {'error': 'Invalid coupon code'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        is_valid, message = coupon.is_valid(cart_total=cart_total)
        
        if not is_valid:
            return Response(
                {'error': message},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Calculate discount
        discount = 0
        if coupon.discount_type == 'percentage':
            discount = cart_total * (float(coupon.discount_value) / 100)
        elif coupon.discount_type == 'fixed':
            discount = min(float(coupon.discount_value), cart_total)
        elif coupon.discount_type == 'free_shipping':
            discount = 0  # Handled separately in frontend
        
        return Response({
            'code': coupon.code,
            'discount_type': coupon.discount_type,
            'discount_value': float(coupon.discount_value),
            'discount_amount': float(discount),
            'message': 'Coupon is valid',
        }, status=status.HTTP_200_OK)
