<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C03 · Transferencia e intercalado](B03C03-transferencia-e-intercalado.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B03C05 · Ejemplos resueltos y desvanecimiento →](B03C05-ejemplos-resueltos-y-desvanecimiento.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B03C04 — Práctica deliberada y retroalimentación

Bloque: Metodologías de aprendizaje · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Diseñar ciclos de práctica con criterio y corrección.

## Concepto y glosario
La práctica deliberada es una actividad diseñada para mejorar un aspecto concreto del desempeño, con esfuerzo, información sobre el resultado y oportunidad de repetir corrigiendo. La retroalimentación es información sobre la distancia entre lo producido y un criterio, útil en la medida en que permite cambiar el intento siguiente.

**En palabras sencillas:** tocar la canción entera cien veces es practicar. Aislar los cuatro compases donde siempre te caes, tocarlos despacio, escucharte grabado y corregir la digitación es practicar deliberadamente.

![Ciclo de práctica deliberada con criterio, intento, comentario y reintento](../../assets/diagramas/clases/B03C04.svg)

## Caso de apertura
Una investigadora joven (caso ficticio) ha escrito catorce resúmenes de artículos en un año. Cada uno se lo pasa a un asistente de IA, que le devuelve una versión mejorada, y ella envía esa versión. Cuando en un congreso le piden redactar un resumen en papel, en veinte minutos, el resultado tiene los mismos problemas que el primero del año: no dice cuál fue el resultado principal y la conclusión promete más de lo que se midió.

Ha acumulado catorce repeticiones y ningún ciclo. Nunca vio su error nombrado, nunca lo intentó de nuevo ella y nunca midió si disminuía.

Su director tiene dos horas semanales para dedicarle durante dos meses. Debe decidir en qué gastarlas: corregirle textos enteros, que es lo que ella pide y lo que produce mejores textos esta semana, o elegir un solo defecto, fijar un criterio y hacerla reescribir, que producirá textos peores al principio y quizá una autora mejor.

## Conceptos clave en detalle

**Subhabilidad objetivo.** Componente acotado del desempeño que se quiere mejorar en un ciclo. *Definición operacional:* cabe en una frase y se puede practicar en menos de 20 minutos. *Contraejemplo:* «escribir mejor» no es una subhabilidad; «enunciar el resultado principal con su magnitud en la tercera frase» sí.

**Criterio.** Descripción previa de cómo se ve un desempeño aceptable. *Definición operacional:* dos personas lo aplican al mismo producto y coinciden la mayoría de las veces. *Contraejemplo:* «que fluya» depende de quien lee.

**Retroalimentación de tarea.** Información sobre qué está bien o mal en el producto. *Definición operacional:* señala un lugar concreto y el criterio incumplido. *Contraejemplo:* «buen trabajo» es valoración sin información.

**Retroalimentación de proceso.** Información sobre cómo se llegó al producto. *Definición operacional:* sugiere una acción que la persona puede ejecutar en otro caso. *Contraejemplo:* entregar el texto ya corregido muestra un producto y oculta el proceso.

**Ciclo cerrado.** Secuencia intento, información y nuevo intento de la misma subhabilidad. *Definición operacional:* existe una segunda versión producida por la persona después de recibir la información. *Contraejemplo:* recibir comentarios y archivar el trabajo deja el ciclo abierto.

**Techo de práctica.** Punto en que seguir practicando del mismo modo deja de producir mejora. *Definición operacional:* la medida no cambia en varios ciclos consecutivos con material equivalente. *Contraejemplo:* una sesión mala aislada no es un techo.

## Desarrollo

### De dónde viene el concepto
Ericsson, Krampe y Tesch-Römer (1993) propusieron el término estudiando sobre todo a músicos y atribuyeron a la práctica deliberada acumulada un papel central en el desempeño experto. La versión popular («basta con muchas horas») deforma la propuesta, que insiste precisamente en que no cualquier hora cuenta.

### Qué hace útil a la retroalimentación
Hattie y Timperley (2007) la organizan alrededor de tres preguntas: hacia dónde voy, cómo voy y qué sigue. Y Kluger y DeNisi (1996), en un metaanálisis, encontraron un efecto medio positivo acompañado de una advertencia seria: más de un tercio de las intervenciones de retroalimentación revisadas *empeoró* el desempeño, en particular cuando dirigían la atención hacia la persona en lugar de hacia la tarea.

| Comentario | Dirigido a | ¿Permite un intento mejor? |
|---|---|---|
| «Se nota que no eres de escribir» | La persona | No |
| «Está flojo» | Nada concreto | No |
| «Falta la magnitud del resultado en la frase 3» | La tarea | Sí, en este texto |
| «Antes de escribir, anota la cifra que contarías por teléfono y empieza por ella» | El proceso | Sí, en el siguiente también |

### Anatomía de un ciclo

```mermaid
flowchart TD
    A[Elegir una subhabilidad] --> B[Escribir el criterio]
    B --> C[Intento sin ayuda]
    C --> D[Autoevaluar con el criterio]
    D --> E[Retroalimentación externa sobre ese criterio]
    E --> F[Nuevo intento propio]
    F --> G{¿Cumple en material nuevo?}
    G -->|No| C
    G -->|Sí, dos veces| H[Pasar a otra subhabilidad]
```

El paso de autoevaluarse antes de recibir comentarios no es decorativo: la discrepancia entre tu juicio y el del revisor te dice si el problema es producir o detectar.

### La IA como fuente de retroalimentación
Sirve para aplicar un criterio que tú escribiste a muchos intentos y para generar material equivalente de práctica. Conviene pedirle que localice incumplimientos y que **no reescriba**. Tiene dos riesgos propios: puede elogiar de más, y puede aplicar el criterio de forma inconsistente entre sesiones. Una comprobación barata es darle el mismo texto dos veces y uno con un defecto plantado.

### Límites
La práctica deliberada es cansada y funciona mejor en dominios con criterios relativamente estables. Donde el resultado tarda años en conocerse o depende mucho del azar, la información disponible es ruidosa y puede enseñar supersticiones. Y explica solo una parte de las diferencias de desempeño entre personas.

## Ejemplo trabajado paso a paso
El plan del director. Datos **ficticios**.

1. **Diagnóstico.** Puntúa seis resúmenes antiguos en tres criterios. «Resultado principal con magnitud» se cumple en 1 de 6; «conclusión dentro de lo medido», en 3 de 6; «método en una frase», en 6 de 6.
2. **Elección.** Se trabaja primero el de 1 de 6. El de 6 de 6 no se toca.
3. **Criterio escrito.** «Entre las tres primeras frases aparece qué cambió, cuánto y respecto de qué».
4. **Material.** Ocho tablas de resultados de estudios inventados, cada una para un resumen de 80 palabras en 12 minutos.
5. **Ciclos.** Cada sesión: dos intentos, autoevaluación, comentario del director limitado al criterio, reescritura propia.
6. **Registro de primeros intentos** (antes del comentario):

| Semana | Cumplen, de 2 primeros intentos | Coincide su autoevaluación con la del director |
|---|---|---|
| 1 | 0 | 1 de 2 |
| 2 | 1 | 1 de 2 |
| 3 | 1 | 2 de 2 |
| 4 | 2 | 2 de 2 |

7. **Lectura.** En total cumple 4 de 8 primeros intentos (50 %), pero la tendencia es de 1 de 4 en las dos primeras semanas a 3 de 4 en las dos últimas. La autoevaluación pasa de coincidir 2 de 4 a 4 de 4: ya detecta.
8. **Prueba sin apoyo.** Semana 6, resumen de un estudio propio, en papel, 20 minutos, sin comentarios previos. Cumple el criterio.
9. **Siguiente ciclo.** Se pasa a «conclusión dentro de lo medido». Se agenda un resumen de control en la semana 10 para ver si el primer criterio se conserva.

## Laboratorio guiado
Elige un producto que hagas con frecuencia. Puntúa cinco ejemplares pasados con tres criterios que escribas tú, escoge el que peor se cumple y diseña cuatro ciclos de 25 minutos. Ejecuta al menos dos. Registra primer intento, autoevaluación, comentario recibido y segundo intento. Si usas IA para comentar, pega el criterio y prohíbele reescribir. Documenta una limitación.

## Autonomía y transferencia
Sin IA: una persona de tu equipo presenta muy mal los resultados en reuniones de diez minutos. Te pide ayuda y dispone de 30 minutos por semana durante un mes. Diseña los cuatro ciclos: subhabilidad, criterio, tarea, retroalimentación y la prueba final que te diría si mejoró.

## Producto evaluable
Plan de ciclos de práctica con criterio, registro de al menos dos ciclos y prueba con material nuevo.

## Verificación
- ¿La subhabilidad cabe en una frase?
- ¿El criterio se escribió antes del intento?
- ¿Hay un segundo intento hecho por la persona?
- ¿La mejora se comprobó con material nuevo y sin ayuda?

## Qué sostiene la evidencia y qué no
**Se sostiene** que la práctica estructurada se asocia con mejor desempeño y que la retroalimentación puede tener efectos grandes en ambas direcciones, según cómo se diseñe.

**Está en discusión** cuánto explica la práctica deliberada. El metaanálisis de Macnamara, Hambrick y Oswald (2014) encontró que la proporción de varianza explicada variaba mucho por dominio, alta en juegos y bastante menor en educación y muy baja en profesiones. La definición misma del constructo ha sido objeto de disputa.

**No se sostiene** ninguna cifra de horas que garantice pericia, ni que los cuatro ciclos del ejemplo basten en otros casos.

## Ejercicios graduados

**1. Básico.** Convierte «este código está desordenado» en retroalimentación de tarea y en retroalimentación de proceso.

<details><summary>Solución</summary>

De tarea: «La función `procesar` lee el archivo, valida y envía el correo; el criterio acordado era una responsabilidad por función». De proceso: «Antes de escribir una función, di en una frase qué hace; si necesitas la palabra "y", pártela». La primera permite arreglar este archivo; la segunda, escribir distinto el siguiente.
</details>

**2. Intermedio.** Un estudiante de idiomas mantiene una hora diaria de conversación con un asistente de IA desde hace seis meses y no mejora en el uso de tiempos pasados. Diseña un ciclo de 20 minutos.

<details><summary>Solución</summary>

Subhabilidad: elegir entre dos tiempos pasados concretos al narrar. Criterio: 9 de 10 elecciones correctas en un relato. Minutos 0-6: narrar por escrito un episodio de ayer, sin ayuda. 6-10: marcar sus propias dudas. 10-14: el asistente localiza los errores sin corregirlos. 14-20: el estudiante corrige y narra otro episodio. Se registra la proporción en el primer relato de cada día; la conversación libre puede seguir, aparte.
</details>

**3. Avanzado.** Una empresa introduce comentarios automáticos semanales que incluyen un ranking de cada vendedor frente a sus compañeros. A los tres meses, el desempeño del tercio inferior cayó. Propón una explicación basada en la literatura de la clase, una rival y un rediseño comprobable.

<details><summary>Solución</summary>

Explicación compatible con Kluger y DeNisi: el ranking dirige la atención hacia la persona y su posición, y aparta recursos de la tarea. Rival: regresión, cambio de cartera o estacionalidad que afectó a ese tercio; además, clasificar por resultado y luego mirar al grupo inferior introduce artefactos. Rediseño: retirar el ranking en la mitad de los equipos asignada al azar, sustituirlo por un criterio de tarea (por ejemplo, calidad de la siguiente acción registrada tras una llamada) y comparar contra los demás en el mismo periodo, con el resultado principal fijado antes.
</details>

## Errores frecuentes
- **Confundir repetición con práctica deliberada.** Sin criterio ni corrección, se automatizan también los errores.
- **Corregir todo a la vez.** Doce comentarios compiten entre sí y ninguno se convierte en hábito.
- **Entregar la versión corregida.** Mejora el producto y deja intacta a la persona.
- **Comentar a la persona.** Activa defensa o resignación y no indica qué hacer.
- **Medir sobre el texto ya comentado.** La mejora debe verse en un primer intento con material nuevo.
- **Prometer pericia por horas.** La evidencia no lo autoriza.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Foco | Habilidad general | Una subhabilidad | Elegida a partir de un diagnóstico puntuado |
| Criterio | Posterior o vago | Escrito antes | Comprobado con dos evaluadores |
| Retroalimentación | Valorativa | De tarea, localizada | De proceso, con autoevaluación previa |
| Cierre del ciclo | Sin reintento | Segundo intento propio | Prueba diferida sin apoyo |

## Fuentes de apoyo
- Ericsson, K. A., Krampe, R. T. y Tesch-Römer, C. (1993). *The role of deliberate practice in the acquisition of expert performance*. Psychological Review, 100(3), 363–406. [DOI](https://doi.org/10.1037/0033-295X.100.3.363) — Formulación original; lee la definición y sus condiciones.
- Macnamara, B. N., Hambrick, D. Z. y Oswald, F. L. (2014). *Deliberate practice and performance in music, games, sports, education, and professions: A meta-analysis*. Psychological Science, 25(8), 1608–1618. [DOI](https://doi.org/10.1177/0956797614535810) — Acota cuánto explica la práctica según el dominio.
- Hattie, J. y Timperley, H. (2007). *The power of feedback*. Review of Educational Research, 77(1), 81–112. [DOI](https://doi.org/10.3102/003465430298487) — Aporta el modelo de tres preguntas y los niveles de retroalimentación.
- Kluger, A. N. y DeNisi, A. (1996). *The effects of feedback interventions on performance*. Psychological Bulletin, 119(2), 254–284. [DOI](https://doi.org/10.1037/0033-2909.119.2.254) — Sostiene que la retroalimentación también puede perjudicar.

## Para seguir
- [B03C02 — Tutoría socrática y andamiaje](B03C02-tutoria-socratica-y-andamiaje.md): cómo ayudar durante el intento.
- [B03C05 — Ejemplos resueltos y desvanecimiento](B03C05-ejemplos-resueltos-y-desvanecimiento.md): qué hacer antes de poder producir un primer intento.
- [B08C01 — Rúbricas y anclajes](../08-evaluacion/B08C01-rubricas-y-anclajes.md): cómo escribir criterios que dos personas apliquen igual.
- [Solución orientativa de la pregunta de autonomía](../../solutions/B03C04.md). Ábrela solo después de diseñar tus ciclos.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C03 · Transferencia e intercalado](B03C03-transferencia-e-intercalado.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B03C05 · Ejemplos resueltos y desvanecimiento →](B03C05-ejemplos-resueltos-y-desvanecimiento.md) |
<!-- /nav -->
