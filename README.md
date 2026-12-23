# Cámaras del mundo (CMD)

Muestra, dibujada con color dentro de la consola, una cámara pública al azar
tomada de calles y carreteras del mundo (vía la Webcams API de Windy).

## Cómo usarlo

1. Instalá Python (marcá "Add Python to PATH" al instalar).
2. Instalá las librerías necesarias:
   ```
   pip install requests pillow colorama
   ```
3. Conseguí una clave gratis en <https://api.windy.com/keys> (elegí "Webcams API",
   dejá el campo de dominio vacío).
4. Ejecutá el programa:
   ```
   python camaras_mundo.py
   ```
5. Pegá tu clave cuando la pida, y presioná Enter para ver una cámara. Escribí
   `salir` para terminar.

## Notas

- Solo usa cámaras públicas (de ciudades, tránsito o turismo), nunca cámaras
  privadas.
- La imagen viene en baja resolución porque el plan gratis de Windy la limita;
  por eso se ve "pixelada".
- Si el dibujo no entra bien en tu pantalla, cambiá el número `ANCHO_MAXIMO`
  dentro del archivo.
