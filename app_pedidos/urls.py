from django.urls import path
from . import views

urlpatterns = [
    path('carrito/', views.ver_carrito, name='ver_carrito'),
    path('mis-pedidos/', views.mis_pedidos, name='mis_pedidos'),

]
