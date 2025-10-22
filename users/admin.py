from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    # Añade 'role' y 'telefono' al formulario de edición en el admin
    fieldsets = UserAdmin.fieldsets + (
        ('Datos Adicionales', {'fields': ('role', 'telefono')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Datos Adicionales', {'fields': ('role', 'telefono')}),
    )
    list_display = ['username', 'email', 'first_name', 'last_name', 'role', 'is_staff']