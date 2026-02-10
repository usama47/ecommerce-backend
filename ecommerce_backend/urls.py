from django.contrib import admin
from django.urls import include, path
from rest_framework import routers
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from products.views import ProductViewSet
from cart.views import CartViewSet
from orders.views import OrderViewSet
from coupons.views import CouponViewSet, CouponValidateAPIView
from accounts.views import RegisterAPIView, MeAPIView

router = routers.DefaultRouter()
router.register(r"products", ProductViewSet, basename="product")
router.register(r"cart", CartViewSet, basename="cart")
router.register(r"orders", OrderViewSet, basename="order")
router.register(r"coupons", CouponViewSet, basename="coupon")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("dashboard/", include("dashboard.urls", namespace="dashboard")),
    path("api/auth/register/", RegisterAPIView.as_view(), name="auth-register"),
    path("api/auth/token/", TokenObtainPairView.as_view(), name="token-obtain-pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("api/auth/me/", MeAPIView.as_view(), name="auth-me"),
    path("api/coupons/validate/", CouponValidateAPIView.as_view(), name="coupon-validate"),
    path("api/", include(router.urls)),
]

