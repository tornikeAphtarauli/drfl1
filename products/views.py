from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from .models import Category, Products
from .serializers import CategoryDetailSerializer, ProductsSerializer, CategorySerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter,extend_schema_view
 
class Pagination(PageNumberPagination):
    page_size = 6
    page_size_query_param = 'page_size'
    max_page_size = 100

@extend_schema_view(
        retrieve = extend_schema(tags=['categories']),
        list = extend_schema(tags=['categories']))
class CategoryView(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializer
    products = ProductsSerializer(many = True, read_only=True)

    
        
    
    def get_serializer_class(self): # igivea rac serializer_class magram logicit da self.get_serializer igive rcheba moaqvs aqedan
        if self.action == 'retrieve':
            return CategoryDetailSerializer
        return CategorySerializer
    
    

    
    def category_filter(self,request,pk=None):
        
        queryset = Category.objects.filter(id=pk)
        serializer = self.get_serializer(queryset,many=True)
        return Response(serializer.data)

class ProductView(viewsets.ModelViewSet):
    
    queryset = Products.objects.all()
    serializer_class = ProductsSerializer
    permission_classes = [AllowAny]
    pagination_class = Pagination
    
    

    
    @extend_schema(parameters=[
        
        
        
        
        OpenApiParameter(name='vegeterian', type=bool),
        OpenApiParameter(name='nuts',type=bool),
        OpenApiParameter(name='spiciness',type=int),
        OpenApiParameter(name='categoryId',type=int),
        

        ])

    
    def Filter(self,request):
       
        vegeterian = request.query_params.get('vegeterian')
        #print(vegeterian,'-vegeterian')

        nuts = request.query_params.get('nuts')
        #print(nuts,'-nuts')

        spiciness = request.query_params.get('spiciness')
        #print(spiciness,'-spiciness')
        
        categoryId = request.query_params.get('categoryId')
        #print(categoryId,'-categoryId')


        queryset = self.get_queryset()
        #print(queryset,'-queryset')

        if vegeterian is not None:
            true_or_false = vegeterian.lower() == 'true'
            #print(true_or_false)
            queryset = queryset.filter(vegeterian=true_or_false)
            #print(queryset,'-veg-query')
            #print(123123123)
        if nuts is not None:
            true_or_false = nuts.lower() == 'true'
            queryset = queryset.filter(nuts=true_or_false)

        if spiciness is not None:
            spiciness = int(spiciness)
            #print((spiciness.is_integer()) ,'-spiciness')
            queryset = queryset.filter(spiciness=spiciness)
        if categoryId is not None:
            queryset = queryset.filter(category_id = categoryId)
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page,many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset,many=True)
        return Response(serializer.data)
        response_data = serializer.data
        #print(response_data,'------data')
        #ordered_response = {
            #'vegeterian':serializer.data.get('vegeterian'),
            #'nuts':serializer.data.get('nuts'),
            #'spiciness':serializer.data.get('spiciness'),
            #'categoryId':serializer.data.get('categoryId')
        #}
        