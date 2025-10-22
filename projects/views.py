# projects/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Proyecto, EvidenciaFotografica, DocumentoCertificacion, ActaMateriales # Asegúrate que ActaMateriales esté importado
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.conf import settings
import os
from .forms import (
    ProyectoForm,
    EvidenciaFotograficaForm,
    DocumentoCertificacionForm,
    ActaMaterialesForm
)

@login_required
def dashboard_view(request):
    if request.user.role == 'ADMIN' or request.user.is_superuser:
        proyectos_en_curso = Proyecto.objects.filter(estado='EN_CURSO')
        proyectos_pendientes = Proyecto.objects.filter(estado='PENDIENTE')
        proyectos_finalizados = Proyecto.objects.filter(estado='FINALIZADO')
    else:
        user = request.user
        proyectos_en_curso = Proyecto.objects.filter(estado='EN_CURSO', asignado_a=user)
        proyectos_pendientes = Proyecto.objects.filter(estado='PENDIENTE', asignado_a=user)
        proyectos_finalizados = Proyecto.objects.filter(estado='FINALIZADO', asignado_a=user)
    context = {
        'proyectos_en_curso': proyectos_en_curso,
        'proyectos_pendientes': proyectos_pendientes,
        'proyectos_finalizados': proyectos_finalizados,
    }
    return render(request, 'projects/dashboard.html', context)

@login_required
def proyecto_detalle_view(request, pk):
    proyecto = get_object_or_404(Proyecto, pk=pk)
    
    form_foto = EvidenciaFotograficaForm()
    form_doc = DocumentoCertificacionForm()
    form_material = ActaMaterialesForm()
    
    if request.method == 'POST':
        if 'submit_foto' in request.POST:
            form_foto = EvidenciaFotograficaForm(request.POST, request.FILES)
            if form_foto.is_valid():
                tipo = form_foto.cleaned_data['tipo']
                descripcion = form_foto.cleaned_data['descripcion']
                imagenes = request.FILES.getlist('imagenes')
                for img in imagenes:
                    EvidenciaFotografica.objects.create(
                        proyecto=proyecto,
                        tipo=tipo,
                        descripcion=descripcion,
                        imagen=img
                    )
                return redirect('proyecto-detalle', pk=proyecto.pk)

        elif 'submit_doc' in request.POST:
            form_doc = DocumentoCertificacionForm(request.POST, request.FILES)
            if form_doc.is_valid():
                nuevo_doc = form_doc.save(commit=False)
                nuevo_doc.proyecto = proyecto
                nuevo_doc.save()
                return redirect('proyecto-detalle', pk=proyecto.pk)
        
        elif 'submit_material' in request.POST:
            form_material = ActaMaterialesForm(request.POST)
            if form_material.is_valid():
                nuevo_material = form_material.save(commit=False)
                nuevo_material.proyecto = proyecto
                nuevo_material.save()
                return redirect('proyecto-detalle', pk=proyecto.pk)

    if (request.user.role != 'ADMIN' and
        not request.user.is_superuser and
        request.user not in proyecto.asignado_a.all()):
        return redirect('dashboard')

    context = {
        'proyecto': proyecto,
        'form_foto': form_foto,
        'form_doc': form_doc,
        'form_material': form_material,
    }
    return render(request, 'projects/proyecto_detalle.html', context)

@login_required
def generar_reporte_pdf(request, pk):
    from weasyprint import HTML, CSS
    proyecto = get_object_or_404(Proyecto, pk=pk)
    context = {'proyecto': proyecto}
    html_string = render_to_string('projects/reporte_pdf_template.html', context)
    css_url = 'https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css'
    css = CSS(css_url)
    html = HTML(string=html_string, base_url=request.build_absolute_uri())
    pdf = html.write_pdf(stylesheets=[css])
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="reporte_sitetech_{proyecto.nombre}.pdf"'
    return response

@login_required
def proyecto_crear_view(request):
    if request.user.role != 'ADMIN' and not request.user.is_superuser:
        return redirect('dashboard')
    if request.method == 'POST':
        form = ProyectoForm(request.POST)
        if form.is_valid():
            proyecto = form.save(commit=False)
            proyecto.save()
            form.save_m2m()
            return redirect('proyecto-detalle', pk=proyecto.pk)
    else:
        form = ProyectoForm()
    context = {
        'form': form,
        'titulo_pagina': 'Crear Nuevo Proyecto'
    }
    return render(request, 'projects/proyecto_form.html', context)

@login_required
def foto_eliminar_view(request, pk):
    foto = get_object_or_404(EvidenciaFotografica, pk=pk)
    proyecto_id = foto.proyecto.id
    if (request.user.role == 'ADMIN' or
        request.user.is_superuser or
        request.user in foto.proyecto.asignado_a.all()):
        if request.method == 'POST':
            foto.delete()
            return redirect('proyecto-detalle', pk=proyecto_id)
    return redirect('proyecto-detalle', pk=proyecto_id)

@login_required
def proyecto_editar_view(request, pk):
    if request.user.role != 'ADMIN' and not request.user.is_superuser:
        return redirect('dashboard')
    proyecto = get_object_or_404(Proyecto, pk=pk)
    if request.method == 'POST':
        form = ProyectoForm(request.POST, instance=proyecto)
        if form.is_valid():
            proyecto_editado = form.save(commit=False)
            proyecto_editado.save()
            form.save_m2m()
            return redirect('proyecto-detalle', pk=proyecto.pk)
    else:
        form = ProyectoForm(instance=proyecto)
    context = {
        'form': form,
        'titulo_pagina': 'Editar Proyecto'
    }
    return render(request, 'projects/proyecto_form.html', context)

# --- VISTA NUEVA PARA ELIMINAR MATERIALES ---
@login_required
def material_eliminar_view(request, pk):
    # Busca el material por su ID
    material = get_object_or_404(ActaMateriales, pk=pk)
    proyecto_id = material.proyecto.id
    
    # Lógica de permisos (Admin o asignado al proyecto pueden eliminar)
    if (request.user.role == 'ADMIN' or
        request.user.is_superuser or
        request.user in material.proyecto.asignado_a.all()):
        
        # Usamos POST para seguridad
        if request.method == 'POST':
            material.delete()
            # Redirige de vuelta a la página de detalles del proyecto
            return redirect('proyecto-detalle', pk=proyecto_id)
    
    # Si no es POST o no tiene permisos, simplemente lo regresa a la página de detalles
    return redirect('proyecto-detalle', pk=proyecto_id)