# projects/admin.py

from django.contrib import admin
from .models import Proyecto, ActaMateriales, DocumentoCertificacion, EvidenciaFotografica

# Permite añadir materiales, docs y fotos directamente DENTRO del formulario del Proyecto
class ActaMaterialesInline(admin.TabularInline):
    model = ActaMateriales
    extra = 1 # Cuántos campos vacíos mostrar

class DocumentoCertificacionInline(admin.TabularInline):
    model = DocumentoCertificacion
    extra = 1

class EvidenciaFotograficaInline(admin.TabularInline):
    model = EvidenciaFotografica
    extra = 1

@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'cliente', 'estado', 'fecha_inicio', 'fecha_termino')
    list_filter = ('estado', 'cliente')
    search_fields = ('nombre', 'cliente', 'descripcion')
    
    # Filtro de selección múltiple horizontal para los trabajadores
    filter_horizontal = ('asignado_a',)
    
    # Añade los Inlines
    inlines = [
        ActaMaterialesInline,
        DocumentoCertificacionInline,
        EvidenciaFotograficaInline,
    ]

# También registra los modelos por separado (opcional si solo usas Inlines)
admin.site.register(ActaMateriales)
admin.site.register(DocumentoCertificacion)
admin.site.register(EvidenciaFotografica)