<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B23C02 · LaTeX, Markdown, Word y referencias](B23C02-latex-markdown-word-y-referencias.md) | [Bloque 23](README.md) · [Índice](../INDEX.md) | [B23C04 · Título, resumen y palabras clave →](B23C04-titulo-resumen-y-palabras-clave.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B23C03 — Revisión editorial, defensa y respuesta a pares

Bloque: Ingeniería de papers asistida por IA. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Corregir manuscritos sin esconder resultados negativos. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Revisión por pares: evaluación especializada; carta de respuesta: registro de observaciones y modificaciones; revisión IA: apoyo, nunca representación falsa de revisión humana.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un revisor observa que falta un baseline; se añade comparación si es viable o se reconoce la limitación y reformula conclusión.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Exactitud del clasificador frente a la regla por palabras clave en inglés, portugués y total, con datos sintéticos](../../assets/diagramas/clases/B23C03.svg)

## Caso de apertura

Llega la decisión editorial: revisión mayor, plazo de seis semanas (todo el caso es ficticio). El revisor 2 escribe que tu clasificador de tickets de soporte «probablemente no supera a una regla por palabras clave» y pide esa comparación. La ejecutas en una tarde. El revisor tiene razón a medias: tu modelo alcanza 84 % de exactitud y la regla 81 %, cuando tu introducción prometía «una mejora sustancial sobre enfoques simples». Peor aún, en los tickets en portugués la regla gana.

Tienes varias salidas técnicamente disponibles. Puedes reportar la comparación solo en inglés, donde te va mejor. Puedes añadirla a un apéndice sin tocar el resumen. Puedes responder que la comparación está fuera del alcance. O puedes incluirla completa, reescribir la contribución y arriesgar que el artículo parezca menos interesante. Las tres primeras mejoran tu probabilidad de aceptación a corto plazo y empeoran el registro científico. Esta clase trata de cómo ejecutar la cuarta de manera ordenada, y de cómo decir «no» a un revisor cuando de verdad corresponde.

## Conceptos clave en detalle

**Objeción.** Afirmación de un revisor de que algo en el manuscrito es incorrecto, insuficiente o no se sigue. *Definición operacional:* puede reescribirse como «si X, entonces la conclusión Y no se sostiene». *Contraejemplo:* «cambie *utilizar* por *usar*» es una petición de estilo; no amenaza ninguna conclusión y no merece el mismo proceso.

**Carta de respuesta.** Documento que une cada observación con lo que se hizo al respecto. *Definición operacional:* cada punto tiene identificador, texto o paráfrasis fiel de la observación, acción, resultado y ubicación del cambio. *Contraejemplo:* «hemos atendido todos los comentarios de los revisores» no permite comprobar nada.

**Resultado adverso.** Observación que debilita la conclusión que querías defender. *Definición operacional:* de conocerla, un lector razonable reduciría su confianza en la afirmación principal. *Contraejemplo:* una errata en el pie de una figura que no altera ningún valor.

**Desacuerdo justificado.** Decisión de no hacer lo que pide el revisor, con razones que otro podría evaluar. *Definición operacional:* la respuesta contiene un argumento o evidencia y una concesión verificable sobre el alcance. *Contraejemplo:* «consideramos que nuestro enfoque es adecuado», que solo repite la posición atacada.

**Independencia del revisor.** Grado en que el juicio no depende de las mismas fuentes de error ni de los mismos intereses que el del autor. *Definición operacional:* se pregunta por conflictos de interés, por acceso a la versión del autor y por el origen del criterio. *Contraejemplo:* pedir a tu director de tesis, coautor del trabajo, que haga de revisor externo.

**Acta de defensa.** Registro de las preguntas formuladas en una defensa oral, las respuestas dadas y lo que quedó sin resolver. *Definición operacional:* incluye fecha, versión defendida, participantes y compromisos. *Contraejemplo:* una grabación que nadie resumió ni convirtió en tareas.

## Desarrollo

