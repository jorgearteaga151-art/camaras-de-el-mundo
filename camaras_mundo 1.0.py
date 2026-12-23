# Muestra una cámara web pública al azar, dibujada a color en la consola.
# Usa cámaras de calles/carreteras que sus dueños hicieron públicas a propósito
# (ciudades, turismo, tránsito) a través de la Webcams API de Windy.
# Necesitás una clave gratis: https://api.windy.com/keys
import random
import sys
import requests
from PIL import Image
import io
import colorama

colorama.init()  # activa los colores en el CMD de Windows

import os
CLAVE = os.environ.get("WINDY_API_KEY")  # buscá primero una variable de entorno con tu clave

# ANCHO_MAXIMO limita cuántos "pixeles" por fila se usan como mucho.
# Con 90 entra bien en una ventana de CMD normal, sin tocar su configuración.
# La foto en sí mide hasta unos 400 pixeles de ancho: si agrandás la ventana
# del CMD y achicás la letra (clic derecho en la barra de título →
# Propiedades), podés subir este número hasta 400 para ver el máximo detalle.
ANCHO_MAXIMO = 90


def imagen_a_color(datos_imagen):
    imagen = Image.open(io.BytesIO(datos_imagen)).convert("RGB")
    ancho = min(imagen.width, ANCHO_MAXIMO)  # nunca pedimos más detalle del que la foto realmente tiene
    # Cada carácter va a mostrar 2 pixeles (uno arriba, uno abajo), así que pedimos el doble de alto
    alto = int(imagen.height * (ancho / imagen.width)) * 2
    if alto % 2:
        alto += 1
    imagen = imagen.resize((ancho, alto))
    pixeles = list(imagen.getdata())

    filas = []
    for y in range(0, alto, 2):
        fila = ""
        for x in range(ancho):
            r1, g1, b1 = pixeles[y * ancho + x]  # pixel de arriba
            r2, g2, b2 = pixeles[(y + 1) * ancho + x]  # pixel de abajo
            # ▀ pintado con color de texto (arriba) y de fondo (abajo) = 2 pixeles en 1 carácter
            fila += f"\x1b[38;2;{r1};{g1};{b1}m\x1b[48;2;{r2};{g2};{b2}m▀"
        filas.append(fila + "\x1b[0m")
    return "\n".join(filas)


def camara_al_azar():
    respuesta = requests.get(
        "https://api.windy.com/webcams/api/v3/webcams",
        headers={"x-windy-api-key": CLAVE},
        params={
            "categories": "traffic",
            "limit": 50,
            "offset": random.randint(0, 900),
            "include": "images,location",
        },
        timeout=15,
    )
    respuesta.raise_for_status()
    # Algunas cámaras no traen imagen en la respuesta; nos quedamos solo con las que sí
    camaras = [c for c in respuesta.json().get("webcams", []) if c.get("images", {}).get("current", {}).get("preview")]
    if not camaras:
        return None
    return random.choice(camaras)


print("=== Cámaras públicas al azar ===")
if not CLAVE:
    CLAVE = input("Pegá tu clave gratis de api.windy.com/keys: ").strip()
if not CLAVE:
    print("Sin clave no puedo seguir. Conseguila gratis en api.windy.com/keys.")
    sys.exit()

while True:
    entrada = input("\nEnter para ver una cámara (o 'salir'): ").strip().lower()
    if entrada == "salir":
        break
    try:
        camara = camara_al_azar()
        if camara is None:
            print("No encontré ninguna cámara, probá de nuevo.")
            continue
        ubicacion = camara.get("location", {})
        ciudad = ubicacion.get("city", "ciudad desconocida")
        pais = ubicacion.get("country", "país desconocido")
        print(f"\n{camara['title']} — {ciudad}, {pais}")
        url_imagen = camara["images"]["current"]["preview"]
        datos = requests.get(url_imagen, timeout=15).content
        print(imagen_a_color(datos))
    except requests.exceptions.RequestException as error:
        print("No se pudo conectar:", error)
