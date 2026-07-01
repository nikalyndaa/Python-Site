from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.show_products, name='show_products'),
    path('category/<slug:slug>/', views.products_by_category, name='products_by_category'),
]