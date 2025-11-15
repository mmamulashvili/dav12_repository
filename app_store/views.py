from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product, Cart, Comment, Rate

def home(request):
    products = Product.objects.all()
    return render(request, 'app_store/home.html', {"products": products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    comments = Comment.objects.filter(product=product)
    rates = Rate.objects.filter(product=product)
    return render(request, "app_store/product_detail.html", {
        "product": product,
        "comments": comments,
        "rates": rates
    })

@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart, created = Cart.objects.get_or_create(user=request.user, is_paid=False)
    cart.products.add(product)
    return redirect("cart")

@login_required
def cart_page(request):
    cart, created = Cart.objects.get_or_create(user=request.user, is_paid=False)
    return render(request, "app_store/cart.html", {"cart": cart})
