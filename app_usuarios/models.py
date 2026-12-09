from django.db import models
from django.conf import settings

class Perfil(models.Model):
    usuario = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,related_name='perfil')
    telefono = models.TextField(blank=True)
    direccion= models.CharField(max_length=200,blank=True, verbose_name="direccion")
    barrios = models.TextField(blank=True)
    def __str__(self):
        return f"Perfil de {self.usuario.username}"

class Mascota(models.Model):

    ESPECIES = [
        ('PERRO', 'Perro'),
        ('GATO', 'Gato'),
        ('OTRA', 'Otra')      
    ]
    propietario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='mascotas')
    nombre = models.CharField(max_length=100)
    especie = models.CharField(max_length=10, choices=ESPECIES)
    raza = models.CharField(max_length=100)
    edad_anios = models.PositiveSmallIntegerField(default=1, verbose_name='Edad (años)')

    def __str__(self):
        return f"{self.nombre} ({self.get_especie_display()})"