<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B25C03 · Bibliometría, redes y sesgos](B25C03-bibliometria-redes-y-sesgos.md) | [Bloque 25](README.md) · [Índice](../INDEX.md) | [B26C01 · Estudio de la ciencia y reproducibilidad →](../26-metaciencia-y-transformacion-del-sistema-academico/B26C01-estudio-de-la-ciencia-y-reproducibilidad.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B25C04 — Manipulación de métricas

Bloque: Métricas bibliométricas, citas e índice h. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Reconocer cómo se inflan citas e indicadores. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Manipular una métrica es alterar el indicador por medios que no mejoran aquello que el indicador pretendía aproximar: autocitación estratégica, intercambios o anillos de citas, citas coercitivas, fragmentación de resultados o documentos falsos indexados. Un patrón anómalo es una razón para investigar y no demuestra por sí solo una conducta indebida.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar.

![Perfil sintético antes y después de añadir seis autocitas dirigidas: el índice h sube de 4 a 6 mientras las citas externas no cambian](../../assets/diagramas/clases/B25C04.svg)

## Caso de apertura

Integras la comisión de auditoría de un premio interno, en una institución ficticia. El premio usa, entre otras cosas, el índice h. Una candidata pasó de h = 4 a h = 6 en ocho meses. Al abrir las citas nuevas, ves que provienen de tres artículos suyos recientes, cada uno con referencias a los mismos trabajos anteriores, justo los que estaban a una o dos citas del umbral.

Una colega quiere descalificarla hoy. Otra recuerda que la candidata dirige la única línea del país sobre un parásito de la papa: es natural que se cite, porque casi nadie más ha publicado sobre eso. Las dos lecturas son compatibles con los mismos números. Si acusas y te equivocas, dañas una carrera con un documento institucional; si no miras, premias una posible manipulación y enseñas a otros cómo hacerla. Esta clase trata de qué se puede detectar, qué se puede inferir y qué procedimiento es justo entre ambas cosas.

## Conceptos clave en detalle

**Autocitación.** Cita entre trabajos que comparten al menos un autor. *Definición operacional:* se reporta la proporción de citas recibidas que son autocitas, declarando si cuenta solo la persona evaluada o cualquier coautor. *Contraejemplo de manipulación:* citar el artículo propio donde se describe el instrumento que se está usando es autocitación legítima y necesaria.

**Autocitación estratégica.** Autocitas añadidas por su efecto sobre un indicador. *Definición operacional:* se sospecha cuando se concentran en trabajos cercanos a un umbral y no son necesarias para el argumento; la segunda condición exige leer. *Contraejemplo:* una serie de artículos acumulativos donde cada uno depende del anterior.

**Cartel o anillo de citas.** Acuerdo entre personas o revistas para citarse recíprocamente. Fister, Fister y Perc (2016) abordan su detección en redes de citación. *Definición operacional:* el patrón es un grupo con densidad de citas internas muy superior a la esperable; el acuerdo es un hecho adicional que la red no prueba. *Contraejemplo:* una subespecialidad de veinte personas en el mundo también es un grupo denso.

**Cita coercitiva.** Exigencia por parte de un editor o revisor de añadir citas, a la revista o a sí mismo, sin justificación científica, como condición explícita o implícita. Wilhite y Fong (2012) la estudiaron mediante una encuesta a investigadores. *Definición operacional:* la petición no identifica qué afirmación necesita apoyo ni qué aporta la obra pedida. *Contraejemplo:* «falta discutir a X (2019), que obtuvo el resultado contrario en la misma cohorte».

**Fragmentación.** División de un estudio en el máximo número de publicaciones para inflar conteos. *Definición operacional:* varios artículos comparten datos, pregunta y métodos sin declararse mutuamente y ninguno se entiende sin los otros. *Contraejemplo:* un artículo de datos y otro de resultados, enlazados y declarados.

**Ley de Goodhart.** Cuando una medida se vuelve objetivo, deja de medir bien. *Definición operacional:* se puede señalar la conducta barata que mueve el indicador sin mover la calidad. Fire y Guestrin (2019) la examinan sobre grandes volúmenes de datos de publicación académica. *Contraejemplo:* un indicador descriptivo sin consecuencias para nadie ofrece poco incentivo a manipularlo.

## Desarrollo

### Mapa de técnicas, huellas y explicaciones inocentes

Cada técnica deja una huella y cada huella tiene al menos una explicación legítima. Aprender la segunda columna sin la tercera produce auditores peligrosos.

| Técnica | Huella observable | Explicación inocente posible | Qué hay que leer o pedir |
|---|---|---|---|
| Autocitación estratégica | Autocitas concentradas cerca del umbral de h | Línea de trabajo única o acumulativa | Si cada cita es necesaria en su contexto |
| Anillo de citas | Reciprocidad alta en un grupo cerrado | Comunidad muy pequeña | Contenido de las citas, relaciones editoriales |
| Cita coercitiva | Saltos de citas a una revista desde sus propios artículos aceptados | Número especial sobre un debate propio | Correspondencia editorial |
| Fragmentación | Muchos artículos con la misma muestra | Proyecto grande con preguntas distintas | Protocolos y declaraciones de solapamiento |
| Documentos falsos indexados | Citas desde archivos sin editor, fecha o contenido coherente | Error de indexación | Abrir los documentos citantes |
| Listas de referencias infladas | Referencias sin mención pertinente en el texto | Revisión sistemática extensa | Correspondencia entre texto y lista |

El caso de los documentos falsos no es hipotético: Delgado López-Cózar, Robinson-García y Torres-Salinas describieron un experimento en el que publicaron documentos falsos y observaron cómo Google Scholar los indexaba y alteraba indicadores.

### Por qué el índice h es barato de mover

El h depende de cuántos trabajos cruzan un umbral. Los trabajos que están justo debajo funcionan como palancas: a un perfil con h = 4 le pueden faltar dos citas en un artículo y dos en otro para acercarse a 6. Quien controla dónde caen unas pocas citas, por ejemplo desde sus propios artículos nuevos, obtiene un efecto desproporcionado. Esto se sigue de la definición vista en [B25C01](B25C01-citas-indice-h-y-metricas-basicas.md) y es la razón por la que algunas bases de referencia reportan variantes con y sin autocitas; Ioannidis et al. (2019) publican indicadores de autor anotados por campo que incluyen esa distinción.

### Protocolo de auditoría proporcional

```mermaid
flowchart TD
    A[Senal: cambio o patron inusual] --> B[Verificar datos: homonimos, duplicados, cobertura]
    B --> C[Describir el patron con cifras, fuente y fecha]
    C --> D[Listar explicaciones rivales]
    D --> E[Leer las citas en su contexto]
    E --> F[Pedir explicacion a la persona]
    F --> G{Queda sin explicar?}
    G -->|No| H[Cerrar con registro]
    G -->|Si| I[Derivar al organo competente con derecho a respuesta]
```

Dos decisiones de diseño importan. La comprobación de datos va primero, porque un homónimo puede producir el «patrón». Y la comisión describe y deriva: determinar mala conducta corresponde al órgano que tenga esa competencia, con garantías para la persona.

### Defender el sistema, no solo detectar

La detección llega tarde. Es más eficaz reducir el premio por manipular: no usar umbrales de h en decisiones, pedir un número fijo de trabajos para lectura, excluir o reportar aparte las autocitas, rotar indicadores de contexto y publicar el procedimiento de auditoría. Edwards y Roy (2017) argumentan que los incentivos cuantitativos combinados con hipercompetencia pueden erosionar la integridad científica; leído así, el problema es en buena parte de diseño institucional.

## Ejemplo trabajado paso a paso

Perfil sintético de la candidata del caso. Ocho trabajos, una sola fuente.

1. **Estado inicial.** Citas ordenadas: 12, 9, 7, 5, 4, 4, 2, 1. Posición 4 tiene 5 (cumple); posición 5 tiene 4 (no cumple). h = 4. Total: 44.
2. **Calcula la distancia a h = 6.** Se necesitan seis trabajos con 6 o más citas. Ya hay tres (12, 9, 7). Faltan: llevar el de 5 a 6 (+1) y los dos de 4 a 6 (+2 y +2). Total: 5 citas bien dirigidas.
3. **Observa lo ocurrido en ocho meses.** Llegaron 6 citas nuevas, todas desde tres artículos propios: +1 al de 5 y +2 a cada uno de los de 4, más +1 al de 12.
4. **Recalcula.** Nueva lista: 13, 9, 7, 6, 6, 6, 2, 1. La sexta posición tiene 6. h = 6. Total: 50.
5. **Separa autocitas.** Las 6 citas nuevas son autocitas. Sin ellas, la lista es la inicial: h = 4. El salto completo depende de citas propias.
6. **Mide la puntería.** De 6 autocitas, 5 cayeron en los tres trabajos que estaban bajo el umbral de 6 y eran necesarias para cruzarlo. Es el mínimo exacto del paso 2.
7. **Lista rivales.** (a) Autocitación estratégica. (b) Los tres trabajos son la base metodológica directa de los artículos nuevos. (c) Un revisor pidió situar el trabajo en la línea previa.
8. **Lee.** Se abren los tres artículos citantes y se clasifica cada cita: usa un método, usa un dato, contexto general o sin relación discernible. Se pide a la candidata su explicación.
9. **Redacta el informe.** «Entre enero y agosto el h pasó de 4 a 6 (fuente y fechas). El aumento depende por completo de 6 autocitas; excluyéndolas, h = 4. La comisión no extrae del patrón una conclusión sobre intención. Se recomienda evaluar la candidatura por lectura de tres trabajos y sin umbral de h».

## Qué sostiene la evidencia y qué no

Está documentado que los indicadores pueden manipularse (Delgado López-Cózar et al.), que investigadores reportan haber recibido presiones para añadir citas (Wilhite y Fong, 2012) y que existen métodos para buscar estructuras compatibles con carteles (Fister et al., 2016). Que el índice h es sensible a pocas citas dirigidas se demuestra con aritmética.

No está sostenido que un patrón estadístico pruebe intención, ni que exista un porcentaje de autocitas que separe conducta legítima de ilegítima en todos los campos. Las estimaciones de prevalencia dependen del método, el área y la disposición a responder encuestas. Esta clase enseña a reconocer y auditar; no autoriza a acusar a personas identificables ni a publicar listas de sospechosos.

## Ejercicio guiado

En una hoja de cálculo, construye un perfil sintético de diez trabajos. Calcula su h y luego encuentra el número mínimo de citas, y su ubicación, que lo sube en una unidad. Repite excluyendo autocitas inventadas por ti y escribe qué regla de evaluación haría inútil esa maniobra.

## Laboratorio aplicado

Recibe de un compañero dos perfiles sintéticos: uno manipulado y otro legítimo con apariencia sospechosa. Aplica el protocolo de auditoría, redacta un informe de una página para cada uno y compara tu informe con la historia que él diseñó. No uses perfiles de personas reales.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: Una revista duplicó su factor de impacto en un año y el 45 % de las citas nuevas proviene de dos editoriales publicadas en ella misma. ¿Qué puedes afirmar, qué no, y qué tres cosas pedirías antes de escribir la palabra «manipulación»?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B25C04.md).

