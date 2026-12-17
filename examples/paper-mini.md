# Análisis descriptivo de un conjunto ilustrativo de aprendizaje asistido

<!-- figura:inicio -->
![Mapa de la página: Análisis descriptivo de un conjunto ilustrativo de aprendizaje asistido](../assets/diagramas/paginas/examples--paper-mini.svg)
<!-- figura:fin -->

**Estado:** ejemplo didáctico, no publicación ni estudio con participantes.

## Pregunta
¿Cómo se calculan brechas de autonomía y retención en un dataset sintético?

## Método
Se emplea el conjunto inventado de nueve filas `datasets/synthetic_learning.csv`. Los tres grupos tienen tres registros. El script `python run.py report datasets/synthetic_learning.csv` calcula medias descriptivas sin inferencia causal.

## Resultados
La brecha asistido-autónomo del grupo de IA directa es 23,67 puntos; el grupo sin IA tiene brecha de 0 porque ambas columnas fueron definidas iguales. Estos son cálculos de valores construidos, no mediciones empíricas.

## Discusión
El ejemplo muestra cómo calcular brechas, no demuestra que el uso de IA reduzca autonomía o mejore retención. Para estudiar esa pregunta se necesitarían instrumentos comparables, revisión ética pertinente y diseño adecuado.

## Transparencia
Datos sintéticos. Reproducibilidad local con Python. Ejemplo de redacción asistida por IA; requiere revisión humana antes de cualquier uso como manuscrito real.

## Recorrido comprobado, paso a paso
Esta sección muestra de dónde sale cada cifra del ejemplo. Todos los valores proceden del dataset sintético.

1. Selecciona las tres filas de `ia_directa` y calcula la diferencia entre `assisted` y `autonomous` en cada una.

| Fila | assisted | autonomous | retention30 | brecha (assisted − autonomous) | pérdida (autonomous − retention30) |
|---|---:|---:|---:|---:|---:|
| S04 | 95 | 70 | 62 | 25 | 8 |
| S05 | 94 | 73 | 65 | 21 | 8 |
| S06 | 91 | 66 | 61 | 25 | 5 |

2. Promedia la brecha: (25 + 21 + 25) / 3 = 71 / 3 = 23,67 con dos decimales. Coincide con la cifra de Resultados.
3. Promedia la pérdida a 30 días: (8 + 8 + 5) / 3 = 7,00.
4. Contrasta con la salida del comando, donde la brecha aparece como `gap` y la pérdida como `loss`.
5. Repite con los otros dos grupos. El resumen completo que produce el comando es:

| Grupo | n | pre | assisted | autonomous | retention30 | gap | gain | loss |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `ia_directa` | 3 | 46,00 | 93,33 | 69,67 | 62,67 | 23,67 | 23,67 | 7,00 |
| `ia_socratica` | 3 | 45,67 | 87,33 | 82,00 | 78,67 | 5,33 | 36,33 | 3,33 |
| `sin_ia` | 3 | 45,00 | 81,00 | 81,00 | 78,00 | 0,00 | 36,00 | 3,00 |

Aquí `gain` es `autonomous − pre`. En `ia_directa`, `gap` y `gain` valen ambos 23,67 por coincidencia de los valores inventados: son magnitudes distintas.

## Cómo pasaría de ejemplo a manuscrito
Si quisieras escribir un trabajo real sobre esta pregunta, faltaría como mínimo:

- una revisión bibliográfica con fuentes abiertas, que aquí no existe;
- un protocolo anterior a los datos, con asignación, instrumento equivalente y plan de análisis;
- la revisión ética que corresponda por trabajar con personas;
- una justificación del tamaño muestral e incertidumbre junto a cada estimación;
- manejo de diferencias en horas de práctica: en este dataset las medias ficticias son 8,00, 9,33 y 12,00 horas, de modo que modalidad y tiempo estarían confundidos.

## Frases que sí y frases que no

| El ejemplo permite escribir | El ejemplo no permite escribir |
|---|---|
| "En estas filas sintéticas, la brecha media de `ia_directa` es 23,67 puntos" | "La IA directa reduce la autonomía" |
| "El comando reproduce el cálculo manual" | "El método fue validado" |
| "La pérdida media construida es menor en `sin_ia` que en `ia_directa`" | "Estudiar sin IA mejora la retención" |
| "n = 3 filas inventadas por grupo" | "Participaron nueve estudiantes" |

## Errores frecuentes
- **Llamar participantes a las filas.** La columna se llama `participant`, pero no hubo ninguno.
- **Interpretar `sd_autonomous` como precisión de un efecto.** Es la desviación estándar muestral de tres valores inventados.
- **Comparar `gap` de `sin_ia` con los otros grupos como hallazgo.** Vale 0 por definición.
- **Copiar cifras al texto y no volver a correr el comando** después de cambiar el CSV.
- **Borrar el rótulo de ejemplo didáctico** al reutilizar la estructura para otro documento.
