<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B12C04 · Síntesis de evidencia entre disciplinas](../12-investigacion-interdisciplinaria/B12C04-sintesis-de-evidencia-entre-disciplinas.md) | [Bloque 13](README.md) · [Índice](../INDEX.md) | [B13C02 · Diseño comparativo de intervención →](B13C02-diseno-comparativo-de-intervencion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B13C01 — Métricas de progreso

Bloque: Analítica de aprendizaje · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Medir dominio, tiempo y transferencia.

## Concepto y glosario
El tiempo de estudio es un insumo; aprender significa demostrar una competencia bajo criterios comparables.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Coordinas un curso introductorio de análisis de datos y tienes que decidir, antes del viernes, si recomiendas a la siguiente cohorte estudiar con un asistente que entrega respuestas completas. El argumento a favor está en una planilla: quienes lo usaron dedicaron en promedio 8 horas y sacaron 93 puntos en los ejercicios; quienes trabajaron sin IA dedicaron 12 horas y sacaron 81. Un tercio menos de tiempo y doce puntos más.

Antes de enviar la recomendación abres otra columna: la prueba sin asistencia. Ahí el orden se invierte. El grupo con IA directa obtiene 69,67 y el grupo sin IA, 81. Las dos columnas salen de las mismas personas (en este caso, de [los datos sintéticos del programa](../../datasets/synthetic_learning.csv), nueve filas inventadas para practicar). Ninguna cifra es falsa. Lo que cambia es qué se llamó «aprender».

La decisión difícil no es cuál grupo «ganó». Es qué métrica tiene derecho a encabezar el informe, cuáles van como condición y cuáles no deben promediarse entre sí. Si esa jerarquía se elige después de mirar la planilla, se puede defender casi cualquier recomendación.

> 💡 **Ejemplo breve.** Un grupo tarda 10 horas y otro 8 para igual dominio: reducción descriptiva de 20%.

![Retención a 30 días, puntaje autónomo y horas por modalidad en el dataset sintético](../../assets/diagramas/clases/B13C01.svg)

## Conceptos clave en detalle

**Ganancia autónoma.** Cambio entre el diagnóstico inicial y el desempeño sin asistencia. *Definición operacional:* `autonomous − pre`, con ambas pruebas sobre la misma competencia y en la misma escala. *Contraejemplo:* restar al puntaje obtenido con IA el puntaje inicial obtenido sin IA; esa resta mezcla aprendizaje con disponibilidad de la herramienta.

**Brecha de asistencia.** Diferencia entre lo que la persona produce con ayuda y lo que produce sola. *Definición operacional:* `assisted − autonomous` en tareas de dificultad equivalente. *Contraejemplo:* una brecha de cero no significa que se aprendió mucho; alguien que saca 30 con ayuda y 30 sin ella tiene brecha cero.

**Pérdida diferida.** Caída entre la prueba autónoma inmediata y una prueba autónoma posterior. *Definición operacional:* `autonomous − retention30`, con la segunda medición a 30 días y con ítems no vistos. *Contraejemplo:* repetir a los 30 días exactamente las mismas preguntas puede medir memoria de las preguntas.

**Tiempo hasta dominio.** Horas acumuladas hasta la primera vez que se cumple un criterio de dominio fijado de antemano. *Definición operacional:* exige un umbral, una prueba que lo verifique y marcas temporales; quien nunca lo alcanza es un dato censurado, sin valor de tiempo conocido. *Contraejemplo:* la columna `hours` del dataset registra horas totales dedicadas. No dice cuándo se alcanzó el dominio y no puede rebautizarse.

## Desarrollo

### De la intención al indicador

Un indicador es el último eslabón de una cadena: competencia que interesa, conducta observable que la evidencia, tarea que provoca esa conducta, regla de puntuación, resumen numérico. Cada eslabón puede fallar por separado. Si la competencia es «depurar un análisis erróneo» y la tarea es elegir entre cuatro opciones cuál es la media de una columna, el resumen puede ser impecable y no tener relación con lo que se quería saber. Por eso el diccionario se escribe de izquierda a derecha, empezando por la competencia, y se audita de derecha a izquierda, preguntando de cada número qué tarea lo produjo.

### Puntos, porcentajes y razones

Tres operaciones distintas suelen compartir la palabra «mejora». Pasar de 45 a 81 es una ganancia de 36 **puntos**. Es también un aumento **relativo** de 36/45 = 80 %. Y es cerrar 36/55 = 65,5 % del **margen disponible** hasta 100. Las tres son aritméticamente correctas y sugieren tamaños muy diferentes. La regla práctica: reporta primero la diferencia en la unidad original, con el valor inicial y el final a la vista, y usa razones solo como complemento declarado. Con el tiempo ocurre algo parecido: «un tercio menos de horas» y «50 % más de horas» describen el mismo par 8 y 12 según cuál se tome como base.

### Jerarquía del panel

Un panel útil separa tres capas. La **métrica principal** es la que decide: aquí, desempeño autónomo diferido. Las **condiciones de guarda** son mínimos que no pueden violarse aunque la principal mejore, por ejemplo que ninguna persona quede por debajo del umbral de dominio. Los **descriptores de proceso** (horas, desempeño asistido, uso de pistas) ayudan a explicar y nunca encabezan.

```mermaid
flowchart TD
    A[Competencia declarada] --> B[Tarea sin asistencia]
    B --> C[Métrica principal: autonomía diferida]
    C --> D{¿Se cumplen las guardas?}
    D -->|No| E[No se recomienda]
    D -->|Sí| F[Leer descriptores de proceso]
    F --> G[Informe con límites]
```

## Ejemplo trabajado paso a paso

Vamos a construir el panel con el dataset **sintético** del repositorio. Desde la raíz del proyecto:

1. **Ejecuta el comando con su archivo:** `python3 run.py report datasets/synthetic_learning.csv`. La salida agrupa por modalidad e incluye un aviso de que es descriptiva.
2. **Comprueba una fila a mano.** S07 (IA socrática) tiene pre 44, asistido 87, autónomo 81 y retención 78. Ganancia: 81 − 44 = 37. Brecha: 87 − 81 = 6. Pérdida diferida: 81 − 78 = 3.
3. **Comprueba una media.** Los autónomos del grupo socrático son 81, 86 y 79; suman 246 y su media es 82,00, igual a la salida.
4. **Arma el panel** con la métrica principal en la primera columna:

| Modalidad (n=3) | Retención a 30 días | Autónomo | Pérdida | Ganancia | Brecha | Horas totales |
|---|---:|---:|---:|---:|---:|---:|
| Sin IA | 78,00 | 81,00 | 3,00 | 36,00 | 0,00 | 12,00 |
| IA directa | 62,67 | 69,67 | 7,00 | 23,67 | 23,67 | 8,00 |
| IA socrática | 78,67 | 82,00 | 3,33 | 36,33 | 5,33 | 9,33 |

5. **Aplica una guarda.** Supón que antes de mirar los datos se fijó «retención mínima individual: 70». En IA directa las tres personas quedan en 62, 65 y 61: ninguna la cumple. En los otros dos grupos, el mínimo individual es 75 o más.
6. **Mira la sensibilidad individual.** La retención socrática es 78, 83 y 75. Si se elimina a la persona de 83, la media baja a 76,5 y queda por debajo de la media sin IA. La «ventaja» de 0,67 puntos no resiste quitar una fila.
7. **Redacta.** «En nueve registros sintéticos, IA directa muestra menos horas totales y menor retención autónoma, sin que nadie alcance la guarda de 70. Sin IA e IA socrática no se distinguen en retención con estos datos. No se midió tiempo hasta dominio ni transferencia».

La última frase es parte del resultado: el objetivo de la clase menciona transferencia y el dataset no la contiene.

## Qué sostiene la evidencia y qué no

**Sostiene** que desempeño con ayuda y desempeño sin ella son magnitudes distintas y deben registrarse por separado: es una consecuencia de cómo se definen. Sostiene también que una prueba diferida aporta información que la inmediata no contiene; la literatura experimental sobre práctica de recuperación muestra casos en que el orden entre condiciones de estudio cambia según el momento de la medición (Roediger y Karpicke, 2006).

**No sostiene**, a partir de este dataset, ninguna afirmación sobre qué modalidad enseña mejor: los números fueron construidos. Tampoco sostiene que 30 días sea el intervalo correcto, ni que 70 sea un umbral adecuado; ambos son decisiones de diseño que debe justificar quien mide. Y no hay un índice único de «aprendizaje» que agregue ganancia, tiempo y retención sin introducir pesos discutibles.

## Laboratorio guiado
Ejecuta `python3 run.py report datasets/synthetic_learning.csv` y calcula ganancia, retención y brecha; separa tiempo hasta dominio de horas totales.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Recalcula la reducción temporal y explica cuándo no procede.

## Producto evaluable
Panel descriptivo y diccionario de métricas.

## Verificación
- ¿El producto cumple el objetivo «medir dominio, tiempo y transferencia»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Con la fila sintética S06 (pre 41, asistido 91, autónomo 66, retención 61), calcula ganancia, brecha y pérdida diferida, e indica la unidad de cada resultado.

<details><summary>Solución</summary>

Ganancia: 66 − 41 = 25 puntos. Brecha: 91 − 66 = 25 puntos. Pérdida diferida: 66 − 61 = 5 puntos. Las tres están en puntos de la escala 0–100. Que ganancia y brecha coincidan en esta fila es casual: son restas sobre pares distintos.

</details>

**Ejercicio 2 (intermedio).** Dos personas ficticias: A gana 20 puntos en 4 horas y B gana 30 puntos en 15 horas. Calcula la media de «puntos por hora» individuales y la razón entre ganancia total y horas totales. Explica qué pregunta responde cada una.

<details><summary>Solución</summary>

Individuales: 20/4 = 5 y 30/15 = 2; su media es 3,5 puntos por hora. Agregada: 50/19 ≈ 2,63 puntos por hora. La primera describe el rendimiento de la persona promedio dando el mismo peso a cada una; la segunda, lo que obtiene la cohorte por cada hora invertida, donde B pesa más porque aportó más horas. Publicar una sin nombrarla permite elegir a posteriori la más favorable.

</details>

**Ejercicio 3 (avanzado).** Te piden un indicador de transferencia para una unidad sobre lectura de gráficos engañosos. Escribe su ficha de diccionario: tarea, qué se conserva, qué cambia, regla de puntuación, momento y un uso prohibido.

<details><summary>Solución</summary>

Una ficha posible. *Tarea:* revisar en 15 minutos una nota de prensa ficticia sobre consumo de agua con un gráfico de eje truncado, sin IA. *Se conserva:* el principio de que la escala altera la magnitud percibida. *Cambia:* dominio (lo estudiado fue salud) y formato (texto periodístico, no ejercicio). *Puntuación:* 0 si no detecta nada, 1 si señala el eje, 2 si además cuantifica la diferencia real, 3 si propone una figura corregida; dos evaluadores con la misma pauta. *Momento:* 14 días después de la unidad. *Uso prohibido:* calificar la competencia general en estadística o comparar cohortes que recibieron notas de prensa distintas.

</details>

## Errores frecuentes

1. **Encabezar con el desempeño asistido.** Es la cifra más alta y la que menos informa sobre lo que la persona puede hacer sola.
2. **Llamar tiempo hasta dominio a las horas totales.** Sin criterio de dominio y marca temporal, esa variable no se midió.
3. **Excluir a quien no terminó.** Si solo se promedia a quienes alcanzaron el criterio, la modalidad que expulsa a más gente puede parecer la más rápida.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Diccionario | Nombres sin fórmula | Fórmula, unidad y momento por métrica | Otra persona recalcula el panel sin preguntar |
| Jerarquía | Todas las métricas al mismo nivel | Principal, guardas y proceso separados | Justifica la jerarquía antes de ver resultados |
| Tiempo | Confunde horas totales y tiempo hasta dominio | Los distingue | Trata explícitamente los casos censurados |
| Transferencia | No se menciona | Se declara si fue medida o no | Diseña una tarea de transferencia con pauta |
| Conclusión | Afirma eficacia | Describe con n y límites | Incluye una comprobación de sensibilidad |

## Fuentes de apoyo

- Roediger, H. L. y Karpicke, J. D. (2006). *Test-Enhanced Learning*. Psychological Science. [DOI 10.1111/j.1467-9280.2006.01693.x](https://doi.org/10.1111/j.1467-9280.2006.01693.x) — Sostiene que la medición diferida puede ordenar distinto las condiciones de estudio. Lee los dos experimentos y compara el resultado inmediato con el demorado.
- Campbell, D. T. (1979). *Assessing the impact of planned social change*. Evaluation and Program Planning. [DOI 10.1016/0149-7189(79)90048-X](https://doi.org/10.1016/0149-7189(79)90048-X) — Sostiene la cautela con indicadores que pasan a usarse para decidir. Lee la discusión sobre corrupción de indicadores sociales.

## Para seguir

- [B13C02 — Diseño comparativo de intervención](B13C02-diseno-comparativo-de-intervencion.md): qué hace falta para que una diferencia entre grupos pueda atribuirse a la modalidad.
- [B13C03 — Interpretación y mejora continua](B13C03-interpretacion-y-mejora-continua.md): cómo decidir cuando las métricas se contradicen.
- [B16C01 — Piloto y verificación de instrumentos](../16-validacion-del-programa/B16C01-piloto-y-verificacion-de-instrumentos.md): cómo probar las tareas antes de confiar en sus puntajes.
- [Solución orientativa de B13C01](../../solutions/B13C01.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B12C04 · Síntesis de evidencia entre disciplinas](../12-investigacion-interdisciplinaria/B12C04-sintesis-de-evidencia-entre-disciplinas.md) | [Bloque 13](README.md) · [Índice](../INDEX.md) | [B13C02 · Diseño comparativo de intervención →](B13C02-diseno-comparativo-de-intervencion.md) |
<!-- /nav -->
