from django.db import models
from django.conf import settings

from app_catalogo.models import Servicio
from app_usuarios.models import Mascota

class Cita(models.Model):
    ESTADOS = [
        ('SOLICITADA', 'Solicitada'),
        ('CONFIRMADA', 'Confirmada'),
        ('REALIZADA', 'Realizada'),
        ('CANCELADA', 'Cancelada'),
    ]

    cliente = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Citas')
    mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE)
    servicio = models.ForeignKey(Servicio, on_delete=models.PROTECT)
    fecha_hora = models.DateTimeField(verbose_name='Fecha y hora')
    estado = models.CharField(max_length=20, choices=ESTADOS, default='SOLICITADA')
    observaciones = models.TextField(max_length=200, blank=True)
    creada_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_hora']

    def __str__(self):
        return f"{self.servicio.nombre}-{self.mascota.nombre} ({self.fecha_hora:%d/%m/%Y %H:%M})"
    
