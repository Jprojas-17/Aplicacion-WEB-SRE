from django.apps import AppConfig
import os

class ControlregistroConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'controlregistro'

    def ready(self):
        # Solo iniciamos el lector si es el proceso principal de runserver
        if os.environ.get('RUN_MAIN') == 'true':
            from .lector_serial import iniciar_hilo_serial
            iniciar_hilo_serial()