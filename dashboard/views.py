from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from products.models import Product
from orders.models import Order
from coupons.models import Coupon


def dashboard_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and user.is_staff:
            login(request, user)
            return redirect('dashboard:home')
        messages.error(request, 'Invalid credentials or not an admin user')
    return render(request, 'dashboard/login.html')


@login_required
def dashboard_home(request):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    
    stats = {
        'total_products': Product.objects.count(),
        'active_products': Product.objects.filter(active=True).count(),
        'total_orders': Order.objects.count(),
        'pending_orders': Order.objects.filter(status='pending').count(),
    }
    return render(request, 'dashboard/home.html', {'stats': stats})


@login_required
def product_list(request):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    products = Product.objects.all()
    return render(request, 'dashboard/products/list.html', {'products': products})


@login_required
def product_add(request):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    # Simplified - implement form handling
    return render(request, 'dashboard/products/form.html', {'product': None})


@login_required
def product_edit(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'dashboard/products/form.html', {'product': product})


@login_required
def product_delete(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted')
        return redirect('dashboard:product-list')
    return render(request, 'dashboard/products/delete.html', {'product': product})


@login_required
def order_list(request):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    orders = Order.objects.all()
    return render(request, 'dashboard/orders/list.html', {'orders': orders})


@login_required
def order_detail(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    order = get_object_or_404(Order, pk=pk)
    return render(request, 'dashboard/orders/detail.html', {'order': order})


@login_required
def order_update_status(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in ['pending', 'shipped', 'cancelled']:
            order.status = new_status
            order.save()
            messages.success(request, 'Order status updated')
    return redirect('dashboard:order-detail', pk=pk)


@login_required
def coupon_list(request):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    coupons = Coupon.objects.all()
    return render(request, 'dashboard/coupons/list.html', {'coupons': coupons})


@login_required
def coupon_add(request):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    return render(request, 'dashboard/coupons/form.html', {'coupon': None})


@login_required
def coupon_edit(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    coupon = get_object_or_404(Coupon, pk=pk)
    return render(request, 'dashboard/coupons/form.html', {'coupon': coupon})
