<p align="center">
  <img src="docs/vista-previa.gif" alt="Vista previa de Señal: el reinicio de 7 días, el día tipo y el filtro de 4 preguntas para la IA" width="820">
</p>

<h1 align="center">Señal</h1>

<p align="center">
  <strong>Cómo tener éxito en la era de la IA sin perder tu atención en el ruido.</strong><br>
  Una guía práctica para salir del doomscrolling, reiniciar tus hábitos, estar al día con la IA en 20 minutos al día y convertir atención en obra terminada.
</p>

<p align="center">
  <a href="guia/00-empieza-aqui.md">Empieza aquí</a> ·
  <a href="plantillas/">Plantillas</a> ·
  <a href="guia/referencias.md">Referencias</a> ·
  <a href="#pdf-para-imprimir">PDF</a>
</p>

<p align="center">
  <a href="https://creativecommons.org/licenses/by/4.0/deed.es"><img alt="Licencia CC BY 4.0" src="https://img.shields.io/badge/licencia-CC%20BY%204.0-e4572e"></a>
  <img alt="Idioma: español" src="https://img.shields.io/badge/idioma-espa%C3%B1ol-141414">
</p>

---

## La idea en tres frases

Cuando producir cuesta casi nada, lo escaso es decidir qué vale la pena producir. Eso se decide con **atención sostenida**, justo la capacidad que el scroll infinito te está quitando. Esta guía no te pide fuerza de voluntad: te da un sistema para **diseñar tu entorno, recuperar horas y convertirlas en cosas terminadas**.

## Empieza hoy (15 minutos)

1. Lee [0. Empieza aquí](guia/00-empieza-aqui.md) y anota tus tres números en la [auditoría de atención](plantillas/auditoria-de-atencion.md).
2. Desactiva todas las notificaciones que no vengan de personas reales.
3. Deja el cargador del teléfono fuera de tu pieza esta noche.

Mañana haces el **día 0** del [reinicio de 7 días](guia/03-reinicio-de-7-dias.md).

## Qué hay dentro

| # | Capítulo | Lo que te llevas |
|---|---|---|
| 0 | [Empieza aquí](guia/00-empieza-aqui.md) | Cómo usar la guía y tu punto de partida en números |
| 1 | [La tesis](guia/01-la-tesis.md) | Por qué la atención es lo escaso en la era de la IA |
| 2 | [Cómo te atrapan](guia/02-como-te-atrapan.md) | La mecánica del scroll y lo que es mentira sobre la dopamina |
| 3 | [El reinicio de 7 días](guia/03-reinicio-de-7-dias.md) | Un protocolo día a día para cortar el ciclo |
| 4 | [Diseña tu entorno](guia/04-disena-tu-entorno.md) | Teléfono, computador y espacios a tu favor |
| 5 | [El día](guia/05-el-dia.md) | Bloques de obra, ventana de señal, cierre y bajada |
| 6 | [La IA sin ahogarte](guia/06-ia-sin-ahogarte.md) | Fuentes, filtro de 4 preguntas, regla de 72 horas y radar |
| 7 | [De atención a obra](guia/07-de-atencion-a-obra.md) | Proyectos de 7 días y cómo usar la IA sin que piense por ti |
| 8 | [La revisión semanal](guia/08-la-revision-semanal.md) | 30 minutos que mantienen todo funcionando |
| 9 | [Cuando recaes](guia/09-cuando-recaes.md) | Protocolo de vuelta y cuándo pedir ayuda |

**Plantillas** para copiar o imprimir: [auditoría](plantillas/auditoria-de-atencion.md), [checklist del reinicio](plantillas/reinicio-7-dias.md), [planes si-entonces](plantillas/planes-si-entonces.md), [plantilla del día](plantillas/dia.md), [radar de IA](plantillas/radar-ia.md), [revisión semanal](plantillas/revision-semanal.md) y [registro de envíos](plantillas/registro-de-envios.md).

## Por qué confiar en esta guía

- **Cada dato tiene fuente.** Más de 25 estudios y reportes, listados en [referencias](guia/referencias.md).
- **Dice cuándo la evidencia es débil.** El "detox de dopamina", la luz azul y "la mera presencia del teléfono te hace más tonto" están revisados con honestidad, no repetidos.
- **Está hecha para usarse.** Cada capítulo termina con un ejercicio de hoy, no con una reflexión.

## PDF para imprimir

La guía completa y las plantillas en un PDF de unas 35 páginas.

- **Descargarlo:** en la sección *Releases* del repositorio, o en los artefactos de la última ejecución del flujo **PDF** en *Actions*.
- **Construirlo tú:** necesitas [pandoc](https://pandoc.org/installing.html) 3.1 o superior y Python 3.10 o superior.

```bash
python3 -m venv .venv && . .venv/bin/activate   # en Windows: .venv\Scripts\activate
pip install typst
python3 scripts/construir_pdf.py   # crea dist/senal.pdf
```

El entorno virtual evita el error `externally-managed-environment` que da `pip` en Ubuntu, Debian y el Python de Homebrew.

Para regenerar la vista previa animada: `pip install pillow` y `python3 scripts/vista_previa.py` (usa la fuente Inter).

## Aviso

Esta es una guía de hábitos, no un consejo médico ni psicológico. Si el uso del teléfono está tapando algo más grande, el [capítulo 9](guia/09-cuando-recaes.md) dice dónde pedir ayuda. En Chile, ante una crisis, la línea de prevención del suicidio es **\*4141**.

## Contribuir

Correcciones de evidencia, mejores fuentes de IA, traducciones y plantillas nuevas son bienvenidas. Lee [CONTRIBUTING](CONTRIBUTING.md) antes de abrir un pull request.

## Licencia

Texto y plantillas bajo [Creative Commons Atribución 4.0 Internacional](LICENSE). Puedes copiar, adaptar y compartir, incluso con fines comerciales, citando a **Víctor Barrera** y enlazando a este repositorio.
