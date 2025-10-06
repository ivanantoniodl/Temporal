from django.db import models

class Usuario(models.Model):
    nombre = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=30, blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} <{self.email}>"


class Video(models.Model):
    titulo = models.CharField(max_length=200)
    url = models.URLField(help_text="URL de YouTube o Vimeo")
    descripcion = models.TextField(blank=True)
    nivel = models.CharField(
        max_length=30,
        choices=[("básico", "Básico"), ("intermedio", "Intermedio"), ("avanzado", "Avanzado")],
        default="básico",
    )
    publicado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.titulo

    # 
    def url_embed(self):
        u = self.url
        # YouTube: https://www.youtube.com/watch?v=ID  ->  https://www.youtube.com/embed/ID
        return u.replace("watch?v=", "embed/")
