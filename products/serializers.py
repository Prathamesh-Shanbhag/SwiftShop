from rest_framework import serializers
from .models import Product, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description']  # which fields to include in JSON

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)  # pull name from related Category
    in_stock = serializers.BooleanField(read_only=True)  # expose our @property

    class Meta:
        model = Product
        fields = ['id', 'category', 'category_name', 'name', 'slug',
                  'description', 'price', 'stock', 'available', 'in_stock', 'created_at']