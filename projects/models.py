# projects/models.py

from django.db import models
from django.conf import settings # Importa el CustomUser

# --- ESTA ES LA FUNCIÓN CORREGIDA ---
def project_file_path(instance, filename):
    """
    Guarda los archivos en 'media/proyectos/<id_del_proyecto>/<filename>'
    
    La vista (proyecto_detalle_view) se asegura de asignar
    el 'proyecto' a la 'instance' (foto o doc) ANTES de guardarla.
    Así que 'instance.proyecto.id' siempre estará disponible aquí.
    """
    return f'proyectos/{instance.proyecto.id}/{filename}'
# --- FIN DE LA CORRECCIÓN ---


class Proyecto(models.Model):
    
    class EstadoOpciones(models.TextChoices):
        PENDIENTE = 'PENDIENTE', 'Pendiente'
        EN_CURSO = 'EN_CURSO', 'En Curso'
        FINALIZADO = 'FINALIZADO', 'Finalizado'
        LICITACION = 'LICITACION', 'Licitación'

    # Datos básicos
    nombre = models.CharField(max_length=255, verbose_name="Nombre del Proyecto/Licitación")
    cliente = models.CharField(max_length=200)
    
    # Campo de dirección que añadimos
    direccion = models.CharField(max_length=255, blank=True, null=True, verbose_name="Dirección del Proyecto")
    
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    
    # Fechas Clave
    fecha_inicio = models.DateField(verbose_name="Fecha de Inicio")
    fecha_termino = models.DateField(verbose_name="Fecha de Término Estimada")
    plazo_cliente = models.DateField(verbose_name="Plazo del Cliente", blank=True, null=True)
    
    # Estado
    estado = models.CharField(
        max_length=50, 
        choices=EstadoOpciones.choices, 
        default=EstadoOpciones.PENDIENTE
    )
    
    # Asignación (Relación con usuarios 'Trabajador')
    asignado_a = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="proyectos_asignados",
        blank=True,
        # Limita las opciones a usuarios que sean 'TRABAJADOR'
        limit_choices_to={'role': 'TRABAJADOR'} 
    )
    
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.nombre} ({self.cliente})"

    class Meta:
        ordering = ['-fecha_inicio']


class ActaMateriales(models.Model):
    proyecto = models.ForeignKey(
        Proyecto, 
        on_delete=models.CASCADE, 
        related_name="materiales"
    )
    nombre_material = models.CharField(max_length=255, verbose_name="Material/Equipo")
    cantidad = models.PositiveIntegerField(default=1)
    unidad = models.CharField(max_length=50, blank=True, null=True, help_text="Ej: mts, unidades, kg")

    def __str__(self):
        return f"{self.cantidad} x {self.nombre_material} para {self.proyecto.nombre}"

class DocumentoCertificacion(models.Model):
    proyecto = models.ForeignKey(
        Proyecto, 
        on_delete=models.CASCADE, 
        related_name="documentos"
    )
    nombre_documento = models.CharField(max_length=255, verbose_name="Nombre Documento")
    archivo_pdf = models.FileField(
        upload_to=project_file_path,  # Usa la función corregida
        verbose_name="Archivo (PDF)"
    )

    def __str__(self):
        return self.nombre_documento

class EvidenciaFotografica(models.Model):
    
    class TipoEvidencia(models.TextChoices):
        ANTES = 'ANTES', 'Antes'
        DESPUES = 'DESPUES', 'Después'
        DURANTE = 'DURANTE', 'Durante'

    proyecto = models.ForeignKey(
        Proyecto, 
        on_delete=models.CASCADE, 
        related_name="fotos"
    )
    tipo = models.CharField(
        max_length=50, 
        choices=TipoEvidencia.choices, 
        default=TipoEvidencia.ANTES
    )
    descripcion = models.CharField(max_length=255, blank=True, null=True)
    imagen = models.ImageField(
        upload_to=project_file_path,  # Usa la función corregida
        verbose_name="Imagen"
    )
    
    def __str__(self):
        return f"Foto ({self.tipo}) de {self.proyecto.nombre}"