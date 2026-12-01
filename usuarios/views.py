from django.shortcuts import get_object_or_404, redirect, render
from usuarios.forms import UsuarioForm
from usuarios.models import Usuario


def homeUsuarios(request):
    return render(request, 'homeUsuarios.html')


def listarUsuarios(request):
    usuarios = Usuario.objects.select_related('carrera').all()
    return render(request, 'listarUsuarios.html', {'usuarios': usuarios})


def crearUsuarios(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listarUsuarios')
    else:
        form = UsuarioForm()

    return render(request, 'crearUsuarios.html', {
        'form': form,
        'titulo': 'Nuevo Usuario',
    })


def editarUsuarios(request, pk):
    usuario = get_object_or_404(Usuario, pk=pk)

    if request.method == 'POST':
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            return redirect('listarUsuarios')
    else:
        form = UsuarioForm(instance=usuario)

    return render(request, 'crearUsuarios.html', {
        'form': form,
        'titulo': 'Editar Usuario',
    })


def eliminarUsuarios(request, pk):
    usuario = get_object_or_404(Usuario, pk=pk)

    if request.method == 'POST':
        usuario.delete()
        return redirect('listarUsuarios')

    return render(request, 'eliminarUsuarios.html', {'usuario': usuario})
