from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import datetime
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
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()
        category = request.POST.get('category', '').strip()
        price = request.POST.get('price') or 0
        stock_raw = request.POST.get('stock') or 0
        image_url = request.POST.get('image_url', '').strip()
        active = bool(request.POST.get('active'))

        if not name:
            messages.error(request, 'Product name is required.')
            return render(request, 'dashboard/products/form.html', {'product': None})

        try:
            stock = int(stock_raw)
        except (TypeError, ValueError):
            stock = 0

        product = Product(
            name=name,
            description=description,
            category=category,
            price=price,
            stock=stock,
            image_url=image_url or None,
            active=active,
        )
        product.save()
        messages.success(request, 'Product created.')
        return redirect('dashboard:product-list')

    return render(request, 'dashboard/products/form.html', {'product': None})


@login_required
def product_edit(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.name = request.POST.get('name', '').strip()
        product.description = request.POST.get('description', '').strip()
        product.category = request.POST.get('category', '').strip()
        product.price = request.POST.get('price') or 0

        stock_raw = request.POST.get('stock') or 0
        try:
            product.stock = int(stock_raw)
        except (TypeError, ValueError):
            product.stock = 0

        image_url = request.POST.get('image_url', '').strip()
        product.image_url = image_url or None
        product.active = bool(request.POST.get('active'))

        if not product.name:
            messages.error(request, 'Product name is required.')
            return render(request, 'dashboard/products/form.html', {'product': product})

        product.save()
        messages.success(request, 'Product updated.')
        return redirect('dashboard:product-list')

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
    products = Product.objects.all()

    if request.method == 'POST':
        code = request.POST.get('code', '').strip()
        discount_type = request.POST.get('discount_type')
        discount_value = request.POST.get('discount_value') or 0
        start_date_str = request.POST.get('start_date')
        end_date_str = request.POST.get('end_date')
        minimum_cart_value = request.POST.get('minimum_cart_value') or 0
        usage_limit_raw = request.POST.get('usage_limit') or None
        active = bool(request.POST.get('active'))
        apply_to_all = bool(request.POST.get('apply_to_all'))

        if not code:
            messages.error(request, 'Coupon code is required.')
            return render(
                request,
                'dashboard/coupons/form.html',
                {'coupon': None, 'products': products},
            )

        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%dT%H:%M')
            end_date = datetime.strptime(end_date_str, '%Y-%m-%dT%H:%M')
        except (TypeError, ValueError):
            messages.error(request, 'Please provide valid start and end date/times.')
            return render(
                request,
                'dashboard/coupons/form.html',
                {'coupon': None, 'products': products},
            )

        usage_limit = usage_limit_raw or None

        coupon = Coupon(
            code=code,
            discount_type=discount_type,
            discount_value=discount_value,
            start_date=start_date,
            end_date=end_date,
            minimum_cart_value=minimum_cart_value,
            usage_limit=usage_limit,
            active=active,
            apply_to_all=apply_to_all,
        )
        coupon.save()

        if not apply_to_all:
            product_ids = request.POST.getlist('applicable_products')
            if product_ids:
                coupon.applicable_products.set(
                    Product.objects.filter(pk__in=product_ids)
                )

        messages.success(request, 'Coupon created.')
        return redirect('dashboard:coupon-list')

    return render(request, 'dashboard/coupons/form.html', {'coupon': None, 'products': products})


@login_required
def coupon_edit(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard:login')
    coupon = get_object_or_404(Coupon, pk=pk)
    products = Product.objects.all()

    if request.method == 'POST':
        coupon.code = request.POST.get('code', '').strip()
        coupon.discount_type = request.POST.get('discount_type')
        coupon.discount_value = request.POST.get('discount_value') or 0

        start_date_str = request.POST.get('start_date')
        end_date_str = request.POST.get('end_date')

        coupon.minimum_cart_value = request.POST.get('minimum_cart_value') or 0
        usage_limit_raw = request.POST.get('usage_limit') or None
        coupon.active = bool(request.POST.get('active'))
        coupon.apply_to_all = bool(request.POST.get('apply_to_all'))

        if not coupon.code:
            messages.error(request, 'Coupon code is required.')
            return render(
                request,
                'dashboard/coupons/form.html',
                {'coupon': coupon, 'products': products},
            )

        try:
            coupon.start_date = datetime.strptime(start_date_str, '%Y-%m-%dT%H:%M')
            coupon.end_date = datetime.strptime(end_date_str, '%Y-%m-%dT%H:%M')
        except (TypeError, ValueError):
            messages.error(request, 'Please provide valid start and end date/times.')
            return render(
                request,
                'dashboard/coupons/form.html',
                {'coupon': coupon, 'products': products},
            )

        coupon.usage_limit = usage_limit_raw or None
        coupon.save()

        coupon.applicable_products.clear()
        if not coupon.apply_to_all:
            product_ids = request.POST.getlist('applicable_products')
            if product_ids:
                coupon.applicable_products.set(
                    Product.objects.filter(pk__in=product_ids)
                )

        messages.success(request, 'Coupon updated.')
        return redirect('dashboard:coupon-list')

    return render(request, 'dashboard/coupons/form.html', {'coupon': coupon, 'products': products})
