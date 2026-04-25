from rest_framework import serializers
from .models import Category,Products


class ProductsSerializer(serializers.ModelSerializer):
    CategoryId = serializers.ReadOnlyField(source='category.id')
    price = serializers.DecimalField(max_digits=5,decimal_places=2,normalize_output=True)
    class Meta:
        model = Products
        fields = ['id','name','price','nuts','image','vegeterian','spiciness','CategoryId']

class CategoryDetailSerializer(serializers.ModelSerializer):
    products = ProductsSerializer(many=True,read_only=True)
    class Meta:
        model = Category
        fields = ['id','name','products']
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','name']
