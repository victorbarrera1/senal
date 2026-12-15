# Cómo contribuir

Gracias por querer mejorar Señal. Esta guía vive de que sea **útil y correcta**, así que toda contribución pasa por esos dos filtros.

## Qué tipo de aportes buscamos

- **Correcciones de evidencia:** un dato mal citado, un estudio que no dice lo que la guía dice, o uno más nuevo que cambia la conclusión.
- **Claridad:** frases confusas, pasos que no se entienden, ejemplos mejores.
- **Fuentes de IA:** propuestas para la tabla del capítulo 6, con una razón concreta de por qué son señal y no ruido.
- **Plantillas nuevas** que sirvan a un caso real.
- **Traducciones**, empezando por inglés.

Lo que no entra: contenido promocional, enlaces de afiliados, consejos médicos o afirmaciones sin fuente.

## Estándar de evidencia

1. Toda afirmación con números o con "los estudios dicen" necesita una fuente en [guia/referencias.md](guia/referencias.md).
2. Prioridad: revisiones sistemáticas y metaanálisis, luego ensayos aleatorizados, luego estudios observacionales, y al final encuestas o reportes.
3. Si el estudio tiene una limitación importante (muestra pequeña, sin grupo control, baja adherencia), dilo en el texto.
4. Enlaza al DOI o a la fuente original, no a una nota de prensa sobre el estudio.

## Estilo de escritura

- Español neutro, tuteo.
- Frases cortas. Un párrafo, una idea.
- Primero la acción, después la explicación.
- Nada de jerga sin explicar ni anglicismos innecesarios.
- Cada capítulo termina con un **ejercicio de hoy**.

## Flujo de ramas

Usamos git flow:

- `main`: versiones publicadas. Cada versión tiene su tag (`v0.1.0`).
- `develop`: la próxima versión.
- `feature/<tema>`: una rama por cambio, creada desde `develop` y unida con `git merge --no-ff`.
- `release/<versión>`: preparación de una versión (CHANGELOG), unida a `main` y a `develop`.

Si contribuyes con un fork, abre tu pull request contra `develop`.

## Mensajes de commit

Formato `tipo(ámbito): descripción`, en español y en presente:

```
docs(reinicio): aclara la dosis suave del día 0
fix(referencias): corrige el DOI de Lally et al.
feat(plantillas): agrega plantilla de revisión mensual
ci(enlaces): ignora enlaces que bloquean bots
```

Tipos: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `ci`, `chore`. Un commit, un tema.

## Antes de abrir el pull request

- [ ] Construí el PDF sin errores: `python3 scripts/construir_pdf.py`.
- [ ] Las fuentes nuevas están en `guia/referencias.md`.
- [ ] Agregué una línea en la sección "Sin publicar" del `CHANGELOG.md`.

## Licencia de los aportes

Al contribuir aceptas que tu aporte se publique bajo la misma licencia del proyecto, [CC BY 4.0](LICENSE).
