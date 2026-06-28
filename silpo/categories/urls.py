from django.urls import path

from categories import views

app_name = 'categories'

urlpatterns = [
    path('', views.category_list, name='list'),
    path('create/', views.category_create, name='create'),
    path('delete/<int:id_pk>/', views.category_delete, name='delete'),
    path('update/<int:pk>/', views.category_update, name='update')
]