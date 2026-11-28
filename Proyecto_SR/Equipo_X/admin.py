from django.contrib import admin

# Register your models here.
from .models import Alumno, PersonalAdministrativo, Profesores

admin.site.register(Alumno)
admin.site.register(PersonalAdministrativo)
admin.site.register(Profesores)