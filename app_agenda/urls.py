from django.urls import path
from . import views

urlpatterns = [
    path('servicios/', views.lista_servicios, name='lista_servicios'),
    path('mis-citas/', views.mis_citas, name='mis_citas'),
]
