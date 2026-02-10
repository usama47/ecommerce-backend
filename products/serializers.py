from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'stock', 'active', 'created_at', 'image_url', 'category']
        read_only_fields = ['id', 'created_at']
