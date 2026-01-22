from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Product, Cart, Order

def register(request):
    if request.method == "POST":
        User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        return redirect('login')
    return render(request, 'register.html')


def login_user(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('products')
    return render(request, 'login.html')


def logout_user(request):
    logout(request)
    return redirect('login')


@login_required
def products(request):
    items = Product.objects.all()
    return render(request, 'product_list.html', {'items': items})


@login_required
def add_to_cart(request, id):
    Cart.objects.create(
        user=request.user,
        product=Product.objects.get(id=id)
    )
    return redirect('cart')


@login_required
def cart(request):
    cart_items = Cart.objects.filter(user=request.user)
    total = sum(item.product.price for item in cart_items)
    return render(request, 'cart.html', {'cart': cart_items, 'total': total})


@login_required
def place_order(request):
    cart_items = Cart.objects.filter(user=request.user)
    for item in cart_items:
        Order.objects.create(
        user=request.user,
        product=item.product,
        quantity=item.quantity,
        price=item.product.price
        
    )

    cart_items.delete()
    return redirect('my_orders')
@login_required
def my_orders(request):
    orders=Order.objects.filter(user=request.user)
    return render(request,'orders.html',{'orders':orders})