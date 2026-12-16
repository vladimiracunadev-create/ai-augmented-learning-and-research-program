<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C04 · Limpieza y documentación de datos](B07C04-limpieza-y-documentacion-de-datos.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B07C06 · Control de versiones para investigación →](B07C06-control-de-versiones-para-investigacion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B07C05 — Visualización honesta

Bloque: Laboratorios · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Elegir y auditar gráficos que no induzcan a error.

## Concepto y glosario
Un gráfico codifica valores en propiedades visuales: posición, longitud, área, color. Es honesto cuando lo que una persona lee de esas propiedades corresponde a lo que los datos sostienen, incluida su incertidumbre.

**En palabras sencillas:** si tapas los números y solo miras el dibujo, la historia que te cuentes debería ser la misma que contarías mirando la tabla.

![Los mismos promedios 82 y 86 dibujados con eje desde 80 y con eje desde cero](../../assets/diagramas/clases/B07C05.svg)

## Caso de apertura

Una coordinación presenta los resultados de un piloto. En la diapositiva hay dos barras: «sin tutor» y «con tutor de IA». La segunda es tres veces más alta que la primera. La sala aprueba comprar licencias. Al salir, alguien mira el eje vertical: empieza en 80. Los promedios eran 82 y 86.

Nadie falsificó nada. Los dos números son correctos y el programa de presentaciones eligió el eje automáticamente. Quien preparó la diapositiva tiene ahora una decisión incómoda, porque la compra ya se aprobó con su gráfico: callar, puesto que «los datos están bien», o pedir que se revise una decisión tomada sobre una impresión que su figura produjo. Esta clase trata de cómo no llegar a ese momento y de cómo auditar la figura de otro antes de decidir con ella.

## Conceptos clave en detalle

**Codificación visual.** Regla que asigna valores de una variable a una propiedad gráfica. *Definición operacional:* puedes completar la frase «la ___ de cada marca representa ___». *Contraejemplo:* los colores de unas barras que no representan ninguna variable son decoración; si parecen significar algo, confunden.

**Línea de base.** Valor desde el cual se mide una longitud. *Definición operacional:* en un gráfico de barras debe ser cero, porque el lector compara largos. *Contraejemplo:* un gráfico de puntos o de líneas codifica posición y puede no partir de cero sin engañar, siempre que la escala esté visible.

**Razón de exageración.** Cociente entre la proporción que muestra el dibujo y la proporción que hay en los datos. *Definición operacional:* se divide la razón entre tamaños dibujados por la razón entre valores; 1 indica correspondencia. *Contraejemplo:* no tiene sentido aplicarla a una escala sin cero natural, como la temperatura en grados Celsius.

**Incertidumbre representada.** Elemento que muestra variabilidad o precisión. *Definición operacional:* la figura o su pie dicen qué es (puntos individuales, desviación estándar, error estándar, intervalo) y con qué n. *Contraejemplo:* una barra de error sin leyenda; el lector no sabe qué está mirando.

## Desarrollo

### Empezar por la pregunta

La elección del gráfico se deduce de la comparación que el lector debe poder hacer.

| Pregunta | Primera opción | Riesgo típico |
|---|---|---|
| ¿Cuánto mide cada categoría? | Barras desde cero, ordenadas | Eje truncado |
| ¿En qué difieren dos grupos pequeños? | Puntos individuales con la media marcada | Barras de medias que ocultan los casos |
| ¿Cómo cambió en el tiempo? | Línea con escala temporal proporcional | Fechas desiguales dibujadas equidistantes |
| ¿Cómo se relacionan dos variables? | Dispersión | Recta de ajuste que sugiere una relación lineal inexistente |
| ¿Qué parte del total? | Barras de porcentaje con denominador | Sectores numerosos o en tres dimensiones |

Con menos de unas decenas de observaciones por grupo, muestra las observaciones. Weissgerber et al. (2015) argumentan precisamente que distribuciones muy distintas pueden producir el mismo gráfico de barras de medias, y recomiendan gráficos que exhiban los datos individuales.

### No todas las propiedades se leen igual

Cleveland y McGill (1984) estudiaron con experimentos la precisión con que las personas extraen valores de distintas codificaciones. En su ordenamiento, juzgar posiciones sobre una escala común es más preciso que juzgar longitudes, y estas más que ángulos; áreas, volúmenes e intensidades de color quedan más abajo. De ahí sale una regla de diseño: la comparación que importa se codifica con posición. El color se reserva para identificar grupos o para magnitudes aproximadas, y nunca debe ser el único portador de la información, porque parte de tus lectores no distingue ciertos colores y otros imprimirán en gris.

### Seis mecanismos de engaño

```mermaid
flowchart TD
    A[Figura que impresiona] --> B{¿Eje de barras desde cero?}
    B -- No --> X[Exageración por truncamiento]
    B -- Sí --> C{¿Rango temporal elegido?}
    C -- Solo el tramo favorable --> Y[Selección de ventana]
    C -- Completo --> D{¿Dos ejes verticales?}
    D -- Sí --> Z[Correlación fabricada por escalado]
    D -- No --> E{¿Se ven n y denominador?}
    E -- No --> W[Porcentaje sin base]
    E -- Sí --> F{¿El área crece con el cuadrado?}
    F -- Sí --> V[Iconos escalados en ancho y alto]
    F -- No --> G[Revisar incertidumbre y pie]
```

Cada mecanismo admite una versión involuntaria. Por eso auditar una figura no equivale a acusar a su autor: se describe qué lectura induce y qué versión la evitaría.

### El pie es parte del gráfico

Una figura circula sin su texto: se copia a una diapositiva, se reenvía en una captura. El pie mínimo contiene qué se mide y en qué unidad, n, qué representan las marcas de incertidumbre, el origen y la fecha de los datos y, si son sintéticos, que lo son. Añade texto alternativo que diga la conclusión y los valores principales: «dos barras» no le sirve a quien usa un lector de pantalla.

## Ejemplo trabajado paso a paso

Auditemos la diapositiva del caso. Valores ficticios: 82 sin tutor, 86 con tutor.

1. **Leer la razón de los datos.** 86/82 ≈ 1,049. El segundo promedio es un 4,9% mayor.
2. **Medir la razón dibujada.** Con base en 80, la primera barra mide 82 − 80 = 2 unidades y la segunda 86 − 80 = 6. Razón: 3.
3. **Calcular la exageración.** 3 / 1,049 ≈ 2,86. El dibujo muestra una proporción casi tres veces mayor que la real.
4. **Comprobar la sensibilidad al eje.** Con base en 75: 11/7 ≈ 1,57. Con base en 81: 5/1 = 5. Con base en 0: 1,049. La «historia» depende por completo de un parámetro que no está en los datos.
5. **Verificarlo con código:**

   ```python
   for base in (0, 75, 80, 81):
       print(base, round((86 - base) / (82 - base), 2))
   ```

   Imprime `0 1.05`, `75 1.57`, `80 3.0` y `81 5.0`.
6. **Preguntar por lo que no está.** n por grupo, dispersión y cómo se asignaron las personas. Supón que eran 9 por grupo con desviación estándar de 10: la diferencia de 4 puntos sería menor que la mitad de la variación típica entre personas.
7. **Rediseñar.** Un gráfico de puntos con los 18 valores, dos columnas, una marca horizontal en cada media, escala visible. Pie: «Puntaje final (0–100) en un piloto ficticio, n = 9 por grupo. La marca indica la media. Sin asignación aleatoria».
8. **Escribir la nota a la coordinación.** «La figura presentada usaba un eje desde 80, que triplica visualmente una diferencia de 4 puntos. Adjunto la versión con datos individuales. Sugiero revisar si la evidencia basta para la compra». Es breve, describe y no acusa.

## Qué sostiene la evidencia y qué no

Que la precisión de lectura varía según la codificación visual cuenta con evidencia experimental desde el trabajo de Cleveland y McGill (1984). Que los gráficos de barras de medias pueden ocultar distribuciones relevantes está argumentado y ejemplificado por Weissgerber et al. (2015).

No existe un gráfico óptimo para toda audiencia: la familiaridad del lector importa, y una figura técnicamente superior que nadie sabe leer también falla. La regla del cero es firme para barras y discutible o contraproducente para series donde interesa la variación alrededor de un nivel. Y una figura impecable no aporta validez al diseño: el piloto del ejemplo seguiría sin permitir una conclusión causal con el mejor gráfico del mundo.

## Ejercicios graduados

**Básico.** Dos barras muestran 48% y 52% con el eje comenzando en 46%. ¿Cuántas veces más alta se ve la segunda? ¿Cuál es la razón real?

<details><summary>Solución</summary>

Alturas dibujadas: 48 − 46 = 2 y 52 − 46 = 6, de modo que la segunda se ve 3 veces más alta. La razón real es 52/48 ≈ 1,083. La diferencia es de 4 puntos porcentuales, aproximadamente un 8,3% en términos relativos; conviene no mezclar ambas expresiones.

</details>

**Intermedio.** Quieres representar que un laboratorio pasó de 10 a 20 publicaciones con un icono de documento. Duplicas el ancho y el alto del icono. ¿Qué error cometes y cómo lo corriges?

<details><summary>Solución</summary>

Al duplicar ambas dimensiones, el área se multiplica por 4, y el lector tiende a comparar áreas: verá un aumento mayor que el real. Si insistes en el icono, el área debe duplicarse, escalando cada lado por √2 ≈ 1,41. Mejor aún: dos barras desde cero, o repetir un icono del mismo tamaño tantas veces como corresponda, con leyenda.

</details>

**Avanzado.** Una figura muestra, con dos ejes verticales, «horas de uso del tutor» y «nota media» por mes, y las dos líneas suben casi superpuestas. El título dice «El tutor mejora las notas». Audítala en cinco puntos.

<details><summary>Solución</summary>

(1) Con dos ejes independientes, la superposición se puede fabricar eligiendo las escalas; pide ambos rangos. (2) Dos series crecientes en el tiempo se parecerán aunque no tengan relación entre sí: el calendario es un confusor. (3) El título es causal y la figura, en el mejor caso, muestra asociación. (4) Faltan n por mes y quiénes siguen en el curso: el abandono selectivo puede subir la media. (5) La unidad de análisis es el mes, cuando la pregunta es sobre personas. Rediseño: dos paneles separados con escalas declaradas, o una dispersión por persona que incluya el nivel inicial, con título descriptivo.

</details>

## Errores frecuentes

1. **Aceptar el eje por defecto.** El programa optimiza el uso del espacio y no conoce tu argumento.
2. **Resumir pocos datos en barras de medias.** Esconde casos, atípicos y n.
3. **Poner la conclusión causal en el título.** El título es lo que más se recuerda y suele ser lo menos respaldado.
4. **Usar solo color para distinguir grupos.** Falla en impresión y para parte del público; agrega forma o etiqueta directa.
5. **Recortar la ventana temporal.** Empezar la serie en el peor mes convierte cualquier retorno a la normalidad en mejora.

## Laboratorio guiado
A partir de `datasets/synthetic_learning.csv`, produce dos figuras sobre el puntaje autónomo por modalidad, con la herramienta que prefieras o en papel milimetrado: la más engañosa que puedas hacer sin alterar ningún valor y la más honesta. Escribe qué decisiones cambiaron entre ambas y calcula la razón de exageración de la primera. Rotula ambas como datos sintéticos. Cuando uses una IA, pídele que audite tus figuras después de haberlas auditado tú, y registra el aporte humano.

## Autonomía y transferencia
Sin IA: busca una figura en un informe, noticia o artículo de tu área. Escribe qué lectura induce, qué le falta para poder evaluarla y dibuja a mano una alternativa. Si no encuentras ningún problema, argumenta por qué la codificación elegida es la adecuada.

## Producto evaluable
Auditoría de una figura ajena y par de figuras propias (engañosa y honesta) con pie completo y texto alternativo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Elección del gráfico | Por costumbre | Deducida de la pregunta | Justificada frente a una alternativa |
| Ejes y escalas | Truncados o sin rotular | Correctos y visibles | Sensibilidad a la escala comprobada |
| Datos e incertidumbre | Solo un resumen | n y dispersión | Observaciones individuales cuando caben |
| Pie y accesibilidad | Ausentes | Pie completo | Texto alternativo y sin dependencia del color |
| Auditoría | «Se ve mal» | Mecanismo identificado | Efecto cuantificado y rediseño propuesto |

## Fuentes de apoyo

- Cleveland, W. S. y McGill, R. (1984). *Graphical perception: theory, experimentation, and application to the development of graphical methods*. Journal of the American Statistical Association, 79(387). [https://doi.org/10.1080/01621459.1984.10478080](https://doi.org/10.1080/01621459.1984.10478080) — Evidencia sobre la precisión de lectura de cada codificación; lee el ordenamiento de tareas perceptuales.
- Weissgerber, T. L., Milic, N. M., Winham, S. J. y Garovic, V. D. (2015). *Beyond bar and line graphs: time for a new data presentation paradigm*. PLOS Biology, 13(4). [https://doi.org/10.1371/journal.pbio.1002128](https://doi.org/10.1371/journal.pbio.1002128) — Argumenta por qué mostrar datos individuales en muestras pequeñas; empieza por sus figuras.

## Para seguir

- [B07C02 — Estadística descriptiva e incertidumbre](B07C02-estadistica-descriptiva-e-incertidumbre.md): qué significan la dispersión y el error que decides dibujar.
- [B07C06 — Control de versiones para investigación](B07C06-control-de-versiones-para-investigacion.md): cómo saber con qué versión se generó una figura.
- [B11C01 — Escritura científica](../11-publicacion-cientifica/B11C01-escritura-cientifica.md): la figura dentro del manuscrito.
- [Solución orientativa de esta clase](../../solutions/B07C05.md): ábrela solo después de haber intentado por tu cuenta la pregunta de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C04 · Limpieza y documentación de datos](B07C04-limpieza-y-documentacion-de-datos.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B07C06 · Control de versiones para investigación →](B07C06-control-de-versiones-para-investigacion.md) |
<!-- /nav -->
