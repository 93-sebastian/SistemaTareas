from django.db import models

class Empleado(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.nombre

class Tarea(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    asignado = models.ForeignKey(Empleado, on_delete=models.CASCADE, related_name='tareas')
    completada = models.BooleanField(default=False)
    creado_en = models.DateTimeField(auto_now_add=True)
    vencimiento = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.titulo