### Triaje antes que redacción

El impulso habitual es responder en el orden en que llegan los comentarios. Es mejor clasificarlos primero por lo que amenazan, porque eso determina el orden del trabajo y a veces lo invalida: no tiene sentido pulir la discusión si un punto posterior cambia los resultados.

| Tipo | Amenaza | Acción por defecto | Se hace |
|---|---|---|---|
| A. Error | Un resultado es incorrecto | Corregir, recalcular todo lo dependiente | Primero |
| B. Insuficiencia | Falta una prueba o comparación | Ejecutarla o acotar la conclusión | Segundo |
| C. Sobreinterpretación | El texto dice más que los datos | Reescribir resumen, discusión y título | Tercero |
| D. Claridad | El lector no entiende | Reescribir o añadir ejemplo | Cuarto |
| E. Preferencia | Ninguna sustantiva | Aceptar o declinar con cortesía | Al final |

### Anatomía de un punto de respuesta

Un punto bien resuelto tiene cinco piezas: la observación, tu evaluación de ella, la acción, el resultado incluido si es adverso, y la ubicación. Noble (2017) ofrece reglas prácticas en la misma dirección, entre ellas responder de forma que la carta se entienda por sí misma y con cortesía hacia quien revisó. La plantilla [PEER-RESPONSE.md](../../templates/PEER-RESPONSE.md) permite llevar la tabla.

```mermaid
flowchart TD
    A[Observacion] --> B{Amenaza una conclusion?}
    B -->|No| C[Claridad o preferencia]
    B -->|Si| D{Es comprobable con lo disponible?}
    D -->|Si| E[Ejecutar la prueba]
    D -->|No| F[Acotar la afirmacion y declarar el limite]
    E --> G{Resultado adverso?}
    G -->|Si| H[Reportarlo y reescribir la conclusion]
    G -->|No| I[Reportarlo y conservar]
    C --> J[Carta con ubicacion del cambio]
    F --> J
    H --> J
    I --> J
```

### Usar IA como revisor de ensayo

Un modelo puede generar en minutos una lista de objeciones probables, y eso es útil antes de enviar. Trátala como hipótesis: cada objeción se comprueba contra el manuscrito, porque algunas señalarán problemas inexistentes y otras omitirán el problema central. Dos precauciones más. Primero, un manuscrito ajeno que recibes para revisar es material confidencial: pegarlo en un servicio externo puede incumplir las condiciones de la revista; comprueba su política vigente y no lo hagas sin autorización. Segundo, la salida de un modelo se registra como asistencia automatizada y nunca se presenta como dictamen de una persona.

### Defender en vivo

La defensa oral prueba algo que la carta no prueba: si entiendes tu trabajo sin apoyo. Prepara tres respuestas antes de entrar. Cuál es la afirmación más fuerte que sostienes, cuál es la más débil que aparece en el texto y qué observación te haría retirar la conclusión principal. Ante una pregunta que no puedes responder, la conducta correcta es decirlo, proponer cómo lo averiguarías y anotarla en el acta. La plantilla [DEFENSE.md](../../templates/DEFENSE.md) sirve para el registro.

## Ejemplo trabajado paso a paso

Retomamos el caso, con cifras sintéticas: 500 tickets de prueba, 400 en inglés y 100 en portugués.

