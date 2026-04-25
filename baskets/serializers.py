from rest_framework import serializers
from products.serializers import ProductsSerializer
from products.models import Products
from .models import Basket
from drf_spectacular.utils import extend_schema_serializer

@extend_schema_serializer(exclude_fields=['products'])
class BasketSerializer(serializers.ModelSerializer):
    
        products = ProductsSerializer(read_only=True)
        print(products)
        ProductsId = serializers.IntegerField(read_only=True)
        
        class Meta:
            model = Basket
            fields = ['quantity','price','ProductsId','products']
            read_only_fields = ["products"]
        #def to_representation(self, instance):
        #    response = super().to_representation(instance)
        #    print(response,'-response')
        #    response.pop("ProductsId",None)
        #    print(response,'-responseee')
        #    return response
        
       
class BasketPutSerializer(serializers.ModelSerializer):
    products = ProductsSerializer(read_only=True)
    ProductsId = serializers.PrimaryKeyRelatedField(queryset=Products.objects.all())
    
    class Meta:
        model = Basket
        fields = ['quantity','price','ProductsId','products']
        read_only_fields = ['ProductsId']
    

class BasketPostSerializer(serializers.ModelSerializer):
    products = ProductsSerializer(read_only=True)
    ProductsId = serializers.IntegerField(write_only=True,required=False)
    price = serializers.DecimalField(max_digits=5,decimal_places=2,normalize_output=True)
    class Meta:
        model = Basket
        fields = ['quantity','price','ProductsId','products']
        #read_only_fields = ['ProductsId']
    #def create(self,validated_data):
    #     product_id = validated_data.pop("ProductsId")
#
    #     basket = Basket.objects.create(**validated_data)
#
    #     basket.products.add(product_id)
    #     return basket
class BasketDeleteSerializer(serializers.ModelSerializer):
    class Meta:
         model = Basket