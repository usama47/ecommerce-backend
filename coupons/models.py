from django.db import models
from products.models import Product


class Coupon(models.Model):
    DISCOUNT_TYPES = [
        ('percentage', 'Percentage'),
        ('fixed', 'Fixed Amount'),
        ('free_shipping', 'Free Shipping'),
    ]

    code = models.CharField(max_length=50, unique=True)
    discount_type = models.CharField(max_length=20, choices=DISCOUNT_TYPES)
    discount_value = models.DecimalField(max_digits=10, decimal_places=2)
    
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    minimum_cart_value = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    usage_limit = models.IntegerField(null=True, blank=True)
    used_count = models.IntegerField(default=0)
    
    active = models.BooleanField(default=True)
    applicable_products = models.ManyToManyField(Product, blank=True)
    apply_to_all = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.code

    def is_valid(self, cart_total=0, cart_items=None):
        from django.utils import timezone
        
        if not self.active:
            return False, "Coupon is not active"
        
        now = timezone.now()
        if now < self.start_date or now > self.end_date:
            return False, "Coupon is expired or not yet valid"
        
        if cart_total < self.minimum_cart_value:
            return False, f"Minimum cart value of ${self.minimum_cart_value} required"
        
        if self.usage_limit and self.used_count >= self.usage_limit:
            return False, "Coupon usage limit reached"
        
        if not self.apply_to_all and cart_items:
            cart_product_ids = {item.product.id for item in cart_items}
            applicable_ids = {p.id for p in self.applicable_products.all()}
            if not cart_product_ids.intersection(applicable_ids):
                return False, "Coupon not applicable to cart items"
        
        return True, "Valid"
