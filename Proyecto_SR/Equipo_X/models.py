from django.db import models

# Create your models here.
from django.db import models

class Alumno(models.Model):
    id_Alumno = models.AutoField(primary_key=True)
    foto = models.ImageField(upload_to='alumnos/', null=True, blank=True)
    nombre = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=50)
    contrasenia = models.CharField(max_length=150)
    correo = models.EmailField()
    no_control = models.CharField(max_length=50)
    estadisticas = models.CharField(max_length=50)
    historial = models.TextField()
    reportes = models.TextField()
    sugerencias = models.TextField()
    reportes_problemas = models.TextField()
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
    nombre = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=50)
    contrasenia = models.CharField(max_length=150)
    correo = models.EmailField()
    numero_empleado = models.CharField(max_length=50)
    historial = models.TextField()
    reportes = models.TextField()
    sugerencias = models.TextField()
    reportes_problemas = models.TextField()
    area = models.CharField(max_length=50)

    class Meta:
        verbose_name = "Personal Administrativo"
        verbose_name_plural = "Personal Administrativo"

    def __str__(self):
        return self.nombre


class Profesores(models.Model):
    id_Profesor = models.AutoField(primary_key=True)
    foto = models.ImageField(upload_to='profesores/', null=True, blank=True)
    nombre = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=50)
    contrasenia = models.CharField(max_length=150)
    correo = models.EmailField()
    numero_empleado = models.CharField(max_length=50)
    historial = models.TextField()
    reportes = models.TextField()
    sugerencias = models.TextField()
    reportes_problemas = models.TextField()
    area = models.CharField(max_length=50)

    class Meta:
        verbose_name = "Profesor"
        verbose_name_plural = "Profesores"

    def __str__(self):
        return f"{self.nombre} {self.apellido}"