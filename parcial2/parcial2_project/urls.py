from django.contrib import admin
from django.urls import path
from main import views as v

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", v.index, name="dashboard"),

    # Videos
    path("videos/", v.videos_list, name="videos"),
    path("videos/nuevo/", v.video_create, name="video_nuevo"),

    # Usuarios
    path("usuarios/", v.usuarios_list, name="usuarios"),
    path("usuarios/nuevo/", v.usuario_create, name="usuario_nuevo"),

    # Créditos
    path("creditos/", v.creditos, name="creditos"),
]
