from django.db import models
from django.utils import timezone

class TarjetaRFID(models.Model):
    codigo_uid = models.CharField(max_length=50, unique=True, verbose_name="Código de Tarjeta")
    nombre_usuario = models.CharField(max_length=100, verbose_name="Propietario")
    activa = models.BooleanField(default=True, verbose_name="¿Está activa?")
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre_usuario} - {self.codigo_uid}"

class RegistroAcceso(models.Model):
    codigo_leido = models.CharField(max_length=50)
    usuario = models.ForeignKey(TarjetaRFID, on_delete=models.SET_NULL, null=True, blank=True)
    fecha_hora = models.DateTimeField(default=timezone.now)
    acceso_concedido = models.BooleanField(default=False)

    def __str__(self):
        estado = "CONCEDIDO" if self.acceso_concedido else "DENEGADO"
        return f"{self.fecha_hora} | {self.codigo_leido} | {estado}"