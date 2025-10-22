# projects/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard_view, name='dashboard'),
    
    # Proyectos
    path('proyecto/nuevo/', views.proyecto_crear_view, name='proyecto-crear'),
    path('proyecto/<int:pk>/', views.proyecto_detalle_view, name='proyecto-detalle'),
    path('proyecto/<int:pk>/editar/', views.proyecto_editar_view, name='proyecto-editar'),
    path('proyecto/<int:pk>/reporte-pdf/', views.generar_reporte_pdf, name='generar-reporte-pdf'),
    
    # Fotos
    path('foto/<int:pk>/eliminar/', views.foto_eliminar_view, name='foto-eliminar'),

    # --- URL NUEVA PARA ELIMINAR MATERIALES ---
    path('material/<int:pk>/eliminar/', views.material_eliminar_view, name='material-eliminar'),
]