## Producto de evaluación

Informe de auditoría sobre un perfil sintético: verificación de datos, patrón con cifras, explicaciones rivales, lectura de citas, conclusión acotada y recomendación de diseño.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Clasifica cada petición de un revisor como legítima o potencialmente coercitiva: (a) «Cite tres artículos recientes de esta revista»; (b) «La estimación de la página 6 contradice a Pérez (2020, ficticio); explique la diferencia»; (c) «Recomiendo incorporar mis trabajos sobre el tema».

<details><summary>Solución</summary>

(a) Potencialmente coercitiva: el criterio es la revista y no el contenido. (b) Legítima: identifica la afirmación, la obra y la razón. (c) Potencialmente coercitiva: hay interés propio y ninguna justificación concreta. Ante (a) o (c), lo razonable es pedir por escrito qué punto requiere apoyo y, si procede, informar al editor responsable.

</details>

**Intermedio.** Un perfil sintético tiene citas 15, 11, 8, 6, 6, 5, 3. Calcula su h. Después calcula el h si se excluyen estas autocitas: 3 del trabajo de 8, 2 de uno de los de 6 y 1 del otro trabajo de 6.

<details><summary>Solución</summary>

Lista original: la posición 5 tiene 6 (cumple) y la 6 tiene 5 (no cumple): h = 5. Tras excluir: 15, 11, 5, 4, 5, 5, 3; reordenada: 15, 11, 5, 5, 5, 4, 3. La posición 5 tiene 5 (cumple) y la 6 tiene 4: h sigue en 5. Se retiraron 6 citas sin mover el índice. Que haya autocitas no implica que el h dependa de ellas; por eso se calcula.

