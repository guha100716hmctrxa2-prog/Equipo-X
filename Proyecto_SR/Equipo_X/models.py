from django.db import models

class Alumno(models.Model):
    id_Alumno = models.AutoField(primary_key=True)
    foto = models.ImageField(upload_to='alumnos/', null=True, blank=True)
    username = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=50)
    contrasenia = models.CharField(max_length=150)
    correo = models.EmailField(unique=True)
    no_control = models.CharField(max_length=50, unique=True)
    estadisticas = models.CharField(max_length=50, blank=True, null=True)
    historial = models.TextField(blank=True, null=True)
    reportes = models.TextField(blank=True, null=True)
    sugerencias = models.TextField(blank=True, null=True)
    reportes_problemas = models.TextField(blank=True, null=True)
    SEXO = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otro'),
    ]
    sexo = models.CharField(max_length=1, choices=SEXO)

    def __str__(self):
        return f"{self.nombre} {self.apellidos}"


class PersonalAdministrativo(models.Model):
    id_Personal = models.AutoField(primary_key=True)
    foto = models.ImageField(upload_to='personal/', null=True, blank=True)
    username = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=50, blank=True, null=True)
    contrasenia = models.CharField(max_length=150)
    correo = models.EmailField(unique=True)
    numero_empleado = models.CharField(max_length=50, unique=True)
    historial = models.TextField(blank=True, null=True)
    reportes = models.TextField(blank=True, null=True)
    sugerencias = models.TextField(blank=True, null=True)
    reportes_problemas = models.TextField(blank=True, null=True)
    area = models.CharField(max_length=50)

    class Meta:
        verbose_name = "Personal Administrativo"
        verbose_name_plural = "Personal Administrativo"

    def __str__(self):
        return self.nombre


class Profesores(models.Model):
    id_Profesor = models.AutoField(primary_key=True)
    foto = models.ImageField(upload_to='profesores/', null=True, blank=True)
    username = models.CharField(max_length=150, default="profesor")
    nombre = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=50)
    contrasenia = models.CharField(max_length=150)
    correo = models.EmailField(unique=True)
    numero_empleado = models.CharField(max_length=50, unique=True)
    historial = models.TextField(blank=True, null=True)
    reportes = models.TextField(blank=True, null=True)
    sugerencias = models.TextField(blank=True, null=True)
    reportes_problemas = models.TextField(blank=True, null=True)
    area = models.CharField(max_length=50)

    class Meta:
        verbose_name = "Profesor"
        verbose_name_plural = "Profesores"

    def __str__(self):
        return f"{self.nombre} {self.apellidos}"