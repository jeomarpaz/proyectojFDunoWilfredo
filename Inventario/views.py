from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Inventario
from .forms import ProductoForm
from django.db.models import Q

@login_required
def lista_inventario(request):
    query = request.GET.get('q')
    filtro_stock = request.GET.get('filtro')
    
    inventarios = Inventario.objects.all().order_by('descripcion')

    if filtro_stock == 'rojo':
        inventarios = inventarios.filter(existencias=0)
    elif filtro_stock == 'amarillo':
        inventarios = inventarios.filter(existencias__gt=0, existencias__lt=2)

    if query:
        inventarios = inventarios.filter(
            Q(codigo_producto__icontains=query) | 
            Q(descripcion__icontains=query)
        )

    context = {'inventarios': inventarios, 'search_query': query, 'filtro_activo': filtro_stock}
    return render(request, 'Inventarios.html', context)

@login_required
def anadir_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_inventario')
    else:
        form = ProductoForm()
    return render(request, 'producto_form.html', {'form': form, 'titulo': 'Añadir Producto'})

@login_required
def editar_producto(request, pk):
    producto = get_object_or_404(Inventario, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('lista_inventario')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'producto_form.html', {'form': form, 'titulo': 'Editar Producto'})

@login_required
def descontar_existencias(request, pk):
    producto = get_object_or_404(Inventario, pk=pk)
    if request.method == 'POST':
        cantidad_a_descontar = int(request.POST.get('cantidad', 1))
        if producto.existencias >= cantidad_a_descontar:
            producto.existencias -= cantidad_a_descontar
            producto.save()
    return redirect('lista_inventario')

@login_required
def incrementar_existencias(request, pk):
    producto = get_object_or_404(Inventario, pk=pk)
    if request.method == 'POST':
        cantidad_a_incrementar = int(request.POST.get('cantidad', 1))
        producto.existencias += cantidad_a_incrementar
        producto.save()
    return redirect('lista_inventario')

@login_required
def eliminar_producto(request, pk):
    producto = get_object_or_404(Inventario, pk=pk)
    if request.method == 'POST':
        producto.delete()
    return redirect('lista_inventario')