

from django.urls import path, include
from .views import ProductView,CategoryView

urlpatterns = [
    
    path('product_view',ProductView.as_view({'get':'list'})),
    path('product_filter',ProductView.as_view({'get':'Filter'})),
    path('categories',CategoryView.as_view({'get':'list'})),
    path('category_list/<int:pk>',CategoryView.as_view({'get':'retrieve'}))
    
]

