from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Usuario, Video
from .forms import UsuarioForm, VideoForm

# Dashboard (si quieres dejarlo)
def index(request):
    return render(request, "home/index.html")

# --------- V I D E O S ----------
def videos_list(request):
    videos = Video.objects.all()
    return render(request, "home/videos_list.html", {"videos": videos})

def video_create(request):
    form = VideoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Video agregado correctamente.")
        return redirect("videos")
    return render(request, "home/video_form.html", {"form": form})

# --------- U S U A R I O S ----------
def usuarios_list(request):
    usuarios = Usuario.objects.all()
    return render(request, "home/usuarios_list.html", {"usuarios": usuarios})

def usuario_create(request):
    form = UsuarioForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Usuario agregado correctamente.")
        return redirect("usuarios")
    return render(request, "home/usuario_form.html", {"form": form})

# --------- C R É D I T O S ----------
def creditos(request):
    return render(request, "home/creditos.html")
