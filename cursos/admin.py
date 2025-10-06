from django.contrib import admin
from .models import Video, UsuarioPublico

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('id','titulo','fecha_publicacion','url')
    search_fields = ('titulo',)

@admin.register(UsuarioPublico)
class UsuarioPublicoAdmin(admin.ModelAdmin):
    list_display = ('id','nombre','apellido','email','telefono','fecha_registro')
    search_fields = ('nombre','apellido','email')
