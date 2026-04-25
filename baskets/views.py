from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from products.models import Products
from .models import Basket
from .serializers import BasketSerializer,BasketPutSerializer,BasketPostSerializer,BasketDeleteSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter,extend_schema_view

class BasketView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Basket.objects.all()
    serializer_class = BasketSerializer
    
class BasketPutView(viewsets.ModelViewSet):
    queryset = Basket.objects.all()
    productss = Products.objects.all()
    serializer_class=BasketPutSerializer
    
    def get_object(self):
        url_id = self.request.data.get('ProductsId')
        print(url_id,'-url_id')
        queryset = self.get_queryset().filter(products=url_id)
        
        
        print(url_id,'-url_id')

        #queryset = object.filter(price =1)
        print(queryset,'-queryset')
        object = queryset.first()
        #object = get_object_or_404(queryset,price=1)
        print(object)
        return object

    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        print(instance,'-instance')
        quantity = request.data.get('quantity')
        price = request.data.get('price')
       # print(price,quantity)

        #print(instance.quantity,instance.price)
        instance.quantity = quantity
        instance.price = price
       # print(instance.quantity,instance.price)
        instance.save()

        return super().update(request, *args, **kwargs)



        #return new_instance



        ####################
class BasketPostView(viewsets.ModelViewSet):

    queryset = Products.objects.all()
    serializer_class = BasketPostSerializer
    permission_classes = [IsAuthenticated]
        
    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        quantity = data.get("quantity")
        
        product_id_is = data.pop('ProductsId')
        queryset = self.get_queryset().get(id=product_id_is)
        print(queryset,'-queryyyyyyyyyyset')
        

       
        # print(data,product_id_is,'-data')
        serializer = self.get_serializer(data=data)
        
        # print(serializer,'-serializer')

        serializer.is_valid(raise_exception=True)    

        price = serializer.validated_data.get("price")
        print(type(price),'-TYPEOOOOOOOOOOOOOFOFOFO')
        #product_id = serializer.validated_data.pop('ProductsId')  
        
        serializer.validated_data['products_id'] = product_id_is

        basket_product, created = Basket.objects.get_or_create(
            products = queryset,
            
            
            
            defaults={ "quantity" : quantity,"price":price}
        )
        print(type(basket_product.price),'-typeOFFFFFFFFF')

        if not created:
            basket_product.quantity += quantity
            basket_product.price +=price
            basket_product.save()
           
        
        


        # new_obj =serializer.save()
      
        serializer_2 = self.get_serializer(basket_product)
        response_data = serializer_2.data
        
        
  ##########
        

        ########
        
        ordered_response ={
            "quantity": response_data.get("quantity"),
            "price": response_data.get("price"),
            "ProductsId": product_id_is,
            "products": response_data.get("products")

        }
        
        
        return Response(ordered_response)
    ######


class BasketDeleteView(viewsets.ModelViewSet):
    queryset = Basket.objects.all()
    serializer_class = BasketDeleteSerializer
    
    def get_object(self):
        url_id = self.kwargs.get('pk')
        queryset = self.get_queryset().filter(products=url_id)
        
        
        print(url_id)

        #queryset = object.filter(price =1)
        print(queryset)
        object = queryset.first()
        #object = get_object_or_404(queryset,price=1)
        print(object)
        return object

    def destroy(self, request, *args, **kwargs):
        #queryset = self.filter_queryset(self.get_queryset())
        object = self.get_object()
        
        #url_id = self.kwargs.get('pk')

        #object = get_object_or_404(queryset,id=url_id)
        object.delete()
        #print(url_id)
        print(object)
        #print(queryset)
        return Response(status=204)
        


        
        #instance = self.get_object()
        #print(instance)