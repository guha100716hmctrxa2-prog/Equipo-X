from django.shortcuts import render

# Create your views here.

def Informacion(request):
    return render(request, 'Informacion.html')

def Iniciar_Sesion(request):
    return render(request, 'Iniciar_Sesion.html')

def Inicio(request):
    return render(request, 'Inicio.html')

def Perfil(request):
    return render(request, 'Perfil.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Alumno, PersonalAdministrativo, Profesores


def Registro(request):
    if request.method == 'POST':
        rol = request.POST.get('rol', '').strip()
        nombre = request.POST.get('nombre', '').strip()
        apellidos = request.POST.get('apellidos', '').strip()
        sexo = request.POST.get('sexo', '').strip()
        no_control = request.POST.get('no_control', '').strip()
        numero_empleado = request.POST.get('numero_empleado', '').strip()
        area = request.POST.get('area', '').strip()
        correo = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        # 1. Validaciones generales
        if not rol or not nombre or not correo or not password1 or not password2:
            messages.error(request, 'Completa todos los campos obligatorios.')
            return render(request, 'Registro.html')

        if len(password1) < 6:
            messages.error(request, 'La contraseña debe tener al menos 6 caracteres.')
            return render(request, 'Registro.html')

        if password1 != password2:
            messages.error(request, 'Las contraseñas no coinciden.')
            return render(request, 'Registro.html')

        # 2. Validaciones y guardado según el rol
        if rol == 'alumno':
            if not apellidos or not no_control or sexo not in ['M', 'F', 'O']:
                messages.error(request, 'Para alumno debes indicar apellidos, sexo y número de control.')
                return render(request, 'Registro.html')

            if Alumno.objects.filter(no_control=no_control).exists():
                messages.error(request, 'Ese número de control ya está registrado.')
                return render(request, 'Registro.html')

            if Alumno.objects.filter(correo=correo).exists():
                messages.error(request, 'Ese correo ya está registrado como alumno.')
                return render(request, 'Registro.html')

            Alumno.objects.create(
                nombre=nombre,
                apellidos=apellidos,
                sexo=sexo,
                correo=correo,
                no_control=no_control,
                contrasenia=password1,
                estadisticas='',
                historial='',
                reportes='',
                sugerencias='',
                reportes_problemas='',
            )

        elif rol == 'profesor':
            if not apellidos or not numero_empleado or not area:
                messages.error(request, 'Para profesor debes indicar apellidos, número de empleado y área.')
                return render(request, 'Registro.html')

            if Profesores.objects.filter(numero_empleado=numero_empleado).exists():
                messages.error(request, 'Ese número de empleado ya está registrado.')
                return render(request, 'Registro.html')

            if Profesores.objects.filter(correo=correo).exists():
                messages.error(request, 'Ese correo ya está registrado como profesor.')
                return render(request, 'Registro.html')

            Profesores.objects.create(
                nombre=nombre,
                apellido=apellidos,
                correo=correo,
                numero_empleado=numero_empleado,
                area=area,
                contrasenia=password1,
                historial='',
                reportes='',
                sugerencias='',
                reportes_problemas='',
            )

        elif rol == 'administrativo':
            if not numero_empleado or not area:
                messages.error(request, 'Para personal administrativo debes indicar número de empleado y área.')
                return render(request, 'Registro.html')

            if PersonalAdministrativo.objects.filter(numero_empleado=numero_empleado).exists():
                messages.error(request, 'Ese número de empleado ya está registrado.')
                return render(request, 'Registro.html')

            if PersonalAdministrativo.objects.filter(correo=correo).exists():
                messages.error(request, 'Ese correo ya está registrado como personal administrativo.')
                return render(request, 'Registro.html')

            PersonalAdministrativo.objects.create(
                nombre=nombre,
                correo=correo,
                numero_empleado=numero_empleado,
                area=area,
                contrasenia=password1,
                historial='',
                reportes='',
                sugerencias='',
                reportes_problemas='',
            )

        else:
            messages.error(request, 'Selecciona un tipo de cuenta válido.')
            return render(request, 'Registro.html')

        messages.success(request, 'Registro exitoso. Ya puedes iniciar sesión.')
        return redirect('login')

    return render(request, 'Registro.html')


def Consultar_Registrar(request):
    return render(request, 'Consultar_Registrar.html')

def Reportes(request):
    return render(request, 'Reportes.html')

def Servicios(request):
    return render(request, 'Servicios.html')

def Sugerencias(request):
    return render(request, 'Sugerencias.html')

def Usuarios(request):
    return render(request, 'Usuarios.html')
