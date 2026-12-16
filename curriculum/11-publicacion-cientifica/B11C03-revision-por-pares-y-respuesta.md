<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11C02 · Replicación y artefactos abiertos](B11C02-replicacion-y-artefactos-abiertos.md) | [Bloque 11](README.md) · [Índice](../INDEX.md) | [B11C04 · Figuras y tablas científicas →](B11C04-figuras-y-tablas-cientificas.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B11C03 — Revisión por pares y respuesta

Bloque: Publicación científica · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Incorporar críticas sin ocultar errores.

## Concepto y glosario
Revisión por pares es evaluación por especialistas; una simulación IA no sustituye una revisión real.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Enviaste un trabajo sobre un clasificador que detecta foros de curso con preguntas sin responder. Reporta 91 % de exactitud. Vuelven dos informes. La revisora 1 escribe una línea que te irrita: «No se reporta ninguna línea base». El revisor 2 pide replicar todo en cinco universidades, algo imposible con tus recursos, y afirma además que no citas un trabajo que sí está citado en tu página 3.

Calculas la línea base esa misma tarde. De 1.000 hilos, 880 estaban respondidos. Un programa que diga siempre «respondido» acierta el 88 %. Tu resultado estrella supera en tres puntos a no hacer nada.

Tienes tres caminos. Responder que la exactitud es la métrica habitual y no tocar el fondo. Cambiar silenciosamente a otra métrica que te favorezca. O escribir: «La revisora tiene razón; añadimos la línea base, el resultado es más modesto y reformulamos la conclusión». El tercero puede costar la aceptación en esta convocatoria. Es también el único que deja un registro del que no tendrás que avergonzarte. Y queda pendiente cómo decirle que no al revisor 2 sin tratarlo como a un adversario.

> 💡 **Ejemplo breve.** Un revisor señala que faltan baselines: responder con análisis adicional o reconocer el límite.

![Matriz de confusión del caso y comparación del clasificador con la línea base mayoritaria](../../assets/diagramas/clases/B11C03.svg)

## Conceptos clave en detalle

**Revisión por pares.** Definición: evaluación de un trabajo por personas con competencia en el área, antes o después de su publicación. Definición operacional: se conocen el proceso, quién decide y qué modalidad se usa (ciega, doble ciega, abierta u otra). Contraejemplo: pedir a un modelo de lenguaje que «actúe como revisor» es un ensayo útil, pero no es revisión por pares ni puede declararse como tal.

**Observación accionable.** Definición: crítica que identifica qué afirmación está en riesgo y qué podría resolverlo. Definición operacional: puedes escribir qué cambio o evidencia la daría por atendida. Contraejemplo: «el trabajo no convence», sin más, requiere primero pedir o inferir el motivo.

**Triaje.** Definición: clasificación de las observaciones según su efecto sobre las conclusiones y la respuesta que merecen. Definición operacional: cada comentario recibe un identificador, una severidad y un estado. Contraejemplo: responder en el orden en que irritan.

**Respuesta trazable.** Definición: contestación que conecta comentario, decisión y cambio. Definición operacional: cita el comentario, dice qué se hizo e indica sección y texto nuevo. Contraejemplo: «hemos mejorado el manuscrito según lo sugerido».

**Desacuerdo fundado.** Definición: rechazo de una petición con razones verificables. Definición operacional: expone por qué no procede o no es factible, ofrece la mejor alternativa y ajusta el alcance de la afirmación si corresponde. Contraejemplo: «creemos que está fuera del alcance», cuando el resumen sigue prometiendo justamente eso.

**Confidencialidad.** Definición: deber de no divulgar manuscritos o informes recibidos en un proceso cerrado. Definición operacional: antes de introducir material en cualquier servicio externo, incluido uno de IA, se comprueba que la política del medio lo permita. Contraejemplo: pegar en un chatbot público el manuscrito que te pidieron revisar.

## Desarrollo

### Leer un informe sin defenderse

La primera lectura se hace sin responder. En la segunda se atomiza: cada petición distinta se vuelve una fila, aunque venga dentro del mismo párrafo. En la tercera se pregunta por cada fila qué tendría que ser cierto para que la persona revisora tenga razón. Muchas veces la observación literal es errónea y el problema subyacente es real: si alguien no vio una cita que estaba, quizá el texto no muestra su relevancia donde hacía falta.

### Triaje en cuatro salidas

```mermaid
flowchart TD
    A[Observación] --> B{¿Afecta a una conclusión?}
    B -->|no| C[Aceptar si es barata; agradecer]
    B -->|sí| D{¿Tiene razón?}
    D -->|sí, y puedo atenderla| E[Aceptar: análisis o cambio]
    D -->|sí, y no puedo| F[Pendiente: reconocer límite y reducir la afirmación]
    D -->|no| G[Rechazar con evidencia y aclarar el texto]
```

La rama que más se olvida es la de «tiene razón y no puedo». No obliga a abandonar el trabajo, pero sí a que la conclusión deje de depender de lo que falta.

### Anatomía de una respuesta

Noble recomienda, entre otras cosas, responder a cada punto de manera completa, cortés y con referencias precisas a los cambios. Una plantilla que funciona tiene cuatro líneas: comentario citado, posición (de acuerdo, de acuerdo en parte, en desacuerdo), acción realizada y localización del texto nuevo. El tono se revisa al final: elimina adverbios defensivos y cualquier frase sobre la competencia de quien revisó.

### No ocultar errores

Durante la revisión a veces descubres un error que nadie señaló. Se informa igual, en un apartado propio de la carta: qué era, cómo se detectó, qué cifras cambian. Si el trabajo ya estaba publicado, los medios suelen tener mecanismos de corrección o retractación; consulta los del medio concreto. Cambiar un resultado entre versiones sin decirlo es la conducta que más daña la confianza.

### Usar IA como ensayo

Con material propio y permitido, una IA puede servir para anticipar objeciones, comprobar que ninguna fila quedó sin respuesta o revisar el tono. Tres límites: tiende a producir críticas genéricas plausibles, puede validar respuestas débiles si le pides confirmación y no conoce el estado real de tu subcampo. Por eso el laboratorio pide, además, una opinión humana independiente. Bourne y Korngreen describen qué se espera de quien revisa; leerlos desde el lado autor ayuda a distinguir una exigencia legítima de una preferencia.

## Ejemplo trabajado paso a paso

Cifras **ficticias**, continuación del caso. La clase positiva es «sin responder».

1. **Matriz de confusión.** 120 hilos sin responder, 880 respondidos. El clasificador marca 90 como sin responder; 60 lo estaban y 30 no.
2. **Conteos.** Verdaderos positivos 60, falsos positivos 30, falsos negativos 60, verdaderos negativos 850.
3. **Exactitud.** (60 + 850) / 1.000 = 91 %.
4. **Línea base.** Decir siempre «respondido»: 880 / 1.000 = 88 %.
5. **Métricas para la clase de interés.** Precisión: 60 / 90 = 66,7 %. Sensibilidad: 60 / 120 = 50 %. La línea base tiene sensibilidad 0 %.
6. **Lectura.** El sistema no es inútil (encuentra la mitad de los hilos desatendidos), pero la exactitud no era la forma honesta de mostrarlo, y deja sin detectar la otra mitad.
7. **Respuesta redactada.**

> R1.1 «No se reporta ninguna línea base». De acuerdo. Añadimos en la tabla 2 la predicción de clase mayoritaria (exactitud 88 %) frente a nuestro modelo (91 %), junto con precisión (66,7 %) y sensibilidad (50 %) para hilos sin responder. Reformulamos el resumen: retiramos «alta exactitud» y describimos el sistema como un filtro parcial que no sustituye la revisión docente.

8. **La petición inviable.** «R2.1. Coincidimos en que la validez en otras universidades no está establecida. No disponemos de datos de cinco instituciones. Hemos acotado título y conclusiones a la institución estudiada y añadido esta prueba como trabajo pendiente».

## Qué sostiene la evidencia y qué no

**Sostiene por aritmética** que la exactitud puede ser alta en clases desbalanceadas sin que el clasificador aporte mucho; el ejemplo lo muestra completo.

**Sostiene como orientación profesional** que responder punto por punto y localizar cada cambio facilita la evaluación; es lo que recomiendan guías como la de Noble, que recogen experiencia y no son ensayos controlados.

**No sostiene** que un trabajo revisado por pares sea correcto. La revisión deja pasar errores y puede rechazar trabajo valioso.

**No sostiene** que atender todas las observaciones mejore un artículo. Algunas peticiones son incompatibles entre sí o ajenas a la pregunta; por eso existe el desacuerdo fundado.

## Laboratorio guiado
Simula revisión, clasifica observaciones y documenta respuestas; solicita opinión humana independiente.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Distingue qué críticas aceptas, rechazas o dejas pendientes.

## Producto evaluable
Carta de respuesta y registro de cambios.

## Verificación
- ¿El producto cumple el objetivo «incorporar críticas sin ocultar errores»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Ejercicios graduados

**Ejercicio 1 (básico).** Atomiza este comentario en observaciones separadas: «La muestra es pequeña, no se explica cómo se anotaron los datos y la figura 2 es ilegible, por lo que dudo de la conclusión sobre estudiantes de primer año».

<details><summary>Solución</summary>

Son cuatro filas: tamaño muestral (afecta a la precisión de la estimación); procedimiento de anotación no descrito (afecta a la credibilidad de la medición); figura 2 ilegible (presentación, barata de corregir); y generalización a primer año (alcance de la conclusión, que puede requerir datos por subgrupo o reducir la afirmación). Responderlas en bloque permitiría arreglar la figura y aparentar que se atendió todo.

</details>

**Ejercicio 2 (intermedio).** Un detector marca 40 ensayos como plagiados; 10 lo estaban. En el corpus hay 500 ensayos, 20 plagiados. Calcula exactitud, línea base mayoritaria, precisión y sensibilidad, y escribe la frase que pondrías en la respuesta.

<details><summary>Solución</summary>

Verdaderos positivos 10, falsos positivos 30, falsos negativos 10, verdaderos negativos 450. Exactitud: 460/500 = 92 %. Línea base «ninguno plagiado»: 480/500 = 96 %. Precisión: 10/40 = 25 %. Sensibilidad: 10/20 = 50 %. Frase: «El detector tiene menor exactitud que la línea base mayoritaria, identifica la mitad de los casos y tres de cada cuatro alertas son falsas; no lo proponemos para decisiones sobre estudiantes».

</details>

**Ejercicio 3 (avanzado).** La revisora A exige eliminar el análisis cualitativo por anecdótico. El revisor B exige duplicarlo porque es lo más valioso. Redacta una respuesta dirigida a la editora en menos de 120 palabras.

<details><summary>Solución</summary>

Ejemplo: «Los informes piden cambios opuestos sobre la sección 5. Creemos que ambas objeciones responden a un mismo defecto: no explicitábamos su función. Proponemos conservar el análisis cualitativo con el papel acotado de generar explicaciones candidatas, describir cómo se seleccionaron los casos incluyendo dos discordantes, y retirar de la discusión toda inferencia de frecuencia basada en ellos. El detalle pasa a material suplementario. Si la edición prefiere otra solución, la adoptaremos». La clave es hacer visible el conflicto, proponer una resolución con razones y dejar la decisión a quien corresponde.

</details>

## Errores frecuentes

1. **Contestar al tono.** Un informe áspero puede contener la objeción que salva el trabajo. Se responde al contenido.
2. **Conceder en la carta y no en el artículo.** Se admite el límite en privado y el resumen queda intacto. Los lectores solo verán el resumen.
3. **Cambiar de métrica sin mostrar la anterior.** Parece mejora y funciona como ocultamiento. Se reportan ambas y se explica.
4. **Aceptar todo.** Ceder a peticiones erróneas introduce errores nuevos firmados por ti.
5. **Declarar resuelto lo pendiente.** «Atendido» cuando solo se añadió una frase sobre trabajo futuro. El estado correcto es pendiente, con alcance reducido.
6. **Presentar una simulación con IA como revisión externa.** Atribuye al trabajo un control que no tuvo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Triaje | Comentarios en bloque | Filas con severidad y estado | Identifica el problema subyacente a críticas mal formuladas |
| Evidencia nueva | Solo argumentos | Análisis pedido y reportado | Incluye resultados desfavorables y errores hallados por cuenta propia |
| Desacuerdos | Ausentes o defensivos | Razonados | Con alternativa y ajuste del alcance |
| Trazabilidad | «Se mejoró el texto» | Sección y texto nuevo por punto | Un tercero verifica cada cambio en minutos |
| Independencia | Solo simulación con IA | Opinión humana solicitada | Discrepancias entre simulación y revisión humana analizadas |

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Fuentes de apoyo

- Noble, W. S. (2017). *Ten simple rules for writing a response to reviewers*. PLOS Computational Biology. [DOI](https://doi.org/10.1371/journal.pcbi.1005730) — Sostiene la anatomía de la carta; lee las reglas sobre completitud y localización de cambios.
- Bourne, P. E. y Korngreen, A. (2006). *Ten Simple Rules for Reviewers*. PLoS Computational Biology. [DOI](https://doi.org/10.1371/journal.pcbi.0020110) — Muestra el proceso desde quien revisa; útil para distinguir exigencias legítimas de preferencias.

## Para seguir

- [B11C01 — Escritura científica](B11C01-escritura-cientifica.md): calibración de verbos, que se reutiliza al reducir afirmaciones.
- [B11C05 — Resultados nulos y negativos](B11C05-resultados-nulos-y-negativos.md): cuando el análisis pedido por la revisión borra el efecto.
- [B10C02 — Contribución de investigación doctoral](../10-trayectorias-avanzadas/B10C02-contribucion-de-investigacion-doctoral.md): comparadores justos antes de que los pida un revisor.
- [Solución orientativa de esta clase](../../solutions/B11C03.md). Ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11C02 · Replicación y artefactos abiertos](B11C02-replicacion-y-artefactos-abiertos.md) | [Bloque 11](README.md) · [Índice](../INDEX.md) | [B11C04 · Figuras y tablas científicas →](B11C04-figuras-y-tablas-cientificas.md) |
<!-- /nav -->