</details>

**Avanzado.** En una red sintética, cuatro revistas A, B, C y D emiten 1.000 citas cada una. A dirige 180 a B y B dirige 170 a A. Ninguna otra pareja supera las 40. Diseña el análisis para evaluar la hipótesis de un intercambio pactado, incluyendo qué resultado te haría abandonarla.

<details><summary>Solución</summary>

Primero se describe: la reciprocidad A-B equivale a 18 % y 17 % de las citas emitidas, frente a un máximo de 4 % en las demás parejas. Luego se construye la línea base: similitud temática, tamaño y años anteriores, porque dos revistas del mismo nicho se citarán mucho. Después se miran el tiempo (¿salto abrupto?), la concentración (¿pocos artículos citantes con decenas de referencias a la otra?), la ventana (¿citas dirigidas justo a los dos años que entran en el factor de impacto?) y los editores compartidos. Se abandonaría la hipótesis si la reciprocidad fuera estable por una década, estuviera repartida entre muchos autores sin vínculo y no se concentrara en la ventana del indicador. Incluso si todo apunta en la otra dirección, el análisis sostiene «patrón compatible» y se deriva a quien pueda revisar correspondencia.

</details>

## Errores frecuentes

- **Tomar anomalía por culpa.** La estadística selecciona casos para leer; no establece intención.
- **Fijar un umbral universal de autocitas.** Castiga a campos pequeños y deja pasar la manipulación en campos grandes.
- **No descartar errores de la base.** Homónimos y duplicados fabrican patrones espectaculares.
- **Mirar conteos sin abrir las citas.** La pregunta decisiva, si la cita es necesaria, solo se contesta leyendo.
- **Publicar la sospecha.** Exponer a una persona antes de un proceso con derecho a respuesta puede causar un daño irreparable.
- **Reaccionar añadiendo otro indicador objetivo.** El nuevo indicador hereda el mismo incentivo; la solución suele pasar por bajar lo que se juega en el número.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Identificación de técnicas | Nombra sin definir | Asocia técnica y huella | Añade la explicación inocente de cada huella |
| Cálculo | Sin contrafactual | Recalcula sin autocitas | Calcula la distancia al umbral y la puntería |
| Verificación | Confía en la base | Revisa homónimos y duplicados | Lee citas en contexto |
| Lenguaje | Acusatorio | Descriptivo | Separa patrón, inferencia e intención |
| Recomendación | Ninguna | Deriva con garantías | Propone un rediseño que reduce el incentivo |