1. **Clasifica la objeción.** Falta un baseline y la conclusión depende de él: tipo B, con posible tipo C.
2. **Ejecuta la comparación completa.** En inglés, el modelo acierta 348 de 400 (87 %) y la regla 324 de 400 (81 %). En portugués, el modelo acierta 72 de 100 (72 %) y la regla 81 de 100 (81 %).
3. **Agrega y comprueba.** Modelo: 348 + 72 = 420 de 500, 84 %. Regla: 324 + 81 = 405 de 500, 81 %. La ventaja global es de 3 puntos y resulta de +6 puntos en inglés y −9 en portugués.
4. **Identifica qué frase cae.** «Mejora sustancial sobre enfoques simples» no se sostiene. «Mejora sobre la regla en tickets en inglés de esta muestra» sí es compatible con los datos.
5. **Reescribe la contribución.** «En 500 tickets, el clasificador superó a una regla por palabras clave en inglés (87 % frente a 81 %) y quedó por debajo en portugués (72 % frente a 81 %)».
6. **Redacta el punto de la carta.** «R2.3. El revisor solicita comparar con una regla por palabras clave. Coincidimos en que era necesaria. Añadimos la comparación (tabla 4). El resultado matiza nuestra afirmación inicial: la ventaja se limita al inglés. Modificamos título, resumen y discusión (secciones 1 y 5)».
7. **Propaga el cambio.** Buscas «sustancial», «supera» y «mejora» en todo el manuscrito, figuras incluidas, y revisas cada aparición.
8. **Versiona.** Guardas la versión enviada, la revisada y un listado de diferencias, con fecha.

## Qué sostiene la evidencia y qué no

La revisión por pares es un mecanismo extendido de control y suele mejorar la claridad y detectar parte de los problemas. No certifica que un artículo sea correcto: trabajos revisados se corrigen y se retractan. Guías como la de Noble (2017) recogen experiencia profesional razonable; no son ensayos que demuestren que un estilo de respuesta produce mejor ciencia.

Tampoco está establecido que una revisión generada por IA sea equivalente a una humana especializada, y su desempeño depende del modelo, del campo y de la tarea. Lo que sí puedes comprobar en tu propio caso es más modesto: cuántas de sus objeciones eran válidas y cuántas objeciones humanas no anticipó. Lleva esa cuenta.

## Ejercicio guiado

Pide crítica a un perfil IA y luego comprueba cada objeción. Completa tabla de respuesta y solicita revisión humana independiente.

## Laboratorio aplicado

Realiza defensa oral sin IA y corrige una interpretación exagerada; documenta cambios con versión.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Pueden ocho agentes actuando de acuerdo reemplazar la revisión externa?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B23C03.md).

## Producto de evaluación

Manuscrito revisado, acta y carta de respuesta.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Asigna tipo (A a E) a estas observaciones: (a) «La suma de la columna 3 no coincide con el total»; (b) «El resumen dice *causa* pero el diseño es observacional»; (c) «Sugiero mover la figura 2 a un apéndice»; (d) «No hay comparación con el método publicado anterior».

<details><summary>Solución</summary>

(a) Tipo A: puede haber un resultado incorrecto; hay que revisar todo lo que use esa columna. (b) Tipo C: sobreinterpretación. (c) Tipo E, salvo que la ubicación actual induzca a error, en cuyo caso sería D. (d) Tipo B. El orden de trabajo sería a, d, b, c.

</details>

**Intermedio.** Un revisor pide replicar tu estudio de entrevistas en otros tres países antes de publicar. No tienes financiamiento ni plazo para eso. Redacta la respuesta.

<details><summary>Solución</summary>

«Agradecemos la observación y coincidimos en que la transferencia a otros países es una pregunta abierta. Una réplica en tres países constituye un estudio nuevo y excede el diseño presentado. Para que el texto no sugiera un alcance que no tenemos, hemos (1) añadido el país y el periodo al título, (2) eliminado de la discusión las dos frases que generalizaban a otros sistemas y (3) añadido a limitaciones qué características del contexto podrían cambiar los hallazgos». La respuesta declina la acción pero concede lo que la objeción tiene de cierto y hace un cambio verificable.

</details>

**Avanzado.** En datos ficticios, tu intervención mejora el puntaje en 3 de 5 sitios y lo empeora en 2. Los cambios son +8, +6, +4, −5 y −8 puntos, con igual número de participantes por sitio. Un coautor propone excluir los dos sitios negativos por «problemas de implementación». Evalúa la propuesta y redacta qué reportarías.

<details><summary>Solución</summary>

