<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B10C01 · Proyecto integrador tipo magíster](B10C01-proyecto-integrador-tipo-magister.md) | [Bloque 10](README.md) · [Índice](../INDEX.md) | [B10C03 · Programa posdoctoral orientativo →](B10C03-programa-posdoctoral-orientativo.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B10C02 — Contribución de investigación doctoral

Bloque: Trayectorias avanzadas · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Formular y evaluar una aportación original.

## Concepto y glosario
Originalidad exige contrastar el aporte con antecedentes, no simplemente redactar algo nuevo o generar código.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Llevas cuatro meses trabajando en un método para detectar respuestas copiadas en ejercicios de programación introductoria. Ayer obtuviste un F1 de 0,81 frente al 0,76 del detector que todos citan. Tienes una sección de resultados casi escrita y una frase lista para el resumen: «proponemos un método que supera el estado del arte».

Antes de enviarla, una compañera te hace tres preguntas. ¿Ajustaste los parámetros del detector de referencia con el mismo esfuerzo que los de tu método, o lo usaste con su configuración por defecto? ¿Buscaste trabajos de los últimos tres años que no usen la palabra «plagio» sino «similitud de código» o «clones»? ¿Qué resultado te habría hecho concluir que tu idea no funciona?

La decisión difícil es que contestar con honestidad puede costarte el titular. Si ajustas la referencia, la ventaja quizá se reduzca a un punto. Si amplías la búsqueda, quizá alguien publicó la idea. Si fijas ahora un criterio de refutación, te expones a incumplirlo. Y, sin embargo, esas tres operaciones son las que convierten un resultado en una contribución: una afirmación de novedad que ha tenido oportunidad real de resultar falsa.

> 💡 **Ejemplo breve.** Un algoritmo nuevo debe compararse con una referencia apropiada, explicar novedad y límites.

![Diferencia de F1 entre el método y la referencia ajustada, con su intervalo frente al umbral de relevancia](../../assets/diagramas/clases/B10C02.svg)

## Conceptos clave en detalle

**Contribución.** Definición: cambio defendible en lo que una comunidad puede saber o hacer. Definición operacional: se enuncia en una frase con la forma «hasta ahora X; este trabajo muestra Y bajo condiciones Z». Contraejemplo: «implementamos un sistema completo en Rust» describe trabajo realizado, pero no dice qué se sabe después que no se supiera antes.

**Brecha.** Definición: pregunta relevante que los antecedentes no responden o responden de forma insuficiente. Definición operacional: se sostiene con una búsqueda documentada (bases, cadenas, fechas, criterios) y con los trabajos más cercanos comparados uno a uno. Contraejemplo: «no encontré nada» tras una tarde en un buscador general informa sobre la búsqueda, no sobre el campo.

**Comparador justo.** Definición: alternativa existente evaluada en condiciones que le permiten rendir como rendiría en manos de un defensor competente. Definición operacional: mismos datos, misma partición y presupuesto de ajuste comparable. Contraejemplo: comparar tu método tras doscientas configuraciones contra la referencia con valores por defecto mide, en parte, la diferencia de esfuerzo.

**Criterio de refutación.** Definición: resultado observable, fijado de antemano, que obligaría a retirar o reducir la afirmación. Definición operacional: incluye métrica, umbral y conjunto de evaluación, con fecha anterior al experimento confirmatorio. Contraejemplo: «la hipótesis fallaría si el método no fuera útil» no excluye ningún resultado.

**Tamaño mínimo de efecto relevante.** Definición: la diferencia más pequeña que justificaría adoptar la propuesta. Definición operacional: se argumenta desde el uso, por ejemplo cuántos casos adicionales detectados compensan el costo de cambiar de herramienta. Contraejemplo: declarar relevante cualquier diferencia con p < 0,05 confunde detectabilidad con importancia.

**Alcance de la afirmación.** Definición: conjunto de condiciones dentro del cual la evidencia autoriza a hablar. Definición operacional: lista poblaciones, datos, lenguajes o contextos evaluados y nombra al menos uno no evaluado. Contraejemplo: generalizar a «código estudiantil» desde un curso, un lenguaje y un semestre.

## Desarrollo

### Tipos de aporte y lo que exige cada uno

No toda contribución es un algoritmo nuevo. Cada tipo tiene una prueba distinta.

| Tipo de aporte | Afirmación típica | Evidencia mínima | Forma habitual de fallar |
|---|---|---|---|
| Método | Hace algo mejor o más barato | Comparación justa y ablación | Referencia débil |
| Hallazgo empírico | Ocurre algo no documentado | Diseño que descarte rivales | Artefacto de la muestra |
| Teoría o marco | Explica casos dispares | Predicciones que podrían fallar | Se ajusta a todo |
| Recurso (datos, instrumento) | Permite preguntas nuevas | Validación y documentación | Nadie más puede usarlo |
| Replicación o refutación | Un resultado se sostiene o no | Potencia suficiente y protocolo fiel | Diferencias no declaradas |

Identificar el tipo antes de diseñar evita buscar la evidencia equivocada.

### Construir la brecha

Una búsqueda defendible procede en espiral. Se parte de tres o cuatro trabajos conocidos, se siguen sus referencias hacia atrás y quienes los citan hacia adelante, y se recoge el vocabulario alternativo que aparece. Después se construye una tabla con los cinco trabajos más cercanos y tres columnas: qué hicieron, en qué difiere lo tuyo, qué resultado suyo haría innecesario lo tuyo. Esa tercera columna es la incómoda y la más valiosa. Cuando uses IA para buscar, trata cada referencia sugerida como inexistente hasta abrirla: los modelos de lenguaje pueden producir citas verosímiles y falsas.

### Exponer la idea a perder

Platt defendió en 1964 un estilo de trabajo que llamó inferencia fuerte: formular hipótesis alternativas, diseñar el experimento cuyo resultado excluya alguna de ellas y repetir. Aplicado al caso, obliga a escribir las rivales: la mejora viene de la idea central; viene del mayor ajuste; viene de una fuga de información entre entrenamiento y prueba. Cada rival tiene su prueba: una ablación sin la idea central, un ajuste equitativo de la referencia, una partición por estudiante en lugar de por envío.

### Revisión externa antes de la defensa

La revisión útil llega cuando aún se puede cambiar el diseño. Envía a una persona experta dos páginas: afirmación, tabla de antecedentes cercanos, comparadores y criterio de refutación. Pregúntale qué referencia falta y qué resultado no le convencería. Qué se considera aporte original suficiente para un doctorado lo definen cada institución, disciplina y tribunal; comprueba la normativa vigente. Este programa no otorga ese grado ni acredita su equivalencia.

## Ejemplo trabajado paso a paso

Continuamos el caso con datos **ficticios**.

1. **Afirmación provisional.** «El método M detecta copias mejor que la referencia R en ejercicios introductorios en Python».
2. **Umbral previo.** Se considera relevante una mejora de al menos 0,020 en F1. Se declara refutada la versión fuerte si el intervalo de la diferencia queda por debajo de ese valor.
3. **Ejecución.** Cinco particiones por estudiante, con R ajustada con el mismo presupuesto que M.

| Partición | M | R ajustada | Diferencia |
|---|---:|---:|---:|
| 1 | 0,81 | 0,80 | 0,01 |
| 2 | 0,83 | 0,81 | 0,02 |
| 3 | 0,79 | 0,78 | 0,01 |
| 4 | 0,82 | 0,82 | 0,00 |
| 5 | 0,80 | 0,79 | 0,01 |

4. **Resumen.** Medias de 0,810 y 0,800; diferencia media 0,010; desviación estándar muestral de las diferencias 0,0071; error estándar 0,0032.
5. **Intervalo.** Con t de Student y 4 grados de libertad (2,776), el intervalo del 95 % es aproximadamente [0,001; 0,019]. Es un cálculo orientativo: las particiones de un mismo conjunto no son plenamente independientes y el intervalo tiende a ser optimista.
6. **Contraste con el umbral.** El intervalo completo queda por debajo de 0,020. La versión fuerte no se sostiene. Los cinco puntos del principio eran en su mayor parte diferencia de ajuste.
7. **Reformulación.** «Con ajuste equitativo, M obtiene una ventaja pequeña sobre R, inferior al umbral que fijamos para recomendar su adopción. Documentamos que la configuración por defecto de R subestima su rendimiento en este corpus». El segundo enunciado puede ser la contribución real.

## Qué sostiene la evidencia y qué no

**Sostiene** que una comparación con referencias mal ajustadas puede generar ventajas aparentes; el propio ejemplo muestra el mecanismo, y es una preocupación reconocida en investigación empírica computacional.

**Sostiene parcialmente** que fijar hipótesis y criterios antes de ver los datos reduce la flexibilidad para acomodar resultados. No elimina errores de diseño, y en trabajo exploratorio legítimo puede no ser aplicable; lo que corresponde entonces es rotularlo como exploratorio.

**No sostiene** que la inferencia fuerte sea la receta general del progreso científico. El texto de Platt es un ensayo programático, y muchas áreas avanzan mediante descripción, medición e instrumentos.

**No sostiene** que la ausencia de antecedentes en tu búsqueda pruebe originalidad. La formulación honesta es «no identificamos trabajos que…, con la búsqueda descrita en…».

## Laboratorio guiado
Redacta propuesta de contribución, baselines, criterio de refutación y revisión por experto; no reclames novedad antes de comprobarla.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Defiende qué se conoce, qué aportas y qué no puedes afirmar.

## Producto evaluable
Propuesta, pruebas y plan de revisión externa.

## Verificación
- ¿El producto cumple el objetivo «formular y evaluar una aportación original»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Ejercicios graduados

**Ejercicio 1 (básico).** Reescribe en la forma «hasta ahora X; este trabajo muestra Y bajo condiciones Z» el enunciado: «Desarrollamos una plataforma innovadora de tutoría con IA para matemáticas».

<details><summary>Solución</summary>

Una versión posible: «Hasta ahora, las evaluaciones que revisamos de tutores basados en modelos de lenguaje miden aciertos durante la sesión; este trabajo mide resolución sin ayuda dos semanas después, en fracciones, con estudiantes de un colegio». La reescritura obliga a sustituir «innovadora» por una diferencia comprobable y deja visible qué búsqueda haría falta para sostener el «hasta ahora».

</details>

**Ejercicio 2 (intermedio).** Un clasificador nuevo obtiene 0,92 de exactitud y la referencia 0,89. Los autores probaron 150 configuraciones del primero y una de la segunda, y seleccionaron la mejor configuración mirando el conjunto de prueba. Nombra las dos amenazas y la corrección de cada una.

<details><summary>Solución</summary>

Primera: asimetría de ajuste; se corrige asignando a la referencia un presupuesto de búsqueda comparable. Segunda: selección sobre el conjunto de prueba, que sesga al alza el resultado del mejor entre 150; se corrige seleccionando en un conjunto de validación y evaluando una sola vez en prueba. Ninguna de las dos permite decir que la ventaja sea cero: dicen que 0,03 no está identificado.

</details>

**Ejercicio 3 (avanzado).** Propones que explicar el código en voz alta antes de pedir ayuda a una IA mejora la depuración posterior. Escribe tres hipótesis rivales y, para cada una, una condición experimental cuyo resultado permita distinguirla de la tuya.

<details><summary>Solución</summary>

Rival 1: lo que ayuda es el tiempo adicional. Control: un grupo que espera el mismo tiempo sin explicar. Rival 2: ayuda que la IA reciba un mejor planteamiento. Control: un grupo que explica en voz alta y después envía a la IA un enunciado estándar, igual para todos. Rival 3: quienes aceptan explicar ya eran más hábiles. Control: asignación aleatoria con prueba previa. Si la ventaja sobrevive a los tres, la hipótesis gana crédito para esa tarea y esa población, no más.

</details>

## Errores frecuentes

1. **Confundir esfuerzo con aporte.** Meses de ingeniería pueden producir un sistema excelente sin ninguna afirmación nueva. El revisor evalúa lo segundo.
2. **Buscar solo con tu propio vocabulario.** Las comunidades vecinas nombran distinto el mismo problema, y ahí suele estar el antecedente que invalida la novedad.
3. **Debilitar la referencia sin querer.** Se conoce a fondo el método propio y poco el ajeno, de modo que la asimetría aparece incluso con buena fe. Por eso se registra el presupuesto de ajuste de ambos.
4. **Mover el umbral después del resultado.** Si 0,010 pasa a parecer relevante solo cuando es lo que obtuviste, el criterio dejó de poner a prueba nada.
5. **Ocultar el resultado negativo.** Suele contener la información más útil del proyecto y protege a otros de repetir el camino.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Enunciado del aporte | Describe actividades | Diferencia verificable con alcance | Distingue versión fuerte y versión mínima defendible |
| Antecedentes | Lista de citas | Búsqueda documentada y cinco trabajos cercanos comparados | Incluye el trabajo que más amenaza la novedad y responde |
| Comparadores | Ausentes o por defecto | Ajuste equitativo | Ablación y prueba de fuga de información |
| Refutación | No hay resultado que la contradiga | Umbral fechado antes de evaluar | Incumplimientos reportados y afirmación reducida |
| Revisión externa | Solo simulada con IA | Plan con persona experta y preguntas | Objeciones reales incorporadas o contestadas |

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Fuentes de apoyo

- Platt, J. R. (1964). *Strong Inference*. Science. [DOI](https://doi.org/10.1126/science.146.3642.347) — Sostiene el uso de hipótesis rivales y experimentos que excluyen alguna; lee la exposición del procedimiento.
- Kapoor, S. y Narayanan, A. (2023). *Leakage and the reproducibility crisis in machine-learning-based science*. Patterns. [DOI](https://doi.org/10.1016/j.patter.2023.100804) — Sostiene la fuga de información como explicación rival de una mejora; lee la taxonomía de fugas.

## Para seguir

- [B10C03 — Programa posdoctoral orientativo](B10C03-programa-posdoctoral-orientativo.md): cómo encadenar contribuciones en una línea.
- [B10C01 — Proyecto integrador tipo magíster](B10C01-proyecto-integrador-tipo-magister.md): matrices, línea base y sensibilidad que esta clase da por conocidas.
- [B11C03 — Revisión por pares y respuesta](../11-publicacion-cientifica/B11C03-revision-por-pares-y-respuesta.md): qué hacer cuando la objeción llega de un revisor.
- [Solución orientativa de esta clase](../../solutions/B10C02.md). Ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B10C01 · Proyecto integrador tipo magíster](B10C01-proyecto-integrador-tipo-magister.md) | [Bloque 10](README.md) · [Índice](../INDEX.md) | [B10C03 · Programa posdoctoral orientativo →](B10C03-programa-posdoctoral-orientativo.md) |
<!-- /nav -->
