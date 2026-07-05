from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.show_products, name='show_products'),
    path('category/<slug:slug>/', views.products_by_category, name='products_by_category'),
    path('<slug:slug>/', views.product_detail, name='details'),
    path('update/<int:id>/', views.product_update, name='update'),
    path('create/', views.product_create, name='create'),
    path('delete/<int:id>/', views.product_delete, name='delete'),
]