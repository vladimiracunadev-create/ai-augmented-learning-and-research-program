<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C06 · Control de versiones para investigación](../07-laboratorios/B07C06-control-de-versiones-para-investigacion.md) | [Bloque 08](README.md) · [Índice](../INDEX.md) | [B08C02 · Defensa oral y revisión →](B08C02-defensa-oral-y-revision.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B08C01 — Rúbricas y anclajes

Bloque: Evaluación · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Calificar evidencias de manera explícita.

## Concepto y glosario
Una rúbrica separa criterios y niveles observables; consistencia entre evaluadores requiere calibración.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso introductorio
Una aplicación funciona pero no explica decisiones: aplicación alta, comunicación baja.

## Laboratorio guiado
Ejecuta assess, ajusta la rúbrica a tu proyecto y pide valoración independiente con evidencias.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Puntajes por criterio de un proyecto ficticio: supera 80 en el agregado y queda pendiente por métodos bajo el mínimo de 75](../../assets/diagramas/clases/B08C01.svg)

## Caso de apertura

Dos docentes revisan el mismo proyecto final: un analizador de encuestas que funciona, con código limpio y un informe de media página que no explica por qué se excluyeron 40 respuestas. Ella le pone 90 porque «resuelve el problema». Él le pone 55 porque «no se puede confiar en algo que borra datos sin decir por qué». La estudiante pide saber cuál es su nota y qué tendría que cambiar.

Promediar a 72 cerraría la discusión y no le serviría a nadie: no le dice qué corregir y oculta que los dos vieron cosas verdaderas. La decisión difícil es convertir ese desacuerdo en criterios separados, con niveles que otra persona pueda aplicar mirando el trabajo, y decidir además si hay alguna falla que ninguna fortaleza debe poder compensar.

## Conceptos clave en detalle

**Criterio.** Dimensión del desempeño que se juzga por separado. *Definición operacional:* se le puede asignar un nivel sin conocer el nivel asignado a los otros. *Contraejemplo:* «calidad general del proyecto» contiene todos los demás y devuelve la impresión global con otro nombre.

**Nivel observable.** Descripción de lo que se ve en el trabajo cuando está en ese punto de la escala. *Definición operacional:* dos personas pueden señalar la página, línea o minuto que justifica el nivel. *Contraejemplo:* «muestra una comprensión profunda» nombra un estado mental y no indica qué buscar.

**Anclaje.** Ejemplo real o construido de un trabajo que ilustra un nivel. *Definición operacional:* un fragmento guardado junto a la rúbrica, con la explicación de por qué es ese nivel y no el contiguo. *Contraejemplo:* mostrar solo el mejor trabajo del año; enseña a reconocer la excelencia y no ayuda en la frontera entre suficiente e insuficiente, que es donde se discute.

**Ponderación.** Peso de cada criterio en un puntaje agregado. *Definición operacional:* números declarados antes de calificar, que suman un total conocido. *Contraejemplo:* decidir que la comunicación «pesa mucho» después de leer un informe mal escrito.

**Condición no compensable.** Requisito que debe cumplirse con independencia del puntaje agregado. *Definición operacional:* se evalúa como compuerta, con su propia evidencia, y puede dejar pendiente un trabajo de puntaje alto. *Contraejemplo:* dar a la integridad de los datos un peso del 10%; permitiría aprobar con datos fabricados si el resto es brillante.

## Desarrollo

### Analítica, holística o lista de cotejo

| Formato | Produce | Sirve cuando | Falla cuando |
|---|---|---|---|
| Holística | Un nivel global | Hay que ordenar muchos trabajos rápido | Hay que decir qué corregir |
| Analítica | Un nivel por criterio | Hay devolución formativa | Los criterios se solapan y se cuenta dos veces lo mismo |
| Lista de cotejo | Presente o ausente | Requisitos verificables | La diferencia relevante es de calidad |

Lo habitual en un proyecto de investigación es combinar: compuertas en forma de lista para lo no negociable y rúbrica analítica para lo graduable.

### Cómo se escribe un nivel

El método que mejor funciona va de los trabajos a las palabras. Reúne cinco o seis producciones, ordénalas sin rúbrica, y luego pregúntate qué tiene la tercera que le falta a la cuarta. Esa diferencia, dicha con un verbo observable, es el descriptor. Comprueba después tres cosas: que los niveles contiguos se distingan por algo más que adverbios («explica bien» frente a «explica muy bien» no es una distinción); que cada descriptor hable de una sola cosa; y que un trabajo largo no suba de nivel por ser largo.

