# projects/forms.py

from django import forms
from .models import Proyecto, EvidenciaFotografica, DocumentoCertificacion, ActaMateriales

class ProyectoForm(forms.ModelForm):
    
    # (Esta sección se deja vacía a propósito)

    class Meta:
        model = Proyecto
        fields = [
            'nombre', 
            'cliente', 
            'direccion',
            'descripcion',
            'estado',
            'fecha_inicio', 
            'fecha_termino', 
            'plazo_cliente',
            'asignado_a'
        ]
        
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'asignado_a': forms.SelectMultiple(attrs={'size': '5'}),
            'fecha_inicio': forms.TextInput(attrs={'type': 'date'}),
            'fecha_termino': forms.TextInput(attrs={'type': 'date'}),
            'plazo_cliente': forms.TextInput(attrs={'type': 'date'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                continue
            elif field_name == 'asignado_a':
                field.widget.attrs['class'] = 'form-select'
            else:
                field.widget.attrs['class'] = 'form-control'


# --- CLASE MODIFICADA ---
class EvidenciaFotograficaForm(forms.ModelForm):
    """
    Formulario para subir MÚLTIPLES Fotos de evidencia.
    El campo de las imágenes se añadirá manualmente en el HTML.
    """
    
    # --- ¡CAMBIO IMPORTANTE! ---
    # Hemos eliminado el campo 'imagenes = forms.ImageField(...)'
    # que estaba aquí y causaba el error.

    class Meta:
        model = EvidenciaFotografica
        # 'imagen' se quita de aquí
        fields = ['tipo', 'descripcion']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Aplicamos las clases de Bootstrap
        self.fields['tipo'].widget.attrs['class'] = 'form-select'
        self.fields['descripcion'].widget.attrs['class'] = 'form-control'
        # (Ya no es necesario aplicar estilo a 'imagenes' aquí)


class DocumentoCertificacionForm(forms.ModelForm):
    # ... (Esta clase no cambia) ...
    class Meta:
        model = DocumentoCertificacion
        fields = ['nombre_documento', 'archivo_pdf']
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['nombre_documento'].widget.attrs['class'] = 'form-control'
        self.fields['archivo_pdf'].widget.attrs['class'] = 'form-control'


class ActaMaterialesForm(forms.ModelForm):
    # ... (Esta clase no cambia) ...
    class Meta:
        model = ActaMateriales
        fields = ['nombre_material', 'cantidad', 'unidad']
        widgets = {
            'cantidad': forms.NumberInput(attrs={'min': '1'}),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['nombre_material'].widget.attrs['class'] = 'form-control'
        self.fields['cantidad'].widget.attrs['class'] = 'form-control'
        self.fields['unidad'].widget.attrs['class'] = 'form-control'