## Fuentes de apoyo

- Wilhite, A. W., y Fong, E. A. (2012). *Coercive Citation in Academic Publishing*. Science. [DOI](https://doi.org/10.1126/science.1212540) — Sostiene la existencia de citas coercitivas; lee cómo se construyó la encuesta antes de citar frecuencias.
- Fister, I., Fister, I., y Perc, M. (2016). *Toward the Discovery of Citation Cartels in Citation Networks*. Frontiers in Physics. [DOI](https://doi.org/10.3389/fphy.2016.00049) — Planteamiento del problema de detectar carteles en redes de citación.
- Delgado López-Cózar, E., Robinson-García, N., y Torres-Salinas, D. (2013). *The Google Scholar experiment: How to index false papers and manipulate bibliometric indicators*. Journal of the Association for Information Science and Technology. [DOI](https://doi.org/10.1002/asi.23056) — Demostración experimental de manipulación mediante documentos falsos.
- Fire, M., y Guestrin, C. (2019). *Over-optimization of academic publishing metrics: observing Goodhart's Law in action*. GigaScience. [DOI](https://doi.org/10.1093/gigascience/giz053) — Contexto empírico sobre optimización de métricas; lee métodos y limitaciones.
- Ioannidis, J. P. A., Baas, J., Klavans, R., y Boyack, K. W. (2019). *A standardized citation metrics author database annotated for scientific field*. PLOS Biology. [DOI](https://doi.org/10.1371/journal.pbio.3000384) — Ejemplo de indicadores de autor con tratamiento explícito de autocitas y campo.
- DORA. *San Francisco Declaration on Research Assessment*. [Texto oficial](https://sfdora.org/read/) — Recomendaciones para no evaluar personas ni artículos por el factor de impacto de la revista.

## Para seguir

- [B25C01 — Citas, índice h y métricas básicas](B25C01-citas-indice-h-y-metricas-basicas.md): la aritmética que hace vulnerable al h.
- [B25C02 — Evaluación responsable y métricas editoriales](B25C02-evaluacion-responsable-y-metricas-editoriales.md): cómo diseñar decisiones que premien menos la manipulación.
- [B25C03 — Bibliometría, redes y sesgos](B25C03-bibliometria-redes-y-sesgos.md): las herramientas de red y sus trampas.
- [Solución orientativa de esta clase](../../solutions/B25C04.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B25C03 · Bibliometría, redes y sesgos](B25C03-bibliometria-redes-y-sesgos.md) | [Bloque 25](README.md) · [Índice](../INDEX.md) | [B26C01 · Estudio de la ciencia y reproducibilidad →](../26-metaciencia-y-transformacion-del-sistema-academico/B26C01-estudio-de-la-ciencia-y-reproducibilidad.md) |
<!-- /nav -->
