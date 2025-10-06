from django.db import models

class Video(models.Model):
    titulo = models.CharField(max_length=150)
    url = models.URLField(help_text="URL de YouTube/Vimeo u otro")
    descripcion = models.TextField(blank=True)
    fecha_publicacion = models.DateField()

    def __str__(self):
        return self.titulo

class UsuarioPublico(models.Model):
    nombre = models.CharField(max_length=80)
    apellido = models.CharField(max_length=80)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    fecha_registro = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"
