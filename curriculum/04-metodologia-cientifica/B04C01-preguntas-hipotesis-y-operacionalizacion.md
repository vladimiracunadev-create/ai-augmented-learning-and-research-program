<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C06 · Autoexplicación y enseñar a otros](../03-metodologias-de-aprendizaje/B03C06-autoexplicacion-y-ensenar-a-otros.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C02 · Revisión del estado del arte →](B04C02-revision-del-estado-del-arte.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B04C01 — Preguntas, hipótesis y operacionalización

Bloque: Metodología científica · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Convertir curiosidad en variables observables.

## Concepto y glosario
Una variable operacional tiene una regla de medición; una hipótesis relaciona variables de modo contrastable.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Una coordinadora de un curso introductorio de estadística observa que quienes estudian con un tutor socrático dicen «entender mejor». Tiene un semestre, dos secciones y presupuesto para una sola comparación. El departamento le pide una respuesta antes de decidir si extiende la tutoría a todo el curso.

Su primera versión de la pregunta es «¿sirve la tutoría socrática?». Con esa redacción cualquier resultado le daría la razón: si suben las notas, sirve; si no suben pero la satisfacción es alta, sirve para motivar; si bajan, faltó tiempo de adaptación. La segunda versión es incómoda: «entre estudiantes de primera matrícula, ¿la tutoría socrática reduce las horas necesarias para obtener 80 puntos sobre 100 en la prueba B, sin que la puntuación en una prueba equivalente a los 30 días caiga más de 5 puntos respecto de la sección de comparación?».

La decisión difícil está en lo que esa segunda versión deja fuera. Ya no habla de «entender», que era lo que a ella le interesaba. Si elige un indicador estrecho, podrá equivocarse de manera detectable; si conserva la palabra amplia, no podrá equivocarse nunca. Operacionalizar es pagar ese precio a sabiendas y escribir qué parte del concepto se perdió en el camino.

> 💡 **Ejemplo breve.** ¿La tutoría socrática reduce horas hasta 80 puntos sin disminuir retención a 30 días?

![Cadena de operacionalización y regla de decisión con los números ficticios del ejemplo](../../assets/diagramas/clases/B04C01.svg)

## Conceptos clave en detalle

**Pregunta de investigación.** Interrogante que delimita población, contraste, resultado y periodo. *Definición operacional:* dos personas que la leen por separado describirían la misma tabla de resultados necesaria para contestarla. *Contraejemplo:* «¿cómo afecta la IA a la educación?» admite cientos de tablas distintas y ninguna la cierra.

**Constructo.** Propiedad teórica que no se observa directamente, como comprensión, autonomía o motivación. *Definición operacional:* se declara junto con al menos un indicador y con un aspecto que ese indicador no captura. *Contraejemplo:* llamar «comprensión» al número de mensajes enviados al tutor; alguien perdido puede enviar muchos.

**Variable operacional.** Indicador con instrumento, regla de registro, unidad y momento de medición. *Definición operacional:* otra persona, con tu protocolo y los mismos materiales, obtendría el mismo valor o sabría explicar la diferencia. *Contraejemplo:* «tiempo de estudio» sin decir si cuenta la lectura con el teléfono al lado, quién lo anota ni cuándo se detiene el reloj.

**Hipótesis contrastable.** Enunciado que prohíbe algún resultado posible. *Definición operacional:* antes de ver los datos puedes escribir un valor o un patrón que te obligaría a retirarla. *Contraejemplo:* «la tutoría ayudará a quien esté preparado para aprovecharla», porque todo fracaso se reinterpreta como falta de preparación.

**Confusor.** Variable que influye a la vez en quién recibe la intervención y en el resultado. *Definición operacional:* puedes dibujar una flecha plausible desde ella hacia la exposición y otra hacia el resultado. *Contraejemplo:* el tiempo dedicado *después* de empezar la tutoría puede ser parte del mecanismo (un mediador); «controlarlo» borraría parte del efecto que quieres estimar.

**Criterio de abandono.** Regla escrita de antemano que fija qué resultado cuenta en contra. *Definición operacional:* contiene un umbral y una acción. *Contraejemplo:* «revisaremos la hipótesis si los datos no acompañan» no tiene umbral.

## Desarrollo

### De la curiosidad a la pregunta

Un procedimiento útil tiene cuatro pasadas. Primero escribe la curiosidad tal como la dirías en una conversación. Luego subraya cada sustantivo abstracto y pregúntate qué verías en el mundo si estuviera presente. Después fija el contraste: ¿comparado con qué? Por último, fija el periodo. La mayoría de las preguntas débiles fallan en la tercera pasada, porque «mejora» sin término de comparación es compatible con el simple paso del tiempo.

### La cadena de operacionalización

```mermaid
flowchart LR
    A[Constructo] --> B[Indicador]
    B --> C[Instrumento]
    C --> D[Regla de registro]
    D --> E[Dato]
    E --> F[Regla de decisión]
    A -.lo que se pierde.-> G[Limitación declarada]
    B -.lo que se cuela.-> G
```

Cada flecha es un lugar donde puede romperse la validez. Entre constructo e indicador se pierde alcance (la prueba B no mide capacidad de formular problemas) y se cuela contenido ajeno (la prueba B también mide velocidad de lectura). Entre instrumento y regla de registro aparecen las decisiones que nadie recuerda haber tomado: qué se hace con un intento interrumpido, con quien nunca llega a 80, con quien ya tenía 80 el primer día.

### Indicadores de guardia

Toda variable que se optimiza puede mejorarse a costa de otra. Si el resultado principal es «horas hasta 80 puntos», la forma más barata de ganar es entrenar el formato de la prueba. Por eso el caso incluye un indicador de guardia: la puntuación a los 30 días. Un indicador de guardia no se quiere maximizar; se vigila que no se deteriore más allá de un margen declarado. Elegir ese margen (5 puntos, en el caso) es una decisión sustantiva que se justifica con lo que estarías dispuesto a perder, no con lo que te permita ganar.

### Límites

Operacionalizar no vuelve verdadero a un indicador. Dos equipos pueden medir «autonomía» de manera impecable y estar midiendo cosas diferentes. Además, fijar la hipótesis de antemano no prohíbe explorar: obliga a etiquetar lo encontrado después de mirar los datos como exploratorio y a contrastarlo con datos nuevos. Y hay trabajos valiosos, como la construcción de categorías en investigación cualitativa, donde cerrar variables demasiado pronto destruiría el objeto de estudio.

## Ejemplo trabajado paso a paso

Todos los datos siguientes son **ficticios** y sirven solo para practicar la regla de decisión.

1. **Hipótesis.** La sección con tutoría alcanzará 80 puntos con al menos un 15 % menos de horas, y su media a los 30 días no será inferior en más de 5 puntos.
2. **Criterio de abandono.** Se retira la recomendación de extender la tutoría si la reducción es menor de 15 % *o* si la pérdida a 30 días supera 5 puntos.
3. **Regla para censurados.** Quien no llega a 80 en 40 horas se reporta aparte, por sección; no se borra.
4. **Datos.** Entre quienes llegaron, horas en comparación: 20, 24, 26, 30 (media 25). Horas con tutoría: 16, 19, 21, 24 (media 20).
5. **Resultado principal.** Reducción relativa: (25 − 20) / 25 = 20 %. Supera el umbral de 15 %.
6. **Guardia.** Media a los 30 días: 78 en comparación y 70 con tutoría. Pérdida: 8 puntos. Supera el margen de 5.
7. **Aplicar la regla.** La conjunción falla. La conclusión no es «la tutoría funciona con matices», sino «con esta implementación no se cumple el criterio para extenderla».
8. **Declarar el alcance.** Cuatro personas por sección que llegaron al criterio no permiten inferir un efecto; las secciones no se asignaron al azar; falta reportar cuántas personas quedaron censuradas. El protocolo sirvió para impedir que el 20 % se presentara solo.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que distinguir por adelantado entre predicción y hallazgo posterior cambia lo que un resultado puede justificar; es el argumento central a favor del prerregistro (Nosek et al., 2018). También tiene una larga tradición la idea de que el progreso se acelera cuando se formulan hipótesis alternativas y se diseñan observaciones capaces de excluir alguna (Platt, 1964), aunque Platt escribe como alegato metodológico y no como ensayo empírico.

**Sostiene con reservas** que prerregistrar mejore por sí solo la calidad de un estudio. Un plan vago deja intacta la flexibilidad analítica, y un plan preciso sobre un indicador malo produce una respuesta precisa a la pregunta equivocada.

**No sostiene** que exista una operacionalización neutral. Elegir horas hasta un umbral favorece intervenciones que aceleran; elegir retención a largo plazo favorece otras. Tampoco sostiene que la tutoría socrática tenga el efecto del caso: los números del ejemplo son inventados.

## Laboratorio guiado
Define población, intervención, comparación, resultado y periodo; anota posibles confusores.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Propón una observación que contradiga tu hipótesis.

## Producto evaluable
Protocolo con pregunta y variables.

## Verificación
- ¿El producto cumple el objetivo «convertir curiosidad en variables observables»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica cada enunciado como pregunta descriptiva, explicativa o causal y di qué falta para que sea contestable: (a) «¿se usa mucho el foro?»; (b) «¿el foro mejora las notas?»; (c) «¿por qué el foro se vacía en la semana 6?».

<details><summary>Solución</summary>

(a) Descriptiva; faltan unidad y periodo: por ejemplo, mensajes por matriculado y semana durante el semestre. (b) Causal; faltan contraste, población y medida de «notas», además de atender a que quien ya rinde más puede participar más. (c) Explicativa; faltan explicaciones rivales concretas (una entrega en otra asignatura, abandono previo, cambio de reglas) y la observación que distinguiría unas de otras.

</details>

**Ejercicio 2 (intermedio).** Operacionaliza «persistencia ante un problema difícil» de dos maneras distintas. Para cada una, indica qué se pierde y qué se cuela. Después construye una persona imaginaria que puntúe alto en una y bajo en la otra.

<details><summary>Solución</summary>

Opción A: minutos trabajando en un problema sin solución conocida antes de cerrarlo; pierde la calidad del esfuerzo y se cuela la disponibilidad de tiempo. Opción B: número de estrategias cualitativamente distintas intentadas, según una pauta de codificación; pierde el trabajo sostenido sobre una sola estrategia y se cuela el conocimiento previo. Alguien que repite el mismo cálculo durante 50 minutos puntúa alto en A y bajo en B. Si ambos órdenes pueden invertirse, no son medidas intercambiables del constructo.

</details>

**Ejercicio 3 (avanzado).** Un equipo escribe: «Hipótesis: el resumen automático de lecturas mejora el aprendizaje. Criterio de éxito: mejora en al menos uno de seis indicadores». Explica por qué el criterio es débil con una cuenta, suponiendo de forma simplificada seis contrastes independientes, sin efecto real y cada uno con probabilidad 0,05 de dar un falso positivo. Reescribe el criterio.

<details><summary>Solución</summary>

La probabilidad de que ninguno dé positivo es 0,95⁶ ≈ 0,735, de modo que la de «al menos un éxito» sin efecto real es cerca de 26,5 %. El criterio convierte un umbral nominal de 5 % en uno de más de uno de cada cuatro. Reescritura: un resultado principal nombrado (por ejemplo, puntuación en prueba de transferencia a los 30 días), un margen mínimo relevante, un indicador de guardia y los otros indicadores etiquetados como exploratorios. Los indicadores reales suelen estar correlacionados, así que la cifra exacta cambiaría.

</details>

## Errores frecuentes

- **Elegir el indicador porque el dato ya existe.** La disponibilidad no dice nada sobre la relación con el constructo; después se interpreta el clic como si fuera aprendizaje.
- **Escribir el umbral después de mirar los datos.** El umbral se desplaza hasta donde cayó el resultado y la hipótesis deja de prohibir nada.
- **Borrar a quien no alcanzó el criterio.** En medidas de «tiempo hasta», eliminar a quien nunca llega premia a la intervención que más gente expulsa.
- **Controlar mediadores como si fueran confusores.** Ajustar por algo que la intervención produce puede eliminar el efecto o introducir sesgo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Pregunta | Sin contraste o sin periodo | Población, contraste, resultado y periodo explícitos | Justifica qué parte del interés original quedó fuera |
| Variables | Constructos sin indicador | Instrumento, unidad y momento definidos | Incluye reglas para faltantes y censurados |
| Contrastabilidad | Ningún resultado la contradice | Umbral de abandono escrito antes de los datos | Añade indicador de guardia con margen justificado |
| Confusores | No se mencionan | Dos confusores con su doble flecha | Distingue confusores de mediadores |
| Trazabilidad | Decisiones implícitas | Versión fechada del protocolo | Registro de cambios con motivo de cada uno |

## Fuentes de apoyo

- Platt, J. R. (1964). *Strong Inference*. Science. [DOI](https://doi.org/10.1126/science.146.3642.347) — Sostiene formular hipótesis que puedan quedar excluidas; lee la descripción del ciclo de hipótesis alternativas.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C. y Mellor, D. T. (2018). *The preregistration revolution*. PNAS. [DOI](https://doi.org/10.1073/pnas.1708274114) — Sostiene la distinción entre predicción y hallazgo posterior; lee la introducción.
- Messick, S. (1995). *Validity of psychological assessment: Validation of inferences from persons' responses and performances as scientific inquiry into score meaning*. American Psychologist. [DOI](https://doi.org/10.1037/0003-066X.50.9.741) — Respalda la cautela entre constructo e indicador; lee la parte sobre infrarrepresentación del constructo y varianza irrelevante.

## Para seguir

- Antes: [B01C01 · Epistemología y conocimiento](../01-fundamentos-y-cognicion/B01C01-epistemologia-y-conocimiento.md), para la distinción entre evidencia, creencia e inferencia.
- Después: [B04C02 · Revisión del estado del arte](B04C02-revision-del-estado-del-arte.md), para comprobar si la pregunta ya fue contestada, y [B04C03 · Diseño y análisis](B04C03-diseno-y-analisis-de-investigacion.md), para elegir cómo contestarla.
- Solución orientativa de la prueba de autonomía: [B04C01](../../solutions/B04C01.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C06 · Autoexplicación y enseñar a otros](../03-metodologias-de-aprendizaje/B03C06-autoexplicacion-y-ensenar-a-otros.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C02 · Revisión del estado del arte →](B04C02-revision-del-estado-del-arte.md) |
<!-- /nav -->