Con los cinco sitios, el cambio medio es (8 + 6 + 4 − 5 − 8) / 5 = +1 punto. Con solo los tres positivos sería +6. La exclusión multiplica por seis el efecto reportado y se decide después de ver el resultado. Solo sería defendible con un criterio de implementación definido antes, medido en los cinco sitios y aplicado sin mirar el desenlace. Sin eso, se reportan los cinco sitios, la media de +1, el rango de −8 a +8 y la heterogeneidad. El análisis sin los dos sitios puede aparecer como sensibilidad, rotulado como posterior, y los problemas de implementación se documentan con evidencia.

</details>

## Errores frecuentes

- **Responder al tono en lugar de al contenido.** Una objeción formulada con brusquedad puede ser correcta; la irritación es mala guía para el triaje.
- **Arreglar el cuerpo y olvidar el resumen.** La conclusión antigua sobrevive en el lugar más leído.
- **Reportar solo el subgrupo favorable.** Convierte una respuesta a un revisor en una selección de resultados, que es un problema de integridad.
- **Prometer cambios que no están en el manuscrito.** La carta dice «hemos añadido» y la versión enviada no lo contiene. Verifica cada ubicación antes de enviar.
- **Aceptar todo para evitar conflicto.** Algunas peticiones empeoran el trabajo o piden análisis inválidos; ceder en eso también es un error.
- **Contar acuerdo entre modelos como confirmación.** Que varias salidas automatizadas coincidan informa sobre esas salidas; la prueba de la objeción sigue pendiente.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Triaje | Responde en orden de llegada | Clasifica por lo que amenaza | Identifica dependencias entre objeciones |
| Carta | Respuestas genéricas | Acción y ubicación por punto | Se entiende sin abrir el manuscrito |
| Resultados adversos | Omitidos o relegados | Reportados | Reportados y propagados a título y resumen |
| Desacuerdo | Evasivo | Argumentado | Argumentado, con concesión verificable |
| Defensa | Lee o depende de IA | Responde sin asistencia | Formula qué le haría retirar la conclusión |

## Fuentes de apoyo

- Noble, W. S. (2017). *Ten simple rules for writing a response to reviewers*. PLOS Computational Biology. [DOI](https://doi.org/10.1371/journal.pcbi.1005730) — Sostiene la anatomía de la carta de respuesta; se lee completo en pocos minutos.
- Kerr, N. L. (1998). *HARKing: Hypothesizing After the Results are Known*. Personality and Social Psychology Review. [DOI](https://doi.org/10.1207/s15327957pspr0203_4) — Pertinente cuando una revisión empuja a reescribir hipótesis o a elegir análisis después de ver resultados.
- International Committee of Medical Journal Editors. *Recommendations*. [Sitio oficial](https://www.icmje.org/recommendations/) — Referencia sobre responsabilidades de autores, revisores y editores, incluida la confidencialidad; comprueba la versión vigente.

## Para seguir

- [B23C01 — Arquitectura del manuscrito e IMRaD](B23C01-arquitectura-del-manuscrito-e-imrad.md): la tabla afirmación-evidencia es el insumo de una buena carta.
- [B23C05 — Preparar un envío editorial](B23C05-preparar-un-envio-editorial.md): el paquete que se arma antes de llegar a revisión.
- [B28C02 — Agentes revisores y adversariales](../28-agentes-de-investigacion-revision-y-publicacion/B28C02-agentes-revisores-y-adversariales.md): el uso de agentes en revisión y sus controles.
- [Solución orientativa de esta clase](../../solutions/B23C03.md): ábrela solo después de tu intento.

## Lecturas y fuentes de partida

- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.
- [UNESCO, Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B23C02 · LaTeX, Markdown, Word y referencias](B23C02-latex-markdown-word-y-referencias.md) | [Bloque 23](README.md) · [Índice](../INDEX.md) | [B23C04 · Título, resumen y palabras clave →](B23C04-titulo-resumen-y-palabras-clave.md) |
<!-- /nav -->
