from django.urls import path
from .views import (
    HomeView, 
    ProductDetailView, 
    CheckoutView, 
    ContactView, 
    SuccessView, 
    get_wallet_number
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('product/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('checkout/<int:product_id>/', CheckoutView.as_view(), name='checkout'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('success/', SuccessView.as_view(), name='success'),
    path('contact/success/', SuccessView.as_view(), name='contact_success'),
    path('get-wallet-number/<int:wallet_id>/', get_wallet_number, name='get_wallet_number'),
]