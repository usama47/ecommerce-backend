from decimal import Decimal

from django.db import transaction
from django.db.models import F
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from products.models import Product
from accounts.models import User
from coupons.models import Coupon

from .models import Order, OrderItem
from .serializers import OrderSerializer


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        # In a real app you would likely restrict this to authenticated users.
        user = self.request.user
        if user and user.is_authenticated:
            return Order.objects.filter(user=user)
        return Order.objects.none()

    @action(detail=False, methods=["post"], url_path="create-from-cart")
    def create_from_cart(self, request):
        """
        Create an order from cart data sent by the frontend.

        Expected payload:
        {
            "items": [
                {"product_id": 1, "quantity": 2},
                ...
            ],
            "shipping": 5.0,
            "discount": 0.0,
            "coupon_code": "SAVE10",
            "guest_name": "John Doe",
            "guest_email": "john@example.com"
        }
        """

        items_data = request.data.get("items") or []
        if not items_data:
            return Response(
                {"error": "No items provided"}, status=status.HTTP_400_BAD_REQUEST
            )

        shipping = Decimal(str(request.data.get("shipping", 0) or 0))
        discount = Decimal(str(request.data.get("discount", 0) or 0))
        coupon_code = request.data.get("coupon_code") or None
        guest_name = request.data.get("guest_name") or None
        guest_email = request.data.get("guest_email") or None

        product_id_to_qty: dict[int, int] = {}
        for item in items_data:
            try:
                pid = int(item.get("product_id"))
                qty = int(item.get("quantity", 1))
            except (TypeError, ValueError):
                return Response(
                    {"error": "Invalid product_id or quantity"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            if qty <= 0:
                return Response(
                    {"error": "Quantity must be greater than zero"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            product_id_to_qty[pid] = product_id_to_qty.get(pid, 0) + qty

        with transaction.atomic():
            products = (
                Product.objects.select_for_update()
                .filter(id__in=product_id_to_qty.keys())
            )

            if products.count() != len(product_id_to_qty):
                return Response(
                    {"error": "One or more products not found"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Validate stock and calculate subtotal
            subtotal = Decimal("0")
            for product in products:
                qty = product_id_to_qty[product.id]
                if product.stock < qty:
                    return Response(
                        {
                            "error": f"Insufficient stock for '{product.name}'. "
                            f"Available: {product.stock}, requested: {qty}"
                        },
                        status=status.HTTP_400_BAD_REQUEST,
                    )
                subtotal += product.price * qty

            total = subtotal + shipping - discount

            user = request.user if request.user.is_authenticated else None

            # For guest checkouts, make sure we also persist a user record when we
            # have an email, so all customers exist in the users table.
            if user is None and guest_email:
                # Try to link to an existing account by email first.
                user = User.objects.filter(email=guest_email).first()

                if user is None:
                    # Derive first and last name from guest_name if available.
                    first_name = ""
                    last_name = ""
                    if guest_name:
                        parts = guest_name.strip().split(" ", 1)
                        first_name = parts[0]
                        if len(parts) > 1:
                            last_name = parts[1]

                    # Generate a unique username based on the email local part.
                    base_username = (
                        guest_email.split("@")[0].replace("+", ".") or "guest"
                    )
                    username = base_username
                    suffix = 1
                    while User.objects.filter(username=username).exists():
                        username = f"{base_username}{suffix}"
                        suffix += 1

                    user = User(
                        username=username,
                        email=guest_email,
                        first_name=first_name,
                        last_name=last_name,
                        is_guest=True,
                    )
                    # Guest accounts shouldn't be able to log in until they set a password.
                    user.set_unusable_password()
                    user.save()

            order = Order.objects.create(
                user=user,
                guest_name=guest_name,
                guest_email=guest_email,
                subtotal=subtotal,
                shipping=shipping,
                discount=discount,
                total=total,
                coupon_code=coupon_code,
            )

            # Create order items and decrement product stock
            for product in products:
                qty = product_id_to_qty[product.id]
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=qty,
                    price_at_purchase=product.price,
                )
                Product.objects.filter(pk=product.pk).update(
                    stock=product.stock - qty
                )

            # If a valid coupon code was used, increment its usage count.
            if coupon_code:
                Coupon.objects.filter(code=coupon_code).update(
                    used_count=F("used_count") + 1
                )

        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
