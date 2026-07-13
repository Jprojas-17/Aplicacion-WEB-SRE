import serial
import time
import threading
from django.utils import timezone

def iniciar_lector():
    # Importamos los modelos AQUÍ ADENTRO para evitar errores de carga de Django
    from controlregistro.models import TarjetaRFID, RegistroAcceso 
    
    # IMPORTANTE: Cambia esto por el puerto de tu Mac M1 (ej. '/dev/cu.usbmodem14101')
    PUERTO_SERIAL = '/dev/cu.usbmodem11401' 
    BAUD_RATE = 9600

    try:
        arduino = serial.Serial(PUERTO_SERIAL, BAUD_RATE, timeout=1)
        print(f"Hilo Serial: Conectado al Arduino en {PUERTO_SERIAL}")
        time.sleep(2) 
        
        while True:
            if arduino.in_waiting > 0:
                linea = arduino.readline().decode('utf-8').strip()
                
                if linea.startswith("TAG:"):
                    codigo_uid = linea.split(":")[1].strip()
                    tarjeta = TarjetaRFID.objects.filter(codigo_uid=codigo_uid, activa=True).first()
                    
                    if tarjeta:
                        arduino.write(b"OPEN\n")
                        RegistroAcceso.objects.create(codigo_leido=codigo_uid, usuario=tarjeta, acceso_concedido=True)
                    else:
                        arduino.write(b"DENY\n")
                        RegistroAcceso.objects.create(codigo_leido=codigo_uid, usuario=None, acceso_concedido=False)
    except serial.SerialException as e:
        print(f"Error de conexión serial: {e}")

def iniciar_hilo_serial():
    # Creamos un hilo cierre para que se cierre automáticamente al detener runserver
    hilo = threading.Thread(target=iniciar_lector, daemon=True)
    hilo.start()