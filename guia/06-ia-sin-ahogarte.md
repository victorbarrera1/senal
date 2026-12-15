# 6. La IA sin ahogarte

> No necesitas saber todo lo que salió esta semana. Necesitas saber lo que cambia lo que vas a construir.

## El problema

Cada semana sale un modelo nuevo, un agente nuevo, un benchmark nuevo y diez hilos diciendo que todo cambió para siempre. Si intentas seguirlo todo, pasan dos cosas:

1. Pasas más tiempo leyendo sobre herramientas que usándolas.
2. Vives con la sensación permanente de ir atrasado, que es exactamente la sensación que te hace volver al feed.

No eres el único. El 40% de las personas en los países que mide el Reuters Institute dice que a veces o a menudo evita las noticias, y una de las razones que más crece es sentirse abrumado por la cantidad (Reuters Institute, 2025). Con la IA el volumen es todavía mayor.

La solución no es desconectarte. Es **cambiar de un modo de consumo continuo a un sistema con entrada, filtro y salida**.

## El sistema en una imagen

```
Fuentes elegidas  →  Ventana de señal (20 min/día)  →  Filtro de 4 preguntas
                                                              │
                     ┌────────────────────────────────────────┼──────────────┐
                     ▼                                        ▼              ▼
               Probar esta semana                     Guardar para        Soltar
               (radar de IA)                          la revisión         (la mayoría)
                     │
                     ▼
               Experimento de 30 min → nota de una línea → ¿lo adopto?
```

## 1. Entrada: pocas fuentes, elegidas

El feed elige por ti lo que más engancha. Una lista elegida por ti contiene lo que más te sirve. Son cosas distintas.

**La regla:** máximo cinco fuentes activas. Para agregar una, sacas otra.

Una base sugerida. Elige tres para empezar y verifica tú mismo si te sirven:

