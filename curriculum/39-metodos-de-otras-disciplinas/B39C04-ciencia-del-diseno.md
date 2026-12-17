<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B39C03 · Investigación-acción](B39C03-investigacion-accion.md) | [Bloque 39](README.md) · [Índice](../INDEX.md) | [B39C05 · Investigación en ingeniería →](B39C05-investigacion-en-ingenieria.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B39C04 — Ciencia del diseño

Bloque: Métodos de otras disciplinas · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Planificar una investigación que construye un artefacto para resolver un problema y lo evalúa de manera que deje conocimiento útil para otros.

## Concepto y glosario
La **ciencia del diseño** (en inglés, *design science research*) es una forma de investigar en la que construyes algo para resolver un problema y aprendes, de manera controlada y comunicable, al construirlo y al ponerlo a prueba. No pregunta solo «¿cómo es esto?», sino también «¿qué habría que hacer para que esto funcione mejor, y funciona?».

Cinco términos que vas a usar todo el tiempo:

- **Artefacto:** lo que construyes. Puede ser un programa, pero también un vocabulario, un modelo, un procedimiento o una plantilla.
- **Requisito:** una condición que el artefacto debe cumplir para que cuente como solución.
- **Línea base:** cómo se resuelve el problema hoy, sin tu artefacto. Es contra lo que te comparas.
- **Evaluación:** el conjunto de pruebas con que muestras si el artefacto cumple, cuánto y en qué condiciones.
- **Principio de diseño:** la lección general que otra persona podría aplicar a otro artefacto («cuando ocurre X y quieres Y, conviene Z, porque…»).

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Elige algo construido para resolver un problema (una planilla, un formulario) y escribe en una página cuál era el problema, qué se hacía antes, qué requisitos debía cumplir y qué observación te convencería de que **no** sirvió. Si no puedes escribir lo último, todavía no tienes una evaluación.

Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pídele que ataque tu plan de evaluación antes de pedirle que lo redacte, verifica cada referencia que te dé y registra el aporte humano.

![Proceso de ciencia del diseño en seis actividades: problema, objetivos, diseño y desarrollo, demostración, evaluación y comunicación, con una flecha de retorno desde la evaluación hacia el diseño](../../assets/diagramas/clases/B39C04.svg)

## Caso de apertura

Camila estudia un magíster en informática y su familia riega con agua de un canal compartido por 42 parceleros. Cada temporada hay discusiones por turnos duplicados o avisados tarde. Ella programa en dos fines de semana un asistente de mensajería que registra los turnos, se lo muestra a tres regantes, les encanta y le escribe a su profesora: «Ya tengo la tesis» (personas y caso ficticios).

La profesora contesta con cuatro preguntas. ¿Cuántos turnos fallan hoy? ¿Qué tendría que pasar para que digas que tu asistente no sirve? ¿Cómo sabes que mejoró por el asistente y no porque llovió más? Y si funciona, ¿qué aprende alguien que no riega en ese canal? Camila tiene una buena demostración. Le falta la investigación.

> 💡 **Ejemplo breve.** Construir un puente de tallarines que aguanta un libro es ingeniería escolar. Construir cinco variando una sola cosa, cargarlos hasta que cedan y explicar por qué la triangulación resistió más ya se parece a investigar diseñando.

## Conceptos clave en detalle

**Artefacto.** Hevner, March, Park y Ram (2004) distinguen **constructos** (vocabulario), **modelos** (representaciones), **métodos** (procedimientos) e **instanciaciones** (implementaciones que funcionan). *Definición operacional:* nombra cuál es tu aporte principal. *Contraejemplo:* decir «mi artefacto es un bot» cuando lo nuevo es la regla para reasignar un turno perdido, que es un método.

**Evaluación.** Demostrar con rigor la utilidad, la calidad y la eficacia del artefacto. *Definición operacional:* por cada requisito, una medida, una línea base, un umbral fijado antes y un método. *Contraejemplo:* «los usuarios dijeron que les gustó».

**Demostración frente a evaluación.** Peffers, Tuunanen, Rothenberger y Chatterjee (2007) las ponen como actividades separadas: una muestra que el artefacto puede resolver un caso; la otra mide qué tan bien lo resuelve frente a los objetivos. *Contraejemplo:* presentar el video de un aviso enviado como evidencia de que bajaron los turnos fallidos.

**Contribución de conocimiento.** Lo que queda cuando el artefacto deje de usarse. *Definición operacional:* una proposición que otra persona pueda aplicar o refutar en otro contexto. *Contraejemplo:* «se desarrolló una plataforma innovadora».

## Desarrollo

### Dos referencias que conviene no confundir

El artículo de Hevner y colaboradores (2004), escrito para sistemas de información, responde **qué debe cumplir** un trabajo de ciencia del diseño. Propone siete guías:

| Guía | Pregunta que te hace |
|---|---|
| 1. Diseño como artefacto | ¿Produces un constructo, modelo, método o instanciación viable? |
| 2. Relevancia del problema | ¿El problema le importa a alguien y es real? |
| 3. Evaluación del diseño | ¿Demostraste utilidad, calidad y eficacia con métodos adecuados? |
| 4. Contribuciones | ¿Qué aportas, de forma clara y verificable? |
| 5. Rigor | ¿Usaste métodos rigurosos para construir y para evaluar? |
| 6. Diseño como búsqueda | ¿Exploraste alternativas dentro de las restricciones del entorno? |
| 7. Comunicación | ¿Lo entienden tanto quien lo implementaría como quien decide usarlo? |

Los propios autores advierten que no deben aplicarse de memoria ni como lista obligatoria: hay que juzgar cómo corresponde cada una a tu proyecto.

El artículo de Peffers y colaboradores (2007) responde **en qué orden trabajar**. Su metodología, conocida como DSRM por su sigla en inglés, tiene seis actividades:

1. Identificación y motivación del problema.
2. Definición de los objetivos de una solución.
3. Diseño y desarrollo.
4. Demostración.
5. Evaluación.
6. Comunicación.

Es un modelo de proceso *nominal*, una secuencia de referencia: en la práctica se vuelve atrás. Usa a Peffers para armar el cronograma y a Hevner para auditar el resultado.

### Elegir cómo evaluar

Hevner y colaboradores agrupan los métodos de evaluación en cinco familias. Esta tabla las traduce al caso del canal.

| Familia | En el caso de Camila |
|---|---|
| Observacional (caso, campo) | Seguir una temporada de riego con el asistente |
| Analítica (estática, arquitectura, optimización) | Revisar si la regla puede dar dos turnos a la misma hora |
| Experimental (experimento, simulación) | Simular mil temporadas con cortes de agua aleatorios |
| Pruebas (caja negra, caja blanca) | Probar que un mensaje mal escrito no borre un turno |
| Descriptiva (argumento, escenarios) | Recorrer por escrito qué pasa si un regante no tiene señal; es débil si va sola |

Una tesis razonable combina dos o tres. Lo decisivo es que cada afirmación de tus conclusiones tenga detrás una familia capaz de sostenerla.

### Cuándo y dónde evaluar

Venable, Pries-Heje y Baskerville (2016) ordenan las evaluaciones con dos ejes. El primero es el propósito: **formativa**, para mejorar el artefacto, o **sumativa**, para juzgarlo. El segundo es el entorno: **artificial** (laboratorio, simulación, datos preparados) o **naturalista** (personas reales, con su problema real, en su contexto). De ahí salen cuatro situaciones:

| | Artificial | Naturalista |
|---|---|---|
| **Formativa** | Pruebas con turnos inventados para encontrar errores | Una semana con cinco regantes para corregir los mensajes |
| **Sumativa** | Simulación final contra la línea base | Una temporada completa con todo el canal |

Se avanza de lo barato y reversible a lo caro y expuesto, porque un error del asistente puede dejar un huerto sin agua en enero. El plan incluye una **regla de retirada** (cuándo se vuelve al método anterior) y, si participan personas, revisión ética ([B34C01](../34-investigar-con-personas-en-chile/B34C01-comites-de-etica.md)).

### ¿Es investigación o es desarrollo?

Gregor y Hevner (2013) proponen ubicar la contribución según dos preguntas: cuán conocido es el problema y cuán conocida es la solución.

| | Problema conocido | Problema nuevo |
|---|---|---|
| **Solución nueva** | **Mejora:** algo mejor para un problema conocido | **Invención:** solución nueva para un problema nuevo |
| **Solución conocida** | **Diseño rutinario:** aplicar lo que ya se sabe; por lo general no es contribución de investigación | **Exaptación:** llevar una solución conocida a un problema nuevo |

Si es una mejora, compara contra lo mejor disponible; si es una exaptación, explica qué hubo que cambiar para que la solución viajara. El diseño rutinario puede ser un excelente trabajo profesional sin ser una tesis de investigación. Y si tu centro es cambiar una práctica junto con quienes la viven, revisa [B39C03](B39C03-investigacion-accion.md).

### Dónde ayuda la IA

Abarata la construcción y por eso mueve el cuello de botella hacia la evaluación. Sirve para generar casos de prueba y buscar modos de falla. No sirve como usuario: preguntarle a un modelo «¿le serviría esto a un regante de 68 años?» produce texto verosímil y cero evidencia.

## Ejemplo trabajado paso a paso

Rehagamos la tesis de Camila. Todas las cifras son **ficticias**.

1. **Problema.** Con autorización de la asociación, revisa el cuaderno del celador de la temporada anterior: de 600 turnos, 78 terminaron en reclamo por duplicación o aviso tardío. Esa es la línea base: 13%.
2. **Objetivos y requisitos.** Antes de escribir más código, fija tres. R1: los turnos con reclamo bajan a 7% o menos. R2: el celador dedica a coordinar no más tiempo que hoy, medido en minutos por semana. R3: quien no usa teléfono inteligente conserva su turno en iguales condiciones. El tercero cambió el diseño: apareció una planilla impresa semanal.
3. **Alternativas.** Compara tres: el asistente de mensajería, una planilla pública en la sede y una simple regla de confirmación telefónica el día anterior. Incluir la opción barata la protege de atribuirle a la tecnología lo que consigue una norma.
4. **Contribución esperada.** La ubica como mejora y declara la búsqueda bibliográfica que lo respalda.
5. **Plan de evaluación**, escrito antes de recoger datos:

   | Episodio | Tipo | Pregunta | Método | Criterio para seguir |
   |---|---|---|---|---|
   | E1 | Formativa, artificial | ¿Puede asignar dos turnos a la vez? | Pruebas funcionales y 200 secuencias de mensajes | Cero duplicaciones |
   | E2 | Formativa, naturalista | ¿Se entienden los avisos? | Dos semanas con 6 regantes, en paralelo al método actual | Celador y regantes aceptan continuar |
   | E3 | Sumativa, naturalista | ¿Se cumplen R1, R2 y R3? | Una temporada en dos de los cuatro ramales del canal; los otros dos siguen igual | Los tres requisitos |

6. **Regla de retirada.** Si en una misma semana tres regantes quedan sin agua por un error atribuible al asistente, se vuelve al cuaderno.
7. **Resultado.** En los ramales con asistente, los reclamos fueron 24 de 300 turnos (8%); en los otros, 36 de 300 (12%). R2 y R3 se cumplieron. R1, no: 8% es mayor que 7%.
8. **Leerlo sin maquillar.** Hay una diferencia de 4 puntos en la dirección esperada. Con solo dos ramales por condición, que no fueron asignados al azar, no puede atribuirse con seguridad al asistente. Y el umbral era 7: Camila informa que no se alcanzó, en vez de moverlo a 8.
9. **Extraer y comunicar el principio.** Al revisar los 24 reclamos, 17 ocurrieron después de un cambio de caudal. Formula: «en coordinación de recursos cuya disponibilidad cambia después de asignados, el aviso debe activarse por el cambio y no solo por el calendario». Lo comunica como hipótesis de diseño, originada en los datos: necesita otro ciclo.
## Qué sostiene la evidencia y qué no

Las siete guías, las seis actividades, los ejes de FEDS y el marco de contribuciones están en los artículos citados. Son **marcos propuestos y muy usados en sistemas de información**; no prueban que seguirlos produzca mejores tesis, y su traslado a educación, salud o arquitectura se discute. El caso del canal es inventado: no es evidencia sobre asistentes de mensajería ni sobre riego.

## Ejercicios graduados

**Básico.** Clasifica cada aporte como constructo, modelo, método o instanciación: (a) una taxonomía de cinco tipos de retraso en obras municipales; (b) un protocolo de ocho pasos para migrar un archivo de fichas en papel; (c) una aplicación que aplica ese protocolo; (d) un diagrama que relaciona tipos de retraso con etapas de la obra.

<details><summary>Solución</summary>

(a) Constructos: aporta vocabulario. (b) Método: es un procedimiento. (c) Instanciación: es una implementación que funciona. (d) Modelo: relaciona constructos entre sí. Fíjate en que (b) y (c) se evalúan distinto: que la aplicación funcione no muestra que el protocolo sea bueno en manos de otra persona.

</details>

**Intermedio.** Una tesis ficticia concluye: «El sistema de fichas digitales mejora la atención en la biblioteca, pues 14 de 15 bibliotecarias lo calificaron con 4 o 5 estrellas tras una demostración de 20 minutos». Identifica qué falta y propón una evaluación mínima.

<details><summary>Solución</summary>

Hubo una demostración y se midió agrado; se concluyó sobre la atención. Faltan línea base, una medida del resultado afirmado (por ejemplo, minutos por préstamo o fichas con errores), uso real y un umbral previo. Evaluación mínima: medir dos semanas con el procedimiento actual, fijar qué cambio importaría, usar el sistema en tareas reales con una regla de retirada y comparar, declarando qué otras cosas cambiaron en ese período. El agrado puede informarse, pero como agrado.

</details>

**Avanzado.** En el caso de Camila, alguien propone: «Junta los resultados de E2 y E3; así tienes más turnos y quizá el porcentaje baje de 7». Explica qué está mal y qué sí podría hacerse con los datos de E2.

<details><summary>Solución</summary>

E2 fue formativa: se usó para modificar el artefacto, con regantes dispuestos y con el método antiguo funcionando en paralelo. El artefacto de E2 no es el de E3 y las condiciones tampoco. Sumarlos después de conocer el resultado, y por el efecto que tendría sobre el umbral, es elegir los datos según la conclusión ([B26C04](../26-metaciencia-y-transformacion-del-sistema-academico/B26C04-practicas-cuestionables-de-investigacion.md)). Con E2 sí puede documentar qué falló, qué cambió en el diseño y por qué: esa trazabilidad es parte del aporte.

</details>

## Errores frecuentes

1. **Empezar por la tecnología.** «Quiero hacer algo con agentes» invierte el orden: primero el problema documentado, después la forma del artefacto.
2. **Confundir demostración con evaluación.** Que funcione una vez delante de ti muestra que es posible; no muestra cuánto sirve.
3. **Fijar los requisitos al final.** Si escribes qué debía cumplir después de ver qué cumple, siempre tendrás éxito y nunca sabrás nada.
4. **No extraer nada transferible.** Si la tesis solo dice cómo está hecho el artefacto, es documentación técnica. Falta la proposición que otra persona pueda usar o contradecir.

## Prueba de autonomía
Un estudiante ficticio de arquitectura quiere hacer su tesis construyendo una guía ilustrada para que familias de campamentos revisen por sí mismas la seguridad de sus instalaciones eléctricas. Sin IA, escribe: tipo de artefacto, línea base, tres requisitos con umbral, dos episodios de evaluación (uno formativo y uno sumativo), el principal riesgo para las personas con su regla de retirada y una frase que podría ser su contribución de conocimiento.

## Producto evaluable
Plan de ciencia del diseño de dos páginas para un problema tuyo: problema documentado, tipo de artefacto, requisitos con umbrales fijados antes, al menos una alternativa, matriz de evaluación, regla de retirada y contribución esperada.

## Verificación
- ¿El producto cumple el objetivo «planificar una investigación que construye un artefacto y lo evalúa dejando conocimiento útil para otros»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Lee la descripción de las siete guías en Hevner y colaboradores (2004) y audita con ellas una tesis de tu facultad que haya construido algo. Registra, por guía, la página donde la tesis la atiende o la ausencia. Luego elige la ausencia más grave y diseña el episodio de evaluación que la corregiría. Si estás en ruta avanzada, solicita revisión independiente del plan.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Problema | Se infiere de la solución | Documentado, con línea base | Medido con fuente y fecha, y validado con quienes lo viven |
| Artefacto | «Una plataforma» | Nombra su tipo y sus requisitos | Compara alternativas, incluida una barata |
| Evaluación | Demostración u opiniones | Medida, línea base y umbral previos | Secuencia formativa y sumativa con regla de retirada |
| Contribución | Describe lo construido | Formula una lección transferible | Delimita dónde valdría y qué la refutaría |
| Honestidad | Ajusta los umbrales al resultado | Informa lo que no se cumplió | Usa el incumplimiento para formular el ciclo siguiente |

## Fuentes de apoyo

- Hevner, A. R., March, S. T., Park, J. y Ram, S. (2004). *Design science in information systems research*. MIS Quarterly, 28(1), 75-106. [https://doi.org/10.2307/25148625](https://doi.org/10.2307/25148625) — Las siete guías (tabla 1) y las familias de evaluación (tabla 2).
- Peffers, K., Tuunanen, T., Rothenberger, M. A. y Chatterjee, S. (2007). *A design science research methodology for information systems research*. Journal of Management Information Systems, 24(3), 45-77. [https://doi.org/10.2753/MIS0742-1222240302](https://doi.org/10.2753/MIS0742-1222240302) — El proceso de seis actividades.
- Gregor, S. y Hevner, A. R. (2013). *Positioning and presenting design science research for maximum impact*. MIS Quarterly, 37(2), 337-355. [https://doi.org/10.25300/MISQ/2013/37.2.01](https://doi.org/10.25300/MISQ/2013/37.2.01) — Cómo ubicar y redactar la contribución.
- Venable, J., Pries-Heje, J. y Baskerville, R. (2016). *FEDS: a framework for evaluation in design science research*. European Journal of Information Systems, 25(1), 77-89. [https://doi.org/10.1057/ejis.2014.36](https://doi.org/10.1057/ejis.2014.36) — Para diseñar la estrategia de evaluación.

## Para seguir

- [B39C03 — Investigación-acción](B39C03-investigacion-accion.md): intervenir cuando el centro es la práctica y no el artefacto.
- [B39C05 — Investigación en ingeniería](B39C05-investigacion-en-ingenieria.md): medir el desempeño de lo que construiste.
- [B16C01 — Piloto y verificación de instrumentos](../16-validacion-del-programa/B16C01-piloto-y-verificacion-de-instrumentos.md): probar en pequeño antes de evaluar en grande.
- [Solución orientativa de esta clase](../../solutions/B39C04.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B39C03 · Investigación-acción](B39C03-investigacion-accion.md) | [Bloque 39](README.md) · [Índice](../INDEX.md) | [B39C05 · Investigación en ingeniería →](B39C05-investigacion-en-ingenieria.md) |
<!-- /nav -->
