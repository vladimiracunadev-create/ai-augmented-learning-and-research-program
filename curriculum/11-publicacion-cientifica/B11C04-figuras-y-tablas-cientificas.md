<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11C03 · Revisión por pares y respuesta](B11C03-revision-por-pares-y-respuesta.md) | [Bloque 11](README.md) · [Índice](../INDEX.md) | [B11C05 · Resultados nulos y negativos →](B11C05-resultados-nulos-y-negativos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B11C04 — Figuras y tablas científicas

Bloque: Publicación científica · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Componer figuras y tablas que se sostengan sin el texto.

## Concepto y glosario
Una figura o una tabla científica es un argumento comprimido: selecciona qué comparación verá el lector. Se sostiene sin el texto cuando una persona del área, mirando solo el elemento y su leyenda, puede decir qué se midió, en quiénes, en qué unidades, con qué incertidumbre y qué comparación importa.

**En palabras sencillas:** si alguien recibe una foto de tu figura en el teléfono, sin el artículo, ¿entiende lo que muestra y no concluye algo falso? **Glosario:** codificación es la propiedad visual (posición, longitud, color) que representa un valor; leyenda o pie es el texto que hace autónomo al elemento; dispersión es cuánto varían los datos; incertidumbre es cuánto podría variar la estimación.

## Caso de apertura

Debes presentar mañana a la jefatura de carrera los resultados de dos modalidades de ayudantía, con datos sintéticos en esta clase: diez estudiantes en cada una. Preparaste en un minuto un gráfico de barras: modalidad A, promedio 70; modalidad B, promedio 70. Conclusión evidente, «no hay diferencia», y por tanto se quedará la modalidad más barata, que es B.

Al abrir la tabla ves que en A todas las notas están entre 66 y 74, mientras que en B hay cinco estudiantes cerca de 45 y cinco cerca de 95. La decisión institucional que se iba a tomar sobre ese gráfico dejaría sin apoyo efectivo a la mitad de quienes usan B.

La dificultad es real: la jefatura tiene cinco minutos, el gráfico de barras es el formato que espera y una figura más rica puede parecer una complicación. Tienes que decidir qué comparación debe sobrevivir a una mirada de diez segundos, qué puede ir a una tabla y qué debe decir el pie para que el elemento no mienta cuando alguien lo reenvíe sin ti.

> 💡 **Ejemplo breve.** Dos grupos de práctica tienen el mismo puntaje promedio. Un gráfico de dos barras sugiere que da igual cuál usar. Un gráfico con los puntos individuales muestra que en uno todos rondan el promedio y en el otro la mitad domina el contenido y la mitad no entendió nada.

![Proceso para componer una figura: comparación, forma, datos visibles, pie autónomo y prueba con un lector](../../assets/diagramas/clases/B11C04.svg)

## Conceptos clave en detalle

**Comparación objetivo.** Definición: la relación entre valores que el elemento existe para mostrar. Definición operacional: se escribe en una frase antes de abrir el programa de gráficos. Contraejemplo: «mostrar los datos de ayudantías» no es una comparación y produce figuras que muestran todo por igual.

**Autonomía del elemento.** Definición: capacidad de ser interpretado correctamente sin el cuerpo del texto. Definición operacional: una persona que solo ve figura y pie responde bien cinco preguntas: qué, quiénes, cuántos, unidad, qué es la barra o banda. Contraejemplo: un pie que dice «Resultados del experimento 2».

**Representación de la dispersión.** Definición: forma en que se hace visible la variación entre observaciones. Definición operacional: con muestras pequeñas se muestran los puntos individuales; con grandes, distribuciones o cuantiles. Contraejemplo: barras de promedio sin nada más, que son idénticas para distribuciones opuestas.

**Barra de error definida.** Definición: marca de variabilidad o incertidumbre cuyo significado está declarado. Definición operacional: el pie dice si es desviación estándar, error estándar o intervalo de confianza, y su nivel. Contraejemplo: bigotes sin definición; un error estándar parecerá mucho más preciso que una desviación estándar del mismo conjunto.

**Integridad de escala.** Definición: correspondencia entre la magnitud visual y la magnitud de los datos. Definición operacional: si el valor se codifica por longitud de barra, el eje parte en cero; si se recorta un eje de posición, el recorte es visible. Contraejemplo: barras desde 68 que hacen parecer que 72 duplica a 70.

## Desarrollo

### Elegir entre frase, tabla y figura

Antes de diseñar conviene preguntar qué hará el lector con la información.

| Si el lector necesita | Forma adecuada | Ejemplo | Riesgo principal |
|---|---|---|---|
| Uno o dos valores | Frase | «Completaron 41 de 52» | Ocultar el denominador |
| Valores exactos de varias unidades | Tabla | Participantes por sede | Exceso de columnas |
| Ver una distribución | Puntos, histograma, caja con puntos | Notas por modalidad | Resumir de más |
| Ver una relación | Dispersión | Horas y puntaje | Sugerir causalidad |
| Ver evolución | Líneas | Entregas por semana | Unir periodos sin datos |

### El resumen puede borrar el hallazgo

Anscombe construyó en 1973 cuatro conjuntos de datos con estadísticos resumen prácticamente iguales y formas muy distintas: una nube lineal, una curva, una recta con un valor atípico y una relación creada por un solo punto. La lección es operativa: mira los datos antes de elegir el resumen. Weissgerber y colaboradoras mostraron el mismo problema para los gráficos de barras de variables continuas en muestras pequeñas y recomiendan representaciones que dejen ver las observaciones.

### Componer: jerarquía y economía

La comparación objetivo recibe la codificación más precisa, que suele ser la posición sobre un eje común. El color se reserva para distinguir lo que importa y no debe ser el único canal: hay lectores con daltonismo e impresiones en gris, de modo que se duplica con forma, estilo de línea o etiqueta directa. Se retira lo que no ayuda a leer: efectos 3D, rejillas densas, leyendas lejanas cuando cabe rotular la serie. Rougier, Droettboom y Bourne ordenan consejos similares empezando por conocer a la audiencia e identificar el mensaje.

### El pie como contrato

Un pie completo tiene cuatro frases posibles: qué se muestra; en quiénes y cuántos; qué significan marcas, colores y barras; y qué cautela evita la lectura errónea más probable. La cuarta es la que distingue una figura responsable: «la asignación a modalidades no fue aleatoria» viaja con la imagen aunque el artículo no lo haga.

## Ejemplo trabajado paso a paso

Datos **sintéticos**.

1. **Comparación objetivo.** «¿Cómo se distribuye el puntaje final dentro de cada modalidad de ayudantía?».
2. **Mirar los datos.** A: 66, 67, 68, 69, 70, 70, 71, 72, 73, 74. B: 43, 44, 45, 46, 47, 93, 94, 95, 96, 97.
3. **Comprobar el resumen.** Suma de A: 700, promedio 70. Suma de B: 225 + 475 = 700, promedio 70. Las barras serían idénticas.
4. **Elegir un resumen adicional.** Rango de A: 74 − 66 = 8 puntos. Rango de B: 97 − 43 = 54 puntos. Con un umbral de aprobación de 60, en A aprueban 10 de 10 y en B, 5 de 10.
5. **Forma.** Dos columnas de puntos individuales sobre un mismo eje de 0 a 100, con línea horizontal rotulada en 60. Sin barras. El promedio, si se muestra, como marca secundaria.
6. **Tabla de apoyo.**

| Modalidad | n | Promedio | Mínimo | Máximo | Aprueban (≥ 60) |
|---|---:|---:|---:|---:|---:|
| A | 10 | 70 | 66 | 74 | 10 de 10 |
| B | 10 | 70 | 43 | 97 | 5 de 10 |

7. **Pie.** «Puntaje final (0 a 100) por modalidad de ayudantía; cada punto es un estudiante (n = 10 por modalidad; datos sintéticos). La línea marca el umbral de aprobación. Los promedios coinciden (70) y las distribuciones no. Los grupos no fueron asignados al azar».
8. **Prueba.** Se muestra diez segundos a una persona y se le pregunta qué recomendaría averiguar. Si responde «por qué en B hay dos grupos», la figura funciona.

## Qué sostiene la evidencia y qué no

**Sostiene por demostración** que estadísticos resumen iguales pueden corresponder a datos muy distintos (Anscombe, 1973).

**Sostiene con argumentos y ejemplos publicados** que las barras de promedio son una elección pobre para variables continuas con muestras pequeñas (Weissgerber et al., 2015).

**No sostiene** que exista un tipo de gráfico superior para toda audiencia. La familiaridad del lector y la tarea importan, y por eso el procedimiento termina con una prueba de lectura.

**No sostiene** que una figura fiel autorice una explicación. La figura del ejemplo muestra dos grupos dentro de B; no dice por qué existen ni que la modalidad los haya producido.

## Laboratorio guiado
Toma una figura de un trabajo tuyo o un conjunto de datos autorizado. Escribe la comparación objetivo, produce dos versiones con formas distintas y redacta el pie de cada una. Muéstralas sin contexto a una persona durante diez segundos y registra qué concluye. Corrige según sus errores de lectura. Si usas IA, pídele preguntas sobre ambigüedades o código de graficado, y verifica cada valor representado contra los datos.

## Autonomía y transferencia
Sin IA: elige una tabla o figura publicada en un área que no sea la tuya, enumera qué puedes y qué no puedes saber mirando solo el elemento y su pie, y reescribe el pie para corregir la omisión más peligrosa.

## Producto evaluable
Una figura y una tabla regenerables, con sus pies, la comparación objetivo escrita y el registro de la prueba con un lector.

## Verificación
- ¿Una persona sin el texto identifica qué se midió, en quiénes y en qué unidad?
- ¿Están definidas las barras de error, los colores y las abreviaturas?
- ¿La escala representa las magnitudes sin exagerarlas?
- ¿Puede otra persona regenerar el elemento desde los datos?

## Ejercicios graduados

**Ejercicio 1 (básico).** Elige frase, tabla o figura para: (a) la tasa de respuesta de una encuesta; (b) matrícula por año durante 25 años; (c) características de participantes en seis sedes, con cinco variables.

<details><summary>Solución</summary>

(a) Frase, con numerador y denominador. (b) Figura de líneas, porque interesa la evolución; los valores exactos pueden ir en material suplementario. (c) Tabla: son treinta valores de naturaleza distinta que el lector querrá consultar, con unidades y denominadores.

</details>

**Ejercicio 2 (intermedio).** Un gráfico de barras compara 70 % y 75 % de aprobación con el eje vertical desde 65. Calcula cuántas veces más alta parece la segunda barra y cuántas veces mayor es el valor.

<details><summary>Solución</summary>

Las alturas dibujadas son 70 − 65 = 5 y 75 − 65 = 10: la segunda barra parece el doble. La razón real es 75/70 ≈ 1,07, un 7,1 % más. La corrección es partir en cero o, si la diferencia de 5 puntos es lo que interesa, usar puntos sobre un eje recortado y rotulado, o mostrar directamente la diferencia con su intervalo.

</details>

**Ejercicio 3 (avanzado).** Escribe el pie de una figura de dispersión que relaciona horas en una plataforma con la nota final de 340 estudiantes de un solo curso, con puntos de dos colores según repiten o no la asignatura. Debe ser autónomo y prevenir la lectura errónea más probable.

<details><summary>Solución</summary>

«Horas registradas en la plataforma durante el semestre (eje horizontal) y nota final (eje vertical, escala del curso). Cada marca es un estudiante (n = 340, un curso, un semestre); círculos: primera vez; triángulos: repitentes. Datos observacionales: el uso fue voluntario y la relación no permite inferir que más horas produzcan mejores notas. Las horas miden sesión abierta, no tiempo de estudio». Incluye codificación doble (color y forma), alcance, la advertencia causal y un límite de medición.

</details>

## Errores frecuentes

1. **Graficar antes de mirar.** Se elige barras por hábito y el resumen oculta la estructura que habría cambiado la conclusión.
2. **No definir los bigotes.** El lector asigna el significado que conoce, que puede no ser el tuyo.
3. **Recortar ejes en barras.** La longitud es la codificación; recortarla multiplica visualmente la diferencia.
4. **Confiar solo en el color.** La figura deja de funcionar en gris o para parte de los lectores.
5. **Pies que remiten al texto.** «Véase sección 4» rompe la autonomía justo cuando la imagen circula sola.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Comparación | No identificable | Escrita y visible | Se capta en diez segundos por un lector externo |
| Fidelidad | Escala engañosa o resumen que oculta | Escala íntegra y dispersión visible | Muestra observaciones individuales cuando es posible |
| Pie | Título genérico | Qué, quiénes, cuántos, unidades | Añade la cautela contra la lectura errónea probable |
| Accesibilidad | Solo color | Doble codificación | Texto alternativo y versión legible en gris |
| Procedencia | Retoque manual | Script y datos | Regenerada por otra persona |

## Profundización
Busca la guía de figuras de una revista de tu disciplina en su versión vigente y contrástala con la rúbrica anterior. Anota una exigencia que no habías considerado y una decisión que la guía deja a tu criterio.

## Fuentes de apoyo

- Anscombe, F. J. (1973). *Graphs in Statistical Analysis*. The American Statistician. [DOI](https://doi.org/10.1080/00031305.1973.10478966) — Sostiene que hay que mirar los datos antes de resumirlos; lee el ejemplo de los cuatro conjuntos.
- Weissgerber, T. L., Milic, N. M., Winham, S. J. y Garovic, V. D. (2015). *Beyond Bar and Line Graphs: Time for a New Data Presentation Paradigm*. PLOS Biology. [DOI](https://doi.org/10.1371/journal.pbio.1002128) — Sostiene la crítica a las barras con muestras pequeñas; lee las figuras comparativas.
- Rougier, N. P., Droettboom, M. y Bourne, P. E. (2014). *Ten Simple Rules for Better Figures*. PLoS Computational Biology. [DOI](https://doi.org/10.1371/journal.pcbi.1003833) — Sostiene las decisiones de audiencia, mensaje, color y pie; lee las diez reglas.

## Para seguir

- [B11C01 — Escritura científica](B11C01-escritura-cientifica.md): el texto que rodea a la figura y la calibración de sus afirmaciones.
- [B11C02 — Replicación y artefactos abiertos](B11C02-replicacion-y-artefactos-abiertos.md): cómo hacer regenerables tablas y figuras.
- [B11C05 — Resultados nulos y negativos](B11C05-resultados-nulos-y-negativos.md): intervalos que deben verse cuando el efecto no aparece.
- [Solución orientativa de esta clase](../../solutions/B11C04.md). Ábrela solo después de haber escrito tu propio intento de la tarea sin IA.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11C03 · Revisión por pares y respuesta](B11C03-revision-por-pares-y-respuesta.md) | [Bloque 11](README.md) · [Índice](../INDEX.md) | [B11C05 · Resultados nulos y negativos →](B11C05-resultados-nulos-y-negativos.md) |
<!-- /nav -->
