from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_admin, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('clientes/', views.lista_clientes, name='lista_clientes'),
    path('clientes/nuevo/', views.cliente_create, name='cliente_create'),
    path('clientes/<int:pk>/editar/', views.cliente_edit, name='cliente_edit'),
    path('clientes/<int:pk>/eliminar/', views.cliente_delete, name='cliente_delete'),

    path('empleados/', views.lista_empleados, name='lista_empleados'),
    path('empleados/nuevo/', views.empleado_create, name='empleado_create'),
    path('empleados/<int:pk>/editar/', views.empleado_edit, name='empleado_edit'),
    path('empleados/<int:pk>/eliminar/', views.empleado_delete, name='empleado_delete'),

    path('mesas/', views.lista_mesas, name='lista_mesas'),
    path('mesas/nuevo/', views.mesa_create, name='mesa_create'),
    path('mesas/<int:pk>/editar/', views.mesa_edit, name='mesa_edit'),
    path('mesas/<int:pk>/eliminar/', views.mesa_delete, name='mesa_delete'),

    path('platos/', views.lista_platos, name='lista_platos'),
    path('platos/nuevo/', views.plato_create, name='plato_create'),
    path('platos/<int:pk>/editar/', views.plato_edit, name='plato_edit'),
    path('platos/<int:pk>/eliminar/', views.plato_delete, name='plato_delete'),

    path('ordenes/', views.lista_ordenes, name='lista_ordenes'),
    path('ordenes/nuevo/', views.orden_create, name='orden_create'),
    path('ordenes/<int:pk>/editar/', views.orden_edit, name='orden_edit'),
    path('ordenes/<int:pk>/eliminar/', views.orden_delete, name='orden_delete'),

    path('facturas/', views.lista_facturas, name='lista_facturas'),
    path('facturas/nuevo/', views.factura_create, name='factura_create'),
    path('facturas/<int:pk>/editar/', views.factura_edit, name='factura_edit'),
    path('facturas/<int:pk>/eliminar/', views.factura_delete, name='factura_delete'),
]

