# QUÉ ES: la lógica de cada pantalla (en Django se llaman "vistas").
# PARA QUÉ SIRVE: cada función responde a una visita: busca los datos que hagan
# falta y devuelve la página que verá la persona.
# Las que tienen @login_required exigen haber iniciado sesión.
# Desde "lista" en adelante todo se filtra por el usuario actual: cada persona ve solo sus tareas.
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import RegistroForm, TareaForm
from .models import Tarea


# Crear una cuenta. Si todo está bien, inicia sesión sola y lleva a la lista.
def registro(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect("lista")
    else:
        form = RegistroForm()
    return render(request, "registration/registro.html", {"form": form})


# Página principal: muestra todas las tareas de la persona.
@login_required
def lista(request):
    tareas = Tarea.objects.filter(usuario=request.user)
    return render(request, "tareas/lista.html", {"tareas": tareas})


# Crear una tarea nueva. La asigna automáticamente a quien la escribe.
@login_required
def crear(request):
    form = TareaForm(request.POST or None)
    if form.is_valid():
        tarea = form.save(commit=False)
        tarea.usuario = request.user
        tarea.save()
        return redirect("lista")
    return render(request, "tareas/formulario.html", {"form": form, "titulo": "Nueva tarea"})


# Cambiar los datos de una tarea existente. Si no es tuya, da error 404.
@login_required
def editar(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk, usuario=request.user)
    form = TareaForm(request.POST or None, instance=tarea)
    if form.is_valid():
        form.save()
        return redirect("lista")
    return render(request, "tareas/formulario.html", {"form": form, "titulo": "Editar tarea"})


# Marcar como terminada (o volver a abrir). Solo funciona con el botón, no escribiendo la dirección.
@login_required
@require_POST
def alternar(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk, usuario=request.user)
    tarea.terminada = not tarea.terminada
    tarea.save()
    return redirect("lista")


# Borrar una tarea: primero pregunta (GET) y solo borra cuando se confirma (POST).
@login_required
def borrar(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk, usuario=request.user)
    if request.method == "POST":
        tarea.delete()
        return redirect("lista")
    return render(request, "tareas/confirmar_borrado.html", {"tarea": tarea})
