"""
Admin configuration for users app.
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Municipalidad, Favorito, HistorialLectura


@admin.register(Municipalidad)
class MunicipalidadAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'departamento', 'codigo', 'activo']
    list_filter = ['departamento', 'activo']
    search_fields = ['nombre', 'departamento', 'codigo']
    ordering = ['departamento', 'nombre']


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'role', 'municipalidad', 'is_active']
    list_filter = ['role', 'is_active', 'municipalidad__departamento']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Información SISFOM', {
            'fields': ('role', 'municipalidad', 'cargo', 'telefono', 'foto', 'onboarding_completado')
        }),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Información SISFOM', {
            'fields': ('role', 'municipalidad', 'cargo')
        }),
    )


@admin.register(Favorito)
class FavoritoAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'articulo', 'created_at']
    list_filter = ['created_at']
    search_fields = ['usuario__username', 'articulo__titulo']


@admin.register(HistorialLectura)
class HistorialLecturaAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'articulo', 'progreso', 'ultima_lectura']
    list_filter = ['ultima_lectura']
    search_fields = ['usuario__username', 'articulo__titulo']
