from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # URLS de Autenticación (login, logout)
    path('cuentas/', include('django.contrib.auth.urls')), 
    
    # URLS de la app 'projects'
    path('', include('projects.urls')),
]

# Configuración para servir archivos multimedia (imágenes, PDFs) en DESARROLLO
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)