Con asistentes de IA aparece un riesgo específico: la fluidez es barata. Si tus descriptores premian redacción ordenada, terminología correcta o estructura convencional, un texto generado puede obtener el nivel alto sin que su autor entienda nada. Ancla los niveles altos en decisiones justificadas, casos límite resueltos y errores encontrados.

### Qué hace el agregado

Una suma ponderada es compensatoria: puntos altos en un criterio cubren puntos bajos en otro. El comando `assess` de este repositorio muestra la alternativa mixta. Calcula un puntaje ponderado con nueve criterios de pesos declarados y, por separado, informa pendientes: exige un mínimo de 75 en métodos, reproducibilidad y autonomía para los niveles avanzado y doctoral, y requiere evidencia declarada de integridad. No verifica que la evidencia sea auténtica; eso sigue siendo trabajo humano.

### Calibrar antes de usar

Una rúbrica recién escrita es una hipótesis sobre cómo calificarán otros. Se prueba entregando los mismos tres trabajos a dos personas, que califican sin hablar entre sí, anotan la evidencia de cada nivel y recién después comparan. Cada desacuerdo se clasifica: descriptor ambiguo (se reescribe), evidencia que una persona no vio (se indica dónde buscar) o diferencia legítima de valoración (se decide una regla y se anota). La medición formal de ese acuerdo es el tema de [B08C04](B08C04-calibracion-entre-evaluadores.md).

## Ejemplo trabajado paso a paso

Se evalúa un proyecto ficticio con `assess`, nivel `advanced`.

1. **Niveles por criterio, con evidencia anotada:** conceptual 85, aplicación 95, crítica 80, métodos 70, originalidad 80, experimentación 90, reproducibilidad 90, comunicación 60, autonomía 80.
2. **Pesos declarados en el código:** 15, 10, 15, 15, 15, 10, 10, 5 y 5, en ese orden. Suman 100.
3. **Aporte de cada criterio** (peso × puntaje / 100): 12,75; 9,5; 12; 10,5; 12; 9; 9; 3; 4.
4. **Suma:** 81,75. Supera el mínimo agregado de 80.
5. **Revisión de mínimos:** métodos tiene 70, bajo el umbral de 75. Reproducibilidad (90) y autonomía (80) cumplen.
6. **Compuertas:** supongamos integridad confirmada con referencia a la revisión del repositorio.
7. **Resultado:** estado interno `pendiente`, con un único motivo: «methods menor a 75». El puntaje agregado era suficiente y el trabajo no queda listo.
8. **Devolución:** «Para cerrar, documenta el criterio de exclusión de las 40 respuestas, muestra el resultado con y sin ellas y vuelve a solicitar revisión de métodos». Esa frase es el producto útil; el 81,75 no lo es.

Fíjate en lo que habría ocurrido con solo la suma: aplicación 95 habría pagado el problema de métodos.

## Qué sostiene la evidencia y qué no

La revisión de Jonsson y Svingby (2007) concluye que la puntuación confiable de evaluaciones de desempeño puede mejorar con rúbricas, especialmente si son analíticas, específicas de la tarea y acompañadas de ejemplos o formación de evaluadores, y advierte que la rúbrica por sí sola no garantiza una evaluación válida. Sobre su uso formativo, Panadero y Jonsson (2013) revisan resultados favorables que dependen de cómo se implementan.

No está establecido que exista un número óptimo de criterios o de niveles para todo contexto, ni que los pesos y umbrales de `assess` tengan respaldo empírico: son decisiones de diseño de este programa, discutibles y orientativas. Ningún resultado de esta rúbrica acredita un grado ni equivale a una evaluación institucional.

## Ejercicios graduados

**Básico.** Reescribe como nivel observable: «El estudiante demuestra pensamiento crítico excelente».

<details><summary>Solución</summary>

Por ejemplo: «Identifica al menos una explicación alternativa del resultado, indica qué dato permitiría distinguirla de la propia y ajusta la conclusión a lo que sus datos descartan». Cada cláusula puede buscarse en el texto. Es débil cualquier versión que cambie un adjetivo por otro («pensamiento crítico sólido»).

</details>

**Intermedio.** Un trabajo obtiene 100 en todos los criterios de `assess` excepto reproducibilidad, donde obtiene 40. Nivel `advanced`, integridad confirmada. Calcula el puntaje ponderado y di si queda pendiente.

