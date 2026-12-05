from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Alumno, PersonalAdministrativo, Profesores, Reporte


def Iniciar_Sesion(request):
    if request.method == 'POST':
        dato_usuario = request.POST.get('usuario', '').strip()
        password = request.POST.get('password', '')

        if not dato_usuario or not password:
            messages.error(request, 'Por favor completa ambos campos.')
            return render(request, 'Iniciar_Sesion.html')

        alumno = Alumno.objects.filter(correo=dato_usuario).first() or \
                 Alumno.objects.filter(username=dato_usuario).first()
        if alumno and alumno.contrasenia == password:
            request.session['usuario_id'] = alumno.pk
            request.session['rol'] = 'alumno'
            return redirect('Panel_Principal_U')

        profesor = Profesores.objects.filter(correo=dato_usuario).first() or \
                   Profesores.objects.filter(username=dato_usuario).first()
        if profesor and profesor.contrasenia == password:
            request.session['usuario_id'] = profesor.pk
            request.session['rol'] = 'profesor'
            return redirect('Panel_Principal_P')

        admin = PersonalAdministrativo.objects.filter(correo=dato_usuario).first() or \
                PersonalAdministrativo.objects.filter(username=dato_usuario).first()
        if admin and admin.contrasenia == password:
            request.session['usuario_id'] = admin.pk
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

        alumno = Alumno.objects.filter(correo=identificador).first() or \
                 Alumno.objects.filter(no_control=identificador).first()
        if alumno and alumno.contrasenia == password:
            request.session['usuario_id'] = alumno.id
            request.session['rol'] = 'alumno'
            return redirect('panel_alumno')

        profesor = Profesores.objects.filter(correo=identificador).first() or \
                   Profesores.objects.filter(numero_empleado=identificador).first()
        if profesor and profesor.contrasenia == password:
            request.session['usuario_id'] = profesor.id
            request.session['rol'] = 'profesor'
            return redirect('panel_profesor')

        admin = PersonalAdministrativo.objects.filter(correo=identificador).first() or \
                PersonalAdministrativo.objects.filter(numero_empleado=identificador).first()
        if admin and admin.contrasenia == password:
            request.session['usuario_id'] = admin.id
            request.session['rol'] = 'administrativo'
            return redirect('panel_admin')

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

        if not rol or not nombre or not correo or not password1 or not password2:
            messages.error(request, 'Completa todos los campos obligatorios.')
            return render(request, 'Registro.html')

        if len(password1) < 6:
            messages.error(request, 'La contraseña debe tener al menos 6 caracteres.')
            return render(request, 'Registro.html')

        if password1 != password2:
            messages.error(request, 'Las contraseñas no coinciden.')
            return render(request, 'Registro.html')

        if rol == 'alumno':
            if not username:
                messages.error(request, 'Debes indicar un nombre de usuario.')
                return render(request, 'Registro.html')

            if not apellidos or not no_control or sexo not in ['M', 'F', 'O']:
                messages.error(request, 'Para alumno debes indicar apellidos, sexo y número de control.')
                return render(request, 'Registro.html')

            if Alumno.objects.filter(username=username).exists():
                messages.error(request, 'Ese nombre de usuario ya está registrado.')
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
                sugerencias='',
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
                sexo=sexo,
                correo=correo,
                foto=foto,
                numero_empleado=numero_empleado,
                area=area,
                contrasenia=password1,
                historial='',
                sugerencias='',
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
                sexo=sexo,
                foto=foto,
                numero_empleado=numero_empleado,
                area=area,
                contrasenia=password1,
                historial='',
                sugerencias='',
            )

        else:
            messages.error(request, 'Selecciona un tipo de cuenta válido.')
            return render(request, 'Registro.html')

        messages.success(request, 'Registro exitoso. Ya puedes iniciar sesión.')
        return redirect('login')

    return render(request, 'Registro.html')


def Reportar_consultar(request):
    return render(request, 'Reportar_consultar.html')


def Reportes(request):
    correo_buscado = request.GET.get('correo_buscar', '').strip()
    reportes_encontrados = None

    if correo_buscado:
        reportes_encontrados = Reporte.objects.filter(
            alumno__correo__icontains=correo_buscado
        ).order_by('-fecha_creacion')

    if request.method == 'POST':
        titulo = request.POST.get('titulo', '').strip()
        motivo = request.POST.get('motivo', '').strip()
        correo = request.POST.get('correo', '').strip()
        nombre_alumno = request.POST.get('nombre_alumno', '').strip()
        quien_reporto = request.POST.get('quien_reporto', '').strip()

        if not titulo or not motivo or not correo or not nombre_alumno or not quien_reporto:
            messages.error(request, 'Completa todos los campos del reporte.')
        else:
            alumno_obj = Alumno.objects.filter(correo=correo).first()
            if not alumno_obj:
                messages.error(request, 'No existe ningún alumno registrado con ese correo.')
            else:
                Reporte.objects.create(
                    alumno=alumno_obj,
                    nombre_alumno=nombre_alumno,
                    titulo=titulo,
                    motivo=motivo,
                    quien_reporto=quien_reporto,
                )
                messages.success(request, 'Reporte guardado correctamente.')
                return redirect('Reportes')

    contexto = {
        'reportes': reportes_encontrados,
        'correo_buscado': correo_buscado,
    }
    return render(request, 'Reportes.html', contexto)


def Reportes_A(request):
    return render(request, 'Reportes_A.html')


def Servicios(request):
    return render(request, 'Servicios.html')


def Sugerencias(request):
    return render(request, 'Sugerencias.html')


def Usuarios(request):
    return render(request, 'Usuarios.html')