from django.urls import path
from .views import eshop, add_to_cart, cart, checkout

urlpatterns = [
    path('', eshop, name='eshop'),
    path('add/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('cart/', cart, name='cart'),
    path('checkout/', checkout, name='checkout'),
]
