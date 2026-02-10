from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_home, name='home'),
    path('login/', views.dashboard_login, name='login'),
    path('products/', views.product_list, name='product-list'),
    path('products/add/', views.product_add, name='product-add'),
    path('products/<int:pk>/edit/', views.product_edit, name='product-edit'),
    path('products/<int:pk>/delete/', views.product_delete, name='product-delete'),
    path('orders/', views.order_list, name='order-list'),
    path('orders/<int:pk>/', views.order_detail, name='order-detail'),
    path('orders/<int:pk>/update-status/', views.order_update_status, name='order-update-status'),
    path('coupons/', views.coupon_list, name='coupon-list'),
    path('coupons/add/', views.coupon_add, name='coupon-add'),
    path('coupons/<int:pk>/edit/', views.coupon_edit, name='coupon-edit'),
]
