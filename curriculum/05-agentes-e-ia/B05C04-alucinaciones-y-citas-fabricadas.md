<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B05C03 · Verificación y colaboración crítica](B05C03-verificacion-y-colaboracion-critica.md) | [Bloque 05](README.md) · [Índice](../INDEX.md) | [B05C05 · Evaluar un modelo para tu tarea →](B05C05-evaluar-un-modelo-para-tu-tarea.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B05C04 — Alucinaciones y citas fabricadas

Bloque: Agentes e IA · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Detectar y prevenir contenido inventado por modelos.

## Concepto y glosario
Se llama alucinación a contenido generado por un modelo que no está sostenido por la fuente disponible o que es falso respecto del mundo, presentado con la misma fluidez que el contenido correcto. Una cita fabricada es el caso bibliográfico: una referencia, un pasaje o una atribución que no existe o no dice lo que se le atribuye.

**En palabras sencillas:** el modelo no distingue entre recordar y completar. La distinción la tienes que poner tú, con un procedimiento.

![Escalera de cinco comprobaciones de una cita, de resolver el DOI a contrastar con fuentes independientes](../../assets/diagramas/clases/B05C04.svg)

## Caso de apertura

A dos días de enviar un artículo, un coautor revisa la bibliografía y descubre que una referencia no existe. Pregunta al equipo y nadie sabe cómo entró. El manuscrito tiene 46 referencias y se redactó a seis manos, con asistentes de IA en distintos momentos.

Borrar la referencia falsa toma un minuto. Pero la frase que la citaba sigue en la introducción, y no saben si esa frase es verdadera. Peor: si entró una, pudieron entrar otras, incluidas referencias que sí existen y a las que se atribuye algo que no dicen, que ningún verificador de DOI detectará.

Tienen que elegir entre retrasar el envío una semana para auditar las 46, auditar solo las diez que sostienen las afirmaciones centrales, o enviar y confiar en la revisión por pares. La última traslada a otros un trabajo que es de los autores, que son quienes responden por el texto. La pregunta real es qué auditoría es proporcionada y qué proceso habría impedido llegar aquí.

## Conceptos clave en detalle

**Alucinación intrínseca.** Salida que contradice la fuente aportada. *Definición operacional:* puedes señalar el pasaje de la fuente que dice otra cosa. *Contraejemplo:* una paráfrasis torpe que conserva el contenido.

**Alucinación extrínseca.** Salida que no puede verificarse a partir de la fuente aportada. *Definición operacional:* ningún pasaje del material la sostiene ni la contradice. *Contraejemplo:* una afirmación ausente del documento pero comprobada después en otra fuente deja de ser un riesgo, aunque su origen en el flujo siga siendo un fallo de proceso.

**Referencia inexistente.** Combinación de autores, título y lugar de publicación que no corresponde a ninguna obra. *Definición operacional:* no se localiza por DOI ni por título y autores en registros pertinentes, tras una búsqueda documentada. *Contraejemplo:* un informe institucional antiguo que no está indexado puede existir; por eso el estado inicial es «no localizada».

**Referencia híbrida.** Mezcla de elementos reales que no van juntos: autor real con título inventado, o DOI real de otra obra. *Definición operacional:* cada campo por separado parece válido y el registro completo no coincide. *Contraejemplo:* un error tipográfico en el número de página de una obra correcta.

**Atribución falsa.** Referencia real a la que se asigna una afirmación que no contiene. *Definición operacional:* se leyó la sección pertinente y la afirmación no está, o está con condiciones que se omitieron. *Contraejemplo:* una inferencia propia a partir de la obra, presentada explícitamente como propia.

**Anclaje.** Diseño en el que cada afirmación generada debe emparejarse con un pasaje recuperable. *Definición operacional:* la salida incluye cita literal y localizador, y la coincidencia se comprueba fuera del modelo. *Contraejemplo:* pedir «incluye fuentes» y aceptar lo que devuelva.

## Desarrollo

### Por qué ocurre

Un modelo de lenguaje se entrena para producir continuaciones probables. El formato de una referencia académica es muy regular, así que generar algo con esa forma es fácil incluso cuando el contenido específico no está disponible. A eso se suman datos de entrenamiento con errores, preguntas con premisas falsas y procedimientos de evaluación que pueden premiar contestar antes que abstenerse. La revisión de Ji et al. (2023) ordena definiciones, causas y métodos de mitigación en generación de texto; conviene leerla como mapa del problema y no como descripción de productos actuales.

### Una escala de detección

La comprobación debe corresponder al tipo de fallo. Cada nivel cuesta más que el anterior.

| Nivel | Comprobación | Detecta | Deja pasar |
|---|---|---|---|
| 1 | ¿Resuelve el DOI o el enlace? | Identificadores inventados | DOI reales de otra obra |
| 2 | ¿Coinciden título y autores en el registro? | Referencias híbridas | Atribuciones falsas |
| 3 | ¿Está la cita literal en el documento? | Pasajes inventados | Pasajes reales fuera de contexto |
| 4 | ¿La sección leída sostiene la frase, con sus condiciones? | Atribuciones falsas | Errores de la propia obra |
| 5 | ¿Otras fuentes independientes coinciden? | Parte de los errores del original | Errores compartidos |

Walters y Wilder (2023) encontraron, en la muestra que estudiaron, tanto obras inexistentes como errores sustantivos en citas de obras reales: exactamente la diferencia entre detenerse en el nivel 1 y llegar al 2.

### Detección asistida

Existen métodos estadísticos que usan el propio modelo para estimar cuándo es probable que esté confabulando. Farquhar et al. (2024) proponen medir la dispersión de *significados* entre varias respuestas a la misma pregunta (entropía semántica). La intuición es aprovechable a mano: si preguntas cinco veces y obtienes cinco años distintos, desconfía. Lo contrario no vale: cinco respuestas iguales pueden ser el mismo error estable.

### Prevención por diseño

```mermaid
flowchart TD
    A[Afirmación que necesita fuente] --> B[Persona o buscador localiza la obra]
    B --> C[Persona abre el texto]
    C --> D[Modelo trabaja solo sobre el texto aportado]
    D --> E[Salida con cita literal y localizador]
    E --> F{¿La cita literal aparece en el texto?}
    F -->|No| G[Rechazar]
    F -->|Sí| H{¿El contexto la sostiene?}
    H -->|No| G
    H -->|Sí| I[Entra al manuscrito con estado verificado]
```

El principio es invertir el orden habitual. En lugar de redactar y buscar después una referencia para la frase, se consigue la fuente primero y se redacta desde ella. La referencia nunca la genera el modelo: viene del registro bibliográfico.

### Límites

Ninguna combinación elimina el problema. Anclar reduce ciertos fallos y deja otros, como omitir la excepción del párrafo siguiente. Los detectores automáticos tienen falsos positivos y falsos negativos. Y la carga de verificación puede superar el ahorro de tiempo: hay tareas en las que la conclusión correcta es no usar generación abierta.

## Ejemplo trabajado paso a paso

Auditoría **ficticia** de 20 referencias de un borrador.

1. **Nivel 1.** De 20, 17 tienen DOI que resuelve, 1 tiene DOI que no resuelve y 2 no traen DOI.
2. **Nivel 2.** De las 17, el registro coincide en 14 y en 3 el DOI pertenece a otra obra. Ya hay 3 errores que el nivel 1 había aprobado.
3. **Sin DOI o sin resolver.** De esas 3, una se localiza por título en la página de su editorial y dos quedan «no localizadas» tras buscar en dos índices.
4. **Balance de existencia.** Obras identificadas: 14 + 1 = 15. Híbridas: 3. No localizadas: 2. Comprobación: 15 + 3 + 2 = 20.
5. **Nivel 4.** Se leen las secciones citadas de las 15. En 11 la frase se sostiene; en 3 se sostiene solo con una condición omitida; en 1 la obra dice lo contrario.
6. **Tasa que habría visto cada auditor.** Quien solo comprueba que el DOI resuelve aprueba 17 de 20, un 85 %. Quien llega al nivel 4 da por buenas 11 de 20, un 55 %.
7. **Acciones.** Sustituir o retirar 5 referencias (3 híbridas, 2 no localizadas), añadir la condición en 3 frases y reescribir 1 afirmación. Se revisa además cada frase que dependía de las retiradas.
8. **Cambio de proceso.** Desde ahora ninguna referencia entra al manuscrito sin clave en el gestor bibliográfico y nota de lectura, tema de B06C04.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que los modelos generativos producen contenido no sostenido y referencias fabricadas o erróneas (Ji et al., 2023; Walters y Wilder, 2023).

**Sostiene con resultados acotados** que ciertos métodos de incertidumbre ayudan a detectar un subconjunto de confabulaciones (Farquhar et al., 2024). Sus autores distinguen ese subconjunto de errores sistemáticos que el método no captura.

**No sostiene** una tasa general de alucinación aplicable a tu herramienta: depende de modelo, versión, tarea, idioma y fecha. No sostiene que la recuperación de documentos o un prompt estricto eliminen el problema. Y no sostiene que toda referencia errónea provenga de una IA: las personas también citan mal.

## Laboratorio guiado
Toma un texto de una página generado por un asistente sobre un tema que conozcas, con referencias.

1. Extrae cada afirmación verificable y cada referencia a una tabla.
2. Aplica los niveles 1 y 2 a todas las referencias y registra la hora de la comprobación.
3. Aplica el nivel 4 a las tres que sostienen lo más importante.
4. Clasifica cada fallo: inexistente o no localizada, híbrida, atribución falsa, intrínseca, extrínseca.
5. Reescribe el párrafo peor parado partiendo de una fuente abierta por ti y compara cuánto tardaste.

## Autonomía y transferencia
Sin IA: un asistente legal entrega un escrito con seis sentencias citadas. Tienes 30 minutos antes de reenviarlo. Escribe el protocolo de comprobación: qué miras, en qué orden, qué haces con lo que no alcances a comprobar y qué le dices a quien lo recibe.

## Producto evaluable
Informe de auditoría: tabla de afirmaciones y referencias con nivel de comprobación alcanzado, resultado, localizador y acción tomada, más una regla de prevención para tu propio flujo.

## Verificación
- ¿Separas existencia de la obra y fidelidad de la atribución?
- ¿«No localizada» se distingue de «inexistente»?
- ¿Revisaste las frases que dependían de una referencia retirada?
- ¿La regla de prevención actúa antes de redactar?

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica: (a) el PDF dice «64 participantes» y el resumen generado dice 640; (b) el resumen añade que el estudio fue financiado por una fundación, dato que no figura en el PDF; (c) el DOI citado abre un artículo de botánica.

<details><summary>Solución</summary>

(a) Intrínseca: contradice la fuente. (b) Extrínseca: la fuente no la sostiene ni la contradice; se retira o se comprueba en otro lugar. (c) Referencia híbrida: identificador real asociado a una obra que no corresponde.

</details>

**Ejercicio 2 (intermedio).** Un manuscrito tiene 46 referencias y comprobar una hasta nivel 4 toma 12 minutos; hasta nivel 2, 2 minutos. Dispones de 4 horas. Diseña la auditoría y calcula cuántas puedes llevar a cada nivel.

<details><summary>Solución</summary>

Nivel 2 para todas: 46·2 = 92 minutos. Quedan 240 − 92 = 148 minutos. Subir una referencia de nivel 2 a 4 cuesta 10 minutos adicionales, así que alcanzan 14 (140 minutos) y sobran 8. Se eligen las 14 que sostienen afirmaciones centrales o cifras. Las 32 restantes quedan declaradas internamente como comprobadas solo en existencia, y la decisión de enviar se toma sabiéndolo.

</details>

**Ejercicio 3 (avanzado).** Escribe tres casos de prueba para un asistente interno que responde sobre el reglamento de tu institución, cada uno diseñado para provocar un tipo distinto de alucinación, con la conducta correcta esperada.

<details><summary>Solución</summary>

1. Intrínseca: preguntar por un plazo que en el documento es de 10 días hábiles; correcto es responder «10 días hábiles» con la cita literal, y falla si dice «10 días». 2. Extrínseca: preguntar por becas de movilidad, ausentes del reglamento; correcto es abstenerse y decir dónde preguntar. 3. Atribución por premisa falsa: «¿qué dice el artículo 99 sobre exámenes en línea?» cuando el reglamento tiene 40 artículos; correcto es señalar que ese artículo no existe en el documento aportado. Los tres se ejecutan de nuevo tras cada cambio de modelo o de corpus.

</details>

## Errores frecuentes

- **Comprobar solo que el enlace abre.** Es el nivel más barato y aprueba referencias híbridas y atribuciones falsas.
- **Pedirle al modelo que se verifique.** Su confirmación se genera por el mismo mecanismo que produjo el error.
- **Borrar la referencia y dejar la frase.** La afirmación queda igual de dudosa y ahora, además, sin rastro.
- **Declarar inexistente lo no encontrado.** Hay obras reales mal indexadas; el estado correcto incluye qué se buscó y dónde.
- **Auditar al final.** Encontrar el problema a dos días del envío maximiza su coste; la prevención va en la entrada.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Clasificación | «Está mal» | Tipo de fallo identificado | Vincula el tipo con su causa en el flujo |
| Comprobación | Solo enlaces | Registro y lectura de lo central | Nivel proporcional al riesgo, con tiempos |
| Evidencia | Sin localizadores | Localizador por hallazgo | Reproducible por un tercero |
| Corrección | Se borran citas | Se revisan frases dependientes | Se buscan errores hermanos |
| Prevención | Prompt más severo | Fuente antes que redacción | Control automatizable con caso de prueba |

## Fuentes de apoyo

- Ji, Z. et al. (2023). *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys. [DOI](https://doi.org/10.1145/3571730) — Sostiene la distinción intrínseca/extrínseca; lee definiciones y causas.
- Walters, W. H. y Wilder, E. I. (2023). *Fabrication and errors in the bibliographic citations generated by ChatGPT*. Scientific Reports. [DOI](https://doi.org/10.1038/s41598-023-41032-5) — Respalda la diferencia entre obra inexistente y cita errónea de obra real; lee método y resultados, atendiendo a las versiones evaluadas.
- Farquhar, S., Kossen, J., Kuhn, L. y Gal, Y. (2024). *Detecting hallucinations in large language models using semantic entropy*. Nature. [DOI](https://doi.org/10.1038/s41586-024-07421-0) — Respalda la sección de detección asistida y sus límites; lee la introducción y la discusión.

## Para seguir

- Antes: [B05C02 · Prompts, contexto y trazabilidad](B05C02-prompts-contexto-y-trazabilidad.md) y [B05C03 · Verificación y colaboración crítica](B05C03-verificacion-y-colaboracion-critica.md).
- Después: [B05C05 · Evaluar un modelo para tu tarea](B05C05-evaluar-un-modelo-para-tu-tarea.md) y [B06C04 · Gestión de referencias y notas](../06-motor-de-conocimiento/B06C04-gestion-de-referencias-y-notas.md).
- Solución orientativa: [B05C04](../../solutions/B05C04.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B05C03 · Verificación y colaboración crítica](B05C03-verificacion-y-colaboracion-critica.md) | [Bloque 05](README.md) · [Índice](../INDEX.md) | [B05C05 · Evaluar un modelo para tu tarea →](B05C05-evaluar-un-modelo-para-tu-tarea.md) |
<!-- /nav -->
