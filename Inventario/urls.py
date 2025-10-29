from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_inventario, name='lista_inventario'),
    path('anadir/', views.anadir_producto, name='anadir_producto'),
    path('editar/<int:pk>/', views.editar_producto, name='editar_producto'),
    path('descontar/<int:pk>/', views.descontar_existencias, name='descontar_existencias'),
    path('incrementar/<int:pk>/', views.incrementar_existencias, name='incrementar_existencias'),
    path('eliminar/<int:pk>/', views.eliminar_producto, name='eliminar_producto'),
]