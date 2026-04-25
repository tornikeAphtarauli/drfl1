
from django.urls import path, include
from .views import BasketView,BasketPutView,BasketPostView,BasketDeleteView

urlpatterns = [
    
    path('basket_list/',BasketView.as_view({'get':'list'})),
    path('basket_put/',BasketPutView.as_view({'put':'update'})),
    path('basket_post/',BasketPostView.as_view({'post':'create'})),
    path('basket_delete/<int:pk>',BasketDeleteView.as_view({'delete':'destroy'}))
    
]

