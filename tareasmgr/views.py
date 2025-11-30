from django.shortcuts import render, get_object_or_404, redirect
from .models import Tarea
from .forms import TareaForm
from django.db.models import Q

def lista_tareas(request):
    q = request.GET.get('q', '')
    filtro = request.GET.get('filtro', '')

    tareas = Tarea.objects.all()

    if q:
        tareas = tareas.filter(
            Q(titulo__icontains=q) | Q(descripcion__icontains=q) | Q(asignado__nombre__icontains=q)
        )

    if filtro == 'completadas':
        tareas = tareas.filter(completada=True)
    elif filtro == 'pendientes':
        tareas = tareas.filter(completada=False)

    return render(request, 'tareasmgr/task_list.html', {
        'tareas': tareas,
        'q': q,
        'filtro': filtro
    })

def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tareasmgr:lista_tareas')
    else:
        form = TareaForm()
    return render(request, 'tareasmgr/task_form.html', {'form': form, 'accion': 'Crear'})

def editar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect('tareasmgr:lista_tareas')
    else:
        form = TareaForm(instance=tarea)
    return render(request, 'tareasmgr/task_form.html', {'form': form, 'accion': 'Editar'})

def eliminar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    if request.method == 'POST':
        tarea.delete()
        return redirect('tareasmgr:lista_tareas')
    return render(request, 'tareasmgr/task_confirm_delete.html', {'tarea': tarea})