#!/usr/bin/env python3
"""Genera la vista previa animada del README: docs/vista-previa.gif.

Requisitos: Pillow (pip install pillow) y la fuente Inter instalada
(en Debian/Ubuntu: apt install fonts-inter).

Uso: python3 scripts/vista_previa.py
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
ANCHO, ALTO = 960, 480
FONDO = (20, 20, 20)
TINTA = (245, 242, 236)
GRIS = (150, 150, 150)
TENUE = (60, 60, 60)
ACENTO = (228, 87, 46)
CARPETAS_FUENTE = [
    Path("/usr/share/fonts/opentype/inter"),
    Path("/usr/share/fonts/truetype/inter"),
    Path.home() / ".local/share/fonts",
    Path("/Library/Fonts"),
]


def fuente(peso: str, tamano: int) -> ImageFont.FreeTypeFont:
    for carpeta in CARPETAS_FUENTE:
        for extension in ("otf", "ttf"):
            ruta = carpeta / f"Inter-{peso}.{extension}"
            if ruta.exists():
                return ImageFont.truetype(str(ruta), tamano)
    sys.exit("No encontré la fuente Inter. Instálala (fonts-inter) y vuelve a intentar.")


F = {
    "titulo": fuente("Black", 96),
    "h1": fuente("Bold", 40),
    "h2": fuente("SemiBold", 24),
    "texto": fuente("Regular", 22),
    "chico": fuente("Medium", 16),
    "cifra": fuente("Black", 56),
}


def lienzo() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    imagen = Image.new("RGB", (ANCHO, ALTO), FONDO)
    return imagen, ImageDraw.Draw(imagen)


def marco(dibujo: ImageDraw.ImageDraw, seccion: str, numero: int, total: int) -> None:
    dibujo.text((48, 36), "SEÑAL", font=F["chico"], fill=ACENTO)
    dibujo.text((120, 36), seccion.upper(), font=F["chico"], fill=GRIS)
    for i in range(total):
        x = ANCHO - 48 - (total - i) * 18
        dibujo.ellipse((x, 40, x + 8, 48), fill=ACENTO if i == numero else TENUE)


def portada() -> list[tuple[Image.Image, int]]:
    cuadros = []
    for paso in range(8):
        imagen, d = lienzo()
        d.text((64, 120), "Señal", font=F["titulo"], fill=TINTA)
        largo = int(220 * min(1, (paso + 1) / 5))
        d.rectangle((68, 238, 68 + largo, 246), fill=ACENTO)
        if paso >= 4:
            d.text((68, 280), "Cómo tener éxito en la era de la IA", font=F["h2"], fill=TINTA)
            d.text((68, 316), "sin perder tu atención en el ruido.", font=F["h2"], fill=GRIS)
        if paso >= 6:
            d.text((68, 400), "Guía práctica · respaldada por estudios · con plantillas",
                   font=F["chico"], fill=GRIS)
        cuadros.append((imagen, 140 if paso < 7 else 1600))
    return cuadros


def evidencia(n: int, total: int) -> list[tuple[Image.Image, int]]:
    datos = [
        ("−57%", "aperturas de apps con una pausa\nde segundos antes de abrirlas"),
        ("91%", "mejoró en al menos una medida tras\n2 semanas sin internet móvil"),
        ("−17%", "en el examen tras practicar con\nun chat de IA sin restricciones"),
    ]
    cuadros = []
    for visibles in range(1, len(datos) + 1):
        imagen, d = lienzo()
        marco(d, "Lo que dice la evidencia", n, total)
        d.text((48, 96), "No es fuerza de voluntad.", font=F["h1"], fill=TINTA)
        d.text((48, 146), "Es diseño.", font=F["h1"], fill=ACENTO)
        for i, (cifra, texto) in enumerate(datos[:visibles]):
            x = 48 + i * 300
            d.text((x, 250), cifra, font=F["cifra"], fill=TINTA)
            d.multiline_text((x, 330), texto, font=F["chico"], fill=GRIS, spacing=6)
        cuadros.append((imagen, 900 if visibles < len(datos) else 2200))
    return cuadros


def reinicio(n: int, total: int) -> list[tuple[Image.Image, int]]:
    dias = [
        ("0", "Preparar"), ("1", "Cortar"), ("2", "Cortar"), ("3", "Aguantar"),
        ("4", "Aguantar"), ("5", "Construir"), ("6", "Construir"), ("7", "Decidir"),
    ]
    cuadros = []
    for hecho in range(len(dias) + 1):
        imagen, d = lienzo()
        marco(d, "Capítulo 3", n, total)
        d.text((48, 96), "El reinicio de 7 días", font=F["h1"], fill=TINTA)
        d.text((48, 150), "Cortar señales · fricción · reemplazos · sueño · movimiento",
               font=F["texto"], fill=GRIS)
        for i, (dia, nombre) in enumerate(dias):
            x = 48 + i * 108
            lleno = i < hecho
            d.rounded_rectangle((x, 240, x + 96, 336), radius=14,
                                fill=ACENTO if lleno else FONDO, outline=ACENTO if lleno else TENUE,
                                width=2)
            d.text((x + 48, 288), dia, font=F["h1"], fill=FONDO if lleno else GRIS, anchor="mm")
            d.text((x + 48, 360), nombre, font=F["chico"], fill=TINTA if lleno else GRIS, anchor="mm")
        cuadros.append((imagen, 260 if hecho < len(dias) else 2000))
    return cuadros


def dia(n: int, total: int) -> list[tuple[Image.Image, int]]:
    bloques = [
        ("Arranque", 0.5, TENUE), ("Obra 1", 1.5, ACENTO), ("Señal", 0.35, (200, 200, 200)),
        ("Clases y urgente", 3.0, TENUE), ("Obra 2", 1.5, ACENTO), ("Moverse", 0.5, (120, 170, 140)),
        ("Cierre", 0.2, (200, 200, 200)), ("Bajada", 1.0, TENUE),
    ]
    escala = (ANCHO - 96) / sum(b[1] for b in bloques)
    cuadros = []
    for visibles in range(1, len(bloques) + 1):
        imagen, d = lienzo()
        marco(d, "Capítulo 5", n, total)
        d.text((48, 96), "Primero crear. Después consumir.", font=F["h1"], fill=TINTA)
        d.text((48, 150), "Un bloque de obra de 90 minutos al día son más de 500 horas al año.",
               font=F["texto"], fill=GRIS)
        x = 48
        for i, (nombre, horas, color) in enumerate(bloques[:visibles]):
            ancho = horas * escala
            d.rectangle((x, 250, x + ancho - 4, 320), fill=color)
            if ancho > 60:
                d.text((x + 8, 336), nombre, font=F["chico"], fill=TINTA)
            elif i % 2 == 0:
                d.text((x, 370), nombre, font=F["chico"], fill=GRIS)
            else:
                d.text((x, 336), nombre, font=F["chico"], fill=GRIS)
            x += ancho
        cuadros.append((imagen, 220 if visibles < len(bloques) else 2000))
    return cuadros


def filtro(n: int, total: int) -> list[tuple[Image.Image, int]]:
    preguntas = [
        "¿Cambia lo que construyo en los próximos 30 días?",
        "¿Puedo probarlo hoy en menos de 30 minutos?",
        "¿Lo dice alguien que lo usó o alguien que lo vende?",
        "¿Seguirá importando en 72 horas?",
    ]
    cuadros = []
    for visibles in range(1, len(preguntas) + 2):
        imagen, d = lienzo()
        marco(d, "Capítulo 6", n, total)
        d.text((48, 96), "La IA en 20 minutos al día", font=F["h1"], fill=TINTA)
        for i, pregunta in enumerate(preguntas[:visibles]):
            y = 180 + i * 52
            d.rounded_rectangle((48, y, 80, y + 32), radius=6, outline=ACENTO, width=2)
            d.text((64, y + 16), str(i + 1), font=F["chico"], fill=ACENTO, anchor="mm")
            d.text((100, y + 2), pregunta, font=F["texto"], fill=TINTA)
        if visibles > len(preguntas):
            d.text((48, 410), "3–4 sí: probar   ·   1–2 sí: guardar   ·   0: soltar sin culpa",
                   font=F["h2"], fill=ACENTO)
        cuadros.append((imagen, 700 if visibles <= len(preguntas) else 2400))
    return cuadros


def cierre(n: int, total: int) -> list[tuple[Image.Image, int]]:
    imagen, d = lienzo()
    marco(d, "Empieza hoy", n, total)
    d.text((48, 110), "No la leas.", font=F["h1"], fill=GRIS)
    d.text((48, 160), "Úsala.", font=F["titulo"], fill=TINTA)
    d.rectangle((52, 278, 272, 286), fill=ACENTO)
    lineas = [
        "10 capítulos cortos  ·  7 plantillas  ·  PDF para imprimir",
        "Empieza por guia/00-empieza-aqui.md",
    ]
    for i, linea in enumerate(lineas):
        d.text((52, 320 + i * 40), linea, font=F["texto"], fill=TINTA if i == 0 else GRIS)
    return [(imagen, 3200)]


def main() -> int:
    total = 5
    cuadros = portada()
    cuadros += evidencia(0, total)
    cuadros += reinicio(1, total)
    cuadros += dia(2, total)
    cuadros += filtro(3, total)
    cuadros += cierre(4, total)
    imagenes = [c[0].quantize(colors=32, method=Image.Quantize.MEDIANCUT) for c in cuadros]
    salida = RAIZ / "docs" / "vista-previa.gif"
    salida.parent.mkdir(exist_ok=True)
    imagenes[0].save(salida, save_all=True, append_images=imagenes[1:],
                     duration=[c[1] for c in cuadros], loop=0, optimize=True)
    print(f"GIF listo: {salida.relative_to(RAIZ)} ({len(cuadros)} cuadros)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
