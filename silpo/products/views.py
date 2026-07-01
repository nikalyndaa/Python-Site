from django.shortcuts import render
from products.models import Product
# Create your views here.

def show_products(request):
    products = Product.objects.prefetch_related('images').all()
    return render(request, 'products_list.html', {"products": products})

def products_by_category(request, slug):
    products = Product.objects.filter(category__slug=slug)
    return render(request, 'products_list.html', {'products': products})