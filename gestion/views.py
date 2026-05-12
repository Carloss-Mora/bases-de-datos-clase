from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import Group
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (
    AdminRegisterForm,
    ClienteForm,
    EmpleadoForm,
    FacturaForm,
    MesaForm,
    OrdenForm,
    PlatoForm,
)
from .models import Cliente, Empleado, Factura, Mesa, Orden, Plato


def inicio(request):
    contexto = {
        'total_clientes': Cliente.objects.count(),
        'total_empleados': Empleado.objects.count(),
        'total_mesas': Mesa.objects.count(),
        'total_platos': Plato.objects.count(),
        'total_ordenes': Orden.objects.count(),
        'total_facturas': Factura.objects.count(),
    }
    return render(request, 'gestion/inicio.html', contexto)


def register_admin(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AdminRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = True
            user.save()

            administrador_group, _ = Group.objects.get_or_create(name='Administrador')
            user.groups.add(administrador_group)

            login(request, user)
            messages.success(request, 'Registro completado. Has iniciado sesión como administrador.')
            return redirect('dashboard')
    else:
        form = AdminRegisterForm()

    return render(request, 'gestion/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Usuario o contraseña inválidos.')

    return render(request, 'gestion/login.html')


@login_required(login_url='login')
def logout_view(request):
    logout(request)
    messages.success(request, 'Has cerrado sesión correctamente.')
    return redirect('login')


def usuario_es_administrador(user):
    return user.is_authenticated and (user.is_staff or user.groups.filter(name='Administrador').exists())


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def dashboard(request):
    contexto = {
        'usuario': request.user,
        'total_clientes': Cliente.objects.count(),
        'total_empleados': Empleado.objects.count(),
        'total_mesas': Mesa.objects.count(),
        'total_platos': Plato.objects.count(),
        'total_ordenes': Orden.objects.count(),
        'total_facturas': Factura.objects.count(),
    }
    return render(request, 'gestion/admin_dashboard.html', contexto)


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'gestion/clientes.html', {'clientes': clientes})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def cliente_create(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente creado correctamente.')
            return redirect('lista_clientes')
    else:
        form = ClienteForm()
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Crear cliente', 'cancel_url': 'lista_clientes'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def cliente_edit(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente actualizado correctamente.')
            return redirect('lista_clientes')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Editar cliente', 'cancel_url': 'lista_clientes'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def cliente_delete(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        cliente.delete()
        messages.success(request, 'Cliente eliminado correctamente.')
        return redirect('lista_clientes')
    return render(request, 'gestion/confirm_delete.html', {'object': cliente, 'title': 'Eliminar cliente', 'cancel_url': 'lista_clientes'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def lista_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'gestion/empleados.html', {'empleados': empleados})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def empleado_create(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Empleado creado correctamente.')
            return redirect('lista_empleados')
    else:
        form = EmpleadoForm()
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Crear empleado', 'cancel_url': 'lista_empleados'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def empleado_edit(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        form = EmpleadoForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()
            messages.success(request, 'Empleado actualizado correctamente.')
            return redirect('lista_empleados')
    else:
        form = EmpleadoForm(instance=empleado)
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Editar empleado', 'cancel_url': 'lista_empleados'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def empleado_delete(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.delete()
        messages.success(request, 'Empleado eliminado correctamente.')
        return redirect('lista_empleados')
    return render(request, 'gestion/confirm_delete.html', {'object': empleado, 'title': 'Eliminar empleado', 'cancel_url': 'lista_empleados'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def lista_mesas(request):
    mesas = Mesa.objects.all()
    return render(request, 'gestion/mesas.html', {'mesas': mesas})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def mesa_create(request):
    if request.method == 'POST':
        form = MesaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Mesa creada correctamente.')
            return redirect('lista_mesas')
    else:
        form = MesaForm()
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Crear mesa', 'cancel_url': 'lista_mesas'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def mesa_edit(request, pk):
    mesa = get_object_or_404(Mesa, pk=pk)
    if request.method == 'POST':
        form = MesaForm(request.POST, instance=mesa)
        if form.is_valid():
            form.save()
            messages.success(request, 'Mesa actualizada correctamente.')
            return redirect('lista_mesas')
    else:
        form = MesaForm(instance=mesa)
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Editar mesa', 'cancel_url': 'lista_mesas'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def mesa_delete(request, pk):
    mesa = get_object_or_404(Mesa, pk=pk)
    if request.method == 'POST':
        mesa.delete()
        messages.success(request, 'Mesa eliminada correctamente.')
        return redirect('lista_mesas')
    return render(request, 'gestion/confirm_delete.html', {'object': mesa, 'title': 'Eliminar mesa', 'cancel_url': 'lista_mesas'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def lista_platos(request):
    platos = Plato.objects.all()
    return render(request, 'gestion/platos.html', {'platos': platos})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def plato_create(request):
    if request.method == 'POST':
        form = PlatoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Plato creado correctamente.')
            return redirect('lista_platos')
    else:
        form = PlatoForm()
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Crear plato', 'cancel_url': 'lista_platos'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def plato_edit(request, pk):
    plato = get_object_or_404(Plato, pk=pk)
    if request.method == 'POST':
        form = PlatoForm(request.POST, instance=plato)
        if form.is_valid():
            form.save()
            messages.success(request, 'Plato actualizado correctamente.')
            return redirect('lista_platos')
    else:
        form = PlatoForm(instance=plato)
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Editar plato', 'cancel_url': 'lista_platos'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def plato_delete(request, pk):
    plato = get_object_or_404(Plato, pk=pk)
    if request.method == 'POST':
        plato.delete()
        messages.success(request, 'Plato eliminado correctamente.')
        return redirect('lista_platos')
    return render(request, 'gestion/confirm_delete.html', {'object': plato, 'title': 'Eliminar plato', 'cancel_url': 'lista_platos'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def lista_ordenes(request):
    ordenes = Orden.objects.select_related('cliente', 'empleado', 'mesa').all()
    return render(request, 'gestion/ordenes.html', {'ordenes': ordenes})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def orden_create(request):
    if request.method == 'POST':
        form = OrdenForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Orden creada correctamente.')
            return redirect('lista_ordenes')
    else:
        form = OrdenForm()
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Crear orden', 'cancel_url': 'lista_ordenes'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def orden_edit(request, pk):
    orden = get_object_or_404(Orden, pk=pk)
    if request.method == 'POST':
        form = OrdenForm(request.POST, instance=orden)
        if form.is_valid():
            form.save()
            messages.success(request, 'Orden actualizada correctamente.')
            return redirect('lista_ordenes')
    else:
        form = OrdenForm(instance=orden)
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Editar orden', 'cancel_url': 'lista_ordenes'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def orden_delete(request, pk):
    orden = get_object_or_404(Orden, pk=pk)
    if request.method == 'POST':
        orden.delete()
        messages.success(request, 'Orden eliminada correctamente.')
        return redirect('lista_ordenes')
    return render(request, 'gestion/confirm_delete.html', {'object': orden, 'title': 'Eliminar orden', 'cancel_url': 'lista_ordenes'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def lista_facturas(request):
    facturas = Factura.objects.select_related('orden').all()
    return render(request, 'gestion/facturas.html', {'facturas': facturas})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def factura_create(request):
    if request.method == 'POST':
        form = FacturaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Factura creada correctamente.')
            return redirect('lista_facturas')
    else:
        form = FacturaForm()
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Crear factura', 'cancel_url': 'lista_facturas'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def factura_edit(request, pk):
    factura = get_object_or_404(Factura, pk=pk)
    if request.method == 'POST':
        form = FacturaForm(request.POST, instance=factura)
        if form.is_valid():
            form.save()
            messages.success(request, 'Factura actualizada correctamente.')
            return redirect('lista_facturas')
    else:
        form = FacturaForm(instance=factura)
    return render(request, 'gestion/model_form.html', {'form': form, 'title': 'Editar factura', 'cancel_url': 'lista_facturas'})


@login_required(login_url='login')
@user_passes_test(usuario_es_administrador, login_url='login')
def factura_delete(request, pk):
    factura = get_object_or_404(Factura, pk=pk)
    if request.method == 'POST':
        factura.delete()
        messages.success(request, 'Factura eliminada correctamente.')
        return redirect('lista_facturas')
    return render(request, 'gestion/confirm_delete.html', {'object': factura, 'title': 'Eliminar factura', 'cancel_url': 'lista_facturas'})
  