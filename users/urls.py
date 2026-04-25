from django.urls import path, include
from .views import RegisterView,LoginView,LogoutView,UserDetailView

urlpatterns = [
    
    path('register_view',RegisterView.as_view(),name="register"),
    path('login_view',LoginView.as_view(),name='login_view'),
    path('logout_view',LogoutView.as_view(),name="logout"),
    path('user_details',UserDetailView.as_view(),name="detail")
    
    
]