<details><summary>Solución</summary>

Reproducibilidad pesa 10. Los demás aportan 90 y ella aporta 10 × 40/100 = 4, así que el ponderado es 94. Queda pendiente igual, por «reproducibility menor a 75». Es el caso que justifica los mínimos por criterio: un agregado excelente convive con un resultado que nadie puede rehacer.

</details>

**Avanzado.** Te piden una rúbrica para revisiones bibliográficas hechas con ayuda de IA. Propón una compuerta, dos criterios graduables y el anclaje fronterizo de uno de ellos.

<details><summary>Solución</summary>

Compuerta: toda referencia citada existe y fue abierta por el autor; una referencia inventada deja el trabajo pendiente. Criterio 1: correspondencia entre afirmación y fuente. Criterio 2: tratamiento de evidencia contraria. Anclaje entre «insuficiente» y «logrado» del criterio 1: «El texto afirma que una técnica mejora el aprendizaje y cita un estudio que midió satisfacción» es insuficiente; «afirma que los participantes declararon mayor satisfacción y cita ese mismo estudio» es logrado. La fuente es la misma: cambia el ajuste de la afirmación.

</details>

## Errores frecuentes

1. **Escribir niveles con adverbios.** Traslada el desacuerdo al significado de «adecuadamente».
2. **Criterios solapados.** Si «claridad» y «comunicación» miden lo mismo, ese rasgo pesa el doble sin que nadie lo haya decidido.
3. **Hacer compensable lo no negociable.** Integridad o seguridad dentro de la suma pueden quedar cubiertas por otros puntos.
4. **Cambiar pesos después de ver los trabajos.** Permite producir el orden de resultados que ya se prefería.
5. **Delegar la calificación en un modelo y revisar solo la nota.** Sin comprobar la evidencia citada para cada nivel, no sabes si el juicio se refiere al trabajo.
6. **Tratar el puntaje como la devolución.** Un número no dice qué hacer mañana.

## Prueba de autonomía
Califica un ejemplo nuevo y justifica cada nivel.

## Producto evaluable
Rúbrica, evidencias y discrepancias.

## Verificación
- ¿El producto cumple el objetivo «calificar evidencias de manera explícita»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Separación de criterios | Impresión global desglosada | Criterios independientes | Solapamientos detectados y resueltos |
| Descriptores | Adjetivos y adverbios | Conductas observables | Con anclajes en niveles fronterizos |
| Compuertas | Todo es compensable | Una condición no compensable justificada | Cada compuerta tiene evidencia exigida |
| Evidencia | Nota sin justificación | Cada nivel remite a un lugar del trabajo | Devolución con la siguiente acción concreta |
| Prueba de la rúbrica | No se probó | Aplicada por dos personas | Desacuerdos clasificados y rúbrica revisada |

## Fuentes de apoyo

- Jonsson, A. y Svingby, G. (2007). *The use of scoring rubrics: reliability, validity and educational consequences*. Educational Research Review. [https://doi.org/10.1016/j.edurev.2007.05.002](https://doi.org/10.1016/j.edurev.2007.05.002) — Revisión sobre qué aportan y qué no garantizan las rúbricas; lee la discusión.
- Panadero, E. y Jonsson, A. (2013). *The use of scoring rubrics for formative assessment purposes revisited: a review*. Educational Research Review, 9. [https://doi.org/10.1016/j.edurev.2013.01.002](https://doi.org/10.1016/j.edurev.2013.01.002) — Uso formativo de rúbricas y condiciones de implementación.

## Para seguir

- [B08C02 — Defensa oral y revisión](B08C02-defensa-oral-y-revision.md): cómo obtener evidencia que el producto escrito no muestra.
- [B08C04 — Calibración entre evaluadores](B08C04-calibracion-entre-evaluadores.md): medir si dos personas aplican igual esta rúbrica.
- [B02C03 — Evidencia y niveles avanzados](../02-marco-de-competencias/B02C03-evidencia-y-niveles-avanzados.md): qué cuenta como evidencia para cada nivel del programa.
- [Solución orientativa de esta clase](../../solutions/B08C01.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C06 · Control de versiones para investigación](../07-laboratorios/B07C06-control-de-versiones-para-investigacion.md) | [Bloque 08](README.md) · [Índice](../INDEX.md) | [B08C02 · Defensa oral y revisión →](B08C02-defensa-oral-y-revision.md) |
<!-- /nav -->
