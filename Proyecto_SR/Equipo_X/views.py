from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Alumno, PersonalAdministrativo, Profesores

# Create your views here.

def Iniciar_Sesion(request):
    if request.method == 'POST':
        dato_usuario = request.POST.get('usuario', '').strip()
        password = request.POST.get('password', '')

        if not dato_usuario or not password:
            messages.error(request, 'Por favor completa ambos campos.')
            return render(request, 'Iniciar_Sesion.html')

        # 1. Buscar en ALUMNOS
        alumno = Alumno.objects.filter(correo=dato_usuario).first() or \
                 Alumno.objects.filter(username=dato_usuario).first()
        
        if alumno and alumno.contrasenia == password:
            request.session['usuario_id'] = alumno.pk  # <-- Cambiado a .pk
            request.session['rol'] = 'alumno'
            return redirect('Panel_Principal_U')

        # 2. Buscar en PROFESORES
        profesor = Profesores.objects.filter(correo=dato_usuario).first() or \
                   Profesores.objects.filter(username=dato_usuario).first()
        
        if profesor and profesor.contrasenia == password:
            request.session['usuario_id'] = profesor.pk  # <-- Cambiado a .pk
            request.session['rol'] = 'profesor'
            return redirect('Panel_Principal_P')

        # 3. Buscar en PERSONAL ADMINISTRATIVO
        admin = PersonalAdministrativo.objects.filter(correo=dato_usuario).first() or \
                PersonalAdministrativo.objects.filter(username=dato_usuario).first()
        
        if admin and admin.contrasenia == password:
            request.session['usuario_id'] = admin.pk  # <-- Cambiado a .pk
            request.session['rol'] = 'administrativo'
            return redirect('Panel_Principal_P')

        messages.error(request, 'Correo/usuario o contraseña incorrectos.')

    return render(request, 'Iniciar_Sesion.html')
def login_view(request):
    if request.method == 'POST':
        identificador = request.POST.get('usuario', '').strip()
        password = request.POST.get('password', '')

        if not identificador or not password:
            messages.error(request, 'Por favor completa ambos campos.')
            return render(request, 'login.html')

        # 1. Validar si es ALUMNO (busca por correo o no_control)
        alumno = Alumno.objects.filter(correo=identificador).first() or \
                 Alumno.objects.filter(no_control=identificador).first()
        
        if alumno and alumno.contrasenia == password:
            request.session['usuario_id'] = alumno.id
            request.session['rol'] = 'alumno'
            return redirect('panel_alumno') # Redirige al HTML del alumno

        # 2. Validar si es PROFESOR (busca por correo o numero_empleado)
        profesor = Profesores.objects.filter(correo=identificador).first() or \
                   Profesores.objects.filter(numero_empleado=identificador).first()
        
        if profesor and profesor.contrasenia == password:
            request.session['usuario_id'] = profesor.id
            request.session['rol'] = 'profesor'
            return redirect('panel_profesor') # Redirige al HTML del profesor

        # 3. Validar si es PERSONAL ADMINISTRATIVO (busca por correo o numero_empleado)
        admin = PersonalAdministrativo.objects.filter(correo=identificador).first() or \
                PersonalAdministrativo.objects.filter(numero_empleado=identificador).first()
        
        if admin and admin.contrasenia == password:
            request.session['usuario_id'] = admin.id
            request.session['rol'] = 'administrativo'
            return redirect('panel_admin') # Redirige al HTML administrativo

        # Si no encontró coincidencia en ninguna tabla
        messages.error(request, 'Correo/usuario o contraseña incorrectos.')

    return render(request, 'login.html')

def Inicio(request):
    return render(request, 'Inicio.html')
def Panel_Principal_U(request):
    return render(request, 'Panel_Principal_U.html')

def Panel_Principal_P(request):
    return render(request, 'Panel_Principal_P.html')

def Perfil(request):
    return render(request, 'Perfil.html')

def Registro(request):
    if request.method == 'POST':
        rol = request.POST.get('rol', '').strip()
        username = request.POST.get('username', '').strip()
        nombre = request.POST.get('nombre', '').strip()
        apellidos = request.POST.get('apellidos', '').strip()
        sexo = request.POST.get('sexo', '').strip()
        no_control = request.POST.get('no_control', '').strip()
        numero_empleado = request.POST.get('numero_empleado', '').strip()
        area = request.POST.get('area', '').strip()
        correo = request.POST.get('email', '').strip()
        foto = request.FILES.get('foto')
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        # 1. Validaciones generales (incluye username obligatorio)
        if not rol or not username or not nombre or not correo or not password1 or not password2:
            messages.error(request, 'Completa todos los campos obligatorios.')
            return render(request, 'Registro.html')

        if len(password1) < 6:
            messages.error(request, 'La contraseña debe tener al menos 6 caracteres.')
            return render(request, 'Registro.html')

        if password1 != password2:
            messages.error(request, 'Las contraseñas no coinciden.')
            return render(request, 'Registro.html')

        # Evita duplicados de username en cualquiera de los 3 roles
        if (
            Alumno.objects.filter(username=username).exists()
            or Profesores.objects.filter(username=username).exists()
            or PersonalAdministrativo.objects.filter(username=username).exists()
        ):
            messages.error(request, 'Ese nombre de usuario (username) ya está en uso.')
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
                username=username,
                sexo=sexo,
                correo=correo,
                foto=foto,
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
                apellidos=apellidos,
                username=username,
                correo=correo,
                foto=foto,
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
                apellidos=apellidos,
                correo=correo,
                username=username,
                foto=foto,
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
def Reportar_Consulta(request):
    return render(request, 'Reportar_Consulta.html')

def Reportes(request):
    return render(request, 'Reportes.html')

def Reportes_A(request):
    return render(request, 'Reportes_A.html')

def Servicios(request):
    return render(request, 'Servicios.html')

def Sugerencias(request):
    return render(request, 'Sugerencias.html')

def Usuarios(request):
    return render(request, 'Usuarios.html')
