from django.shortcuts import render
from .models import Product, Cart, CartItem
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

def eshop(request):
	products = Product.objects.filter(is_active=True)
	return render(request, "shop/eshop.html", {"products": products})

@login_required
def add_to_cart(request, product_id):
	product = Product.objects.get(id=product_id)
	cart, _ = Cart.objects.get_or_create(user=request.user)
	item, created = CartItem.objects.get_or_create(cart=cart, product=product)
	if not created:
		item.quantity += 1
		item.save()
	return redirect('cart')

@login_required
def cart(request):
	cart, _ = Cart.objects.get_or_create(user=request.user)
	items = cart.items.select_related('product')
	return render(request, "shop/cart.html", {"cart": cart, "items": items})

@login_required
def checkout(request):
	cart, _ = Cart.objects.get_or_create(user=request.user)
	items = cart.items.select_related('product')
	# Aquí iría la lógica de crear el pedido
	return render(request, "shop/checkout.html", {"cart": cart, "items": items})
