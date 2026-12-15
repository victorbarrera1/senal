// Plantilla del PDF imprimible de Señal.
// scripts/construir_pdf.py genera el cuerpo con pandoc y lo pega en la última línea.

#let tinta = rgb("#141414")
#let acento = rgb("#e4572e")
#let gris = rgb("#6b6b6b")
#let fondo-cita = rgb("#f4f1ec")

#set document(title: "Señal", author: "Víctor Barrera")
#set text(lang: "es", font: ("Libertinus Serif", "New Computer Modern"), size: 10.5pt, fill: tinta)
#set par(justify: true, leading: 0.68em)
#set page(
  paper: "a4",
  margin: (x: 2.2cm, top: 2.2cm, bottom: 2.4cm),
  footer: context {
    let n = counter(page).get().first()
    if n > 1 [
      #set text(font: ("Inter", "New Computer Modern"), size: 8pt, fill: gris)
      Señal #h(1fr) #n
    ]
  },
)

#show heading: set text(font: ("Inter", "New Computer Modern"), weight: "bold")
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  v(1.2cm)
  block(text(size: 22pt, it.body))
  v(-0.3cm)
  line(length: 2.5cm, stroke: 2.5pt + acento)
  v(0.4cm)
}
#show heading.where(level: 2): set text(size: 14pt)
#show heading.where(level: 3): set text(size: 11.5pt)
#show link: it => text(fill: acento, it)
#show raw.where(block: true): it => block(
  width: 100%, fill: fondo-cita, inset: 10pt, radius: 4pt,
  text(font: ("DejaVu Sans Mono",), size: 8.5pt, it),
)
#set table(stroke: 0.5pt + rgb("#cfcfcf"))
#show table: set text(size: 9pt)
#show table: set par(justify: false)

// Funciones que usa la salida typst de pandoc.
#let blockquote(body) = block(
  width: 100%, inset: (left: 12pt, y: 6pt), stroke: (left: 3pt + acento),
  text(style: "italic", size: 11.5pt, body),
)
#let horizontalrule = align(center, line(length: 40%, stroke: 0.5pt + gris))

// Portada
#page(margin: 2.5cm, footer: none)[
  #v(5cm)
  #text(font: ("Inter", "New Computer Modern"), size: 54pt, weight: "black")[Señal]
  #v(-0.6cm)
  #line(length: 4cm, stroke: 4pt + acento)
  #v(0.6cm)
  #text(font: ("Inter", "New Computer Modern"), size: 17pt)[
    Cómo tener éxito en la era de la IA\
    sin perder tu atención en el ruido
  ]
  #v(1fr)
  #text(size: 10pt, fill: gris)[
    Una guía práctica para salir del doomscrolling, reiniciar tus hábitos,\
    estar al día con la IA en 20 minutos y convertir atención en obra terminada.
  ]
  #v(0.6cm)
  #text(font: ("Inter", "New Computer Modern"), size: 9pt, fill: gris)[
    Víctor Barrera · versión VERSION · CC BY 4.0
  ]
]

#outline(title: [Contenido], depth: 1, indent: auto)

#include "cuerpo.typ"
