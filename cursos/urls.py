from django.urls import path
from . import views

app_name = 'cursos'

urlpatterns = [
    path('', views.home, name='home'),
    path('videos/', views.videos_lista, name='videos_lista'),
    path('videos/nuevo/', views.video_crear, name='video_crear'),
    path('usuarios/', views.usuarios_lista, name='usuarios_lista'),
    path('usuarios/nuevo/', views.usuario_crear, name='usuario_crear'),
    path('creditos/', views.creditos, name='creditos'),
]
