# Retransmisión de pantalla de PC a navegador (PS4, móvil, etc.)

Este proyecto permite retransmitir la pantalla de tu PC a cualquier dispositivo conectado a la misma red local (por ejemplo, el navegador de una PS4, un móvil o una tablet) usando Python y Flask.

## Características
- Retransmisión en tiempo real de la pantalla de tu PC vía web.
- No requiere hosting externo, solo estar en la misma red local.
- Acceso desde cualquier navegador moderno.

## Requisitos
- Python 3.7 o superior
- Instalar los siguientes paquetes:
  - flask
  - opencv-python
  - numpy
  - mss

Puedes instalar los paquetes ejecutando:

```
pip install flask opencv-python numpy mss
```

## Uso
1. Ejecuta el script principal:
   ```
   python Retransmision.py
   ```
2. Desde el navegador de tu PS4, móvil o cualquier dispositivo en la misma red, accede a:
   ```
   http://IP_DE_TU_PC:5000
   ```
   (Reemplaza `IP_DE_TU_PC` por la dirección IPv4 de tu PC, que puedes ver con `ipconfig` en Windows)

## Notas
- El programa solo transmite video (no audio).
- Si no puedes acceder desde otro dispositivo, revisa el firewall de Windows y permite el puerto 5000.
- Para detener la retransmisión, cierra la ventana del terminal donde ejecutaste el script.

## Licencia
MIT
