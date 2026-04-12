from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Cart, CartItem
from products.models import Product

def get_or_create_cart(user):
    cart, _ = Cart.objects.get_or_create(user=user)  # _ means we don't care about the created bool
    return cart

@login_required
def cart_detail(request):
    cart = get_or_create_cart(request.user)
    return render(request, 'cart/cart_detail.html', {'cart': cart})

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    cart = get_or_create_cart(request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:                              # product already in cart
        if item.quantity < product.stock:
            item.quantity += 1
            item.save()
            messages.success(request, f'Updated {product.name} quantity.')
        else:
            messages.warning(request, f'Only {product.stock} in stock!')
    else:
        messages.success(request, f'{product.name} added to cart!')
    return redirect('cart_detail')

@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    messages.success(request, 'Item removed.')
    return redirect('cart_detail')