| Fuente | Qué te da | Ritmo |
|---|---|---|
| [Simon Willison](https://simonwillison.net/) | Pruebas prácticas de modelos y herramientas, con código y opinión honesta. | Varias veces por semana |
| [Import AI](https://jack-clark.net/) | Resumen semanal de investigación y política de IA. | Semanal |
| [Latent Space](https://www.latent.space/) | Ingeniería de IA: cómo se construyen productos de verdad. | Semanal |
| [Hugging Face Papers](https://huggingface.co/papers) | Artículos de investigación del día votados por la comunidad. Mira solo los títulos de arriba. | Diario |
| [Interconnects](https://www.interconnects.ai/) | Análisis de modelos abiertos y entrenamiento. | Semanal |
| [DotCSV](https://www.youtube.com/@DotCSV) | Divulgación de IA en español. | Semanal |
| Notas de versión de tus herramientas | Lo que de verdad cambia en lo que ya usas. | Cuando salen |

**La fuente más importante no está en la lista:** las notas de versión (changelogs) de las herramientas que usas todos los días. Un cambio en tu editor, tu framework o el modelo que usas en tu trabajo vale más que diez anuncios de cosas que nunca vas a tocar.

**Cómo leerlas sin feed:** usa un lector RSS o suscríbete por correo con un filtro que mande todo a una carpeta que solo abres en la ventana de señal. Nada de seguir cuentas en redes "para estar informado". Las redes mezclan la señal con todo lo demás a propósito.

## 2. La ventana de señal

Ya la viste en el capítulo 5. Aquí está el protocolo completo:

1. **20 minutos al día**, después de tu primer bloque de obra. Temporizador.
2. **Escaneas títulos**, no lees todo. Abre solo lo que pasa el filtro.
3. Para cada cosa que abres, aplica el filtro de 4 preguntas.
4. Lo que pasa el filtro va a tu [radar de IA](../plantillas/radar-ia.md). Lo demás se suelta.
5. Cuando suena el temporizador, se cierra. Lo que no alcanzaste, no era tan importante.

Una vez por semana, en la revisión semanal, tienes 30 minutos extra para leer con calma lo que guardaste.

## 3. El filtro de 4 preguntas

Antes de dedicarle más de un minuto a algo, pregúntate:

1. **¿Cambia lo que voy a construir o estudiar en los próximos 30 días?** Si no, es curiosidad. La curiosidad está bien, pero va a la revisión semanal, no al día.
2. **¿Puedo probarlo hoy en menos de 30 minutos?** Si sí, pruébalo en vez de leer sobre él. Una prueba de 30 minutos te enseña más que diez opiniones.
3. **¿Quién lo dice: alguien que lo usó o alguien que lo vende?** Un hilo viral de alguien que lanzó un curso ayer no es lo mismo que la nota de una persona que lo usó una semana en un proyecto real.
4. **¿Seguirá importando en 72 horas?** La mayoría de los "esto lo cambia todo" no pasan esta prueba.

**Tres o cuatro "sí":** al radar, para probar esta semana.
**Uno o dos "sí":** guardar para la revisión semanal.
**Ningún "sí":** soltar sin culpa.

## 4. La regla de las 72 horas

Para los lanzamientos grandes, espera tres días antes de formarte una opinión.

En las primeras horas después de un anuncio circulan demos elegidas a mano, cifras sin contexto y reacciones exageradas para ambos lados. A los tres días ya hay pruebas independientes, alguien encontró las limitaciones y las personas que lo probaron en serio ya escribieron. Perder tres días de "estar al tanto" no te cuesta nada. Formarte una opinión equivocada el primer día y defenderla después, sí.

La excepción: cambios en las herramientas que usas todos los días. Esos los revisas cuando salen.

## 5. Salida: probar, no leer

Estar al día no es saber qué salió. Es **saber qué puedes hacer ahora que antes no podías**. Eso solo se aprende usando.

Tu [radar de IA](../plantillas/radar-ia.md) es una lista corta con tres columnas: qué es, qué hipótesis tienes ("me debería ahorrar tiempo en X") y qué pasó cuando lo probaste.

**Una prueba por semana, como mínimo.** Treinta minutos. Al terminar, una línea:

- "Adoptar: me ahorra tiempo real en las pruebas."
- "Esperar: promete, pero falla en mi caso."
- "Descartar: era una demo bonita."

Al cabo de unos meses vas a tener algo que casi nadie tiene: **una opinión propia, basada en uso, sobre las herramientas de tu área**. Eso vale mucho más que haber leído todos los anuncios.

## 6. Mide, no sientas

Un dato para tomarte en serio esto de probar. En un estudio de 2025, desarrolladores con experiencia que trabajaban en sus propios proyectos tardaron un 19% **más** en terminar tareas cuando podían usar herramientas de IA de esa época. Lo notable fue que, al terminar, creían que la IA los había hecho un 20% más rápidos (METR, 2025). Un seguimiento con herramientas más nuevas sugiere que hoy probablemente sí aceleran, pero los mismos autores advierten que medirlo bien es difícil (METR, 2026).

La lección no es "la IA no sirve". Es que **tu sensación de productividad no es una medida**. Cuando pruebes algo, anota cuánto tardaste con y sin la herramienta en tareas parecidas. Es la única forma de saber.

## La semana de un buen aprendiz de IA

- **Lunes a viernes:** ventana de señal de 20 minutos, una línea en el radar si algo pasa el filtro.
- **Una vez:** prueba de 30 minutos de lo más prometedor del radar.
- **Domingo:** 30 minutos leyendo con calma lo guardado y decidiendo qué probar la semana siguiente.

Total: menos de tres horas a la semana. Vas a estar mejor informado que quien pasa diez horas en el feed, porque lo tuyo pasa por un filtro y termina en algo usado.

## Ejercicio de hoy

1. Elige tus tres fuentes iniciales y guárdalas en una carpeta de marcadores llamada "Señal".
2. Deja de seguir en redes las cuentas que seguías "para estar al día con la IA". Si alguna era muy buena, busca si tiene newsletter o blog.
3. Crea tu archivo de [radar de IA](../plantillas/radar-ia.md) y anota la primera cosa que quieres probar.

→ Sigue con [7. De atención a obra](07-de-atencion-a-obra.md)
