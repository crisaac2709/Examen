from django.db import models

# Create your models here.
class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    cedula = models.CharField(max_length=10, unique=True)
    fecha_nacimiento = models.DateField(null=False)
    foto = models.ImageField(upload_to="estudiantes/")


    def __str__(self):
        return f'{self.nombre} {self.apellido}'
    


class Curso(models.Model):
    nombre = models.CharField(max_length=100)
    creditos = models.PositiveSmallIntegerField(default=1)
    descripcion = models.TextField()

    def __str__(self):
        return f'{self.nombre}'
    

class Inscripcion(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Inscripcion: {self.pk} {self.curso} - {self.estudiante}'