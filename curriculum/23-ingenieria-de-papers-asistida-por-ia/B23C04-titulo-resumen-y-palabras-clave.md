<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B23C03 · Revisión editorial, defensa y respuesta a pares](B23C03-revision-editorial-defensa-y-respuesta-a-pares.md) | [Bloque 23](README.md) · [Índice](../INDEX.md) | [B23C05 · Preparar un envío editorial →](B23C05-preparar-un-envio-editorial.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B23C04 — Título, resumen y palabras clave

Bloque: Ingeniería de papers asistida por IA. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Hacer encontrable un trabajo sin exagerarlo. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

El título identifica el objeto y el tipo de estudio; el resumen permite decidir si vale la pena leer el texto completo; las palabras clave conectan el trabajo con los términos que usará quien lo busca. Los tres compiten por atención y los tres pueden prometer más de lo que el cuerpo sostiene.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar.

![Escalera de fuerza de cinco títulos para un mismo estudio piloto, desde el que no se encuentra hasta el que exagera, con la zona defendible marcada](../../assets/diagramas/clases/B23C04.svg)

## Caso de apertura

Un equipo ficticio evaluó durante un semestre un sistema de recordatorios por mensaje de texto en dos centros de salud rurales. La inasistencia a controles bajó de 24 % a 19 %. No hubo asignación aleatoria y, en el mismo semestre, uno de los centros estrenó una línea de transporte. El borrador se titula «Los SMS reducen el ausentismo en salud rural».

La coordinadora teme que ese título sea citado en un informe ministerial como prueba de efecto. El primer autor responde que la alternativa prudente, «Análisis exploratorio de la asistencia a controles en dos establecimientos», no la va a encontrar nadie que busque recordatorios por SMS. Los dos tienen razón: un título puede fallar por exagerar y puede fallar por esconder. Le piden a un asistente de IA diez opciones y ocho contienen verbos causales. La decisión es qué escribir en las tres piezas de texto que leerá el 95 % de la gente que se cruce con el trabajo, y con qué criterio rechazar las otras versiones.

## Conceptos clave en detalle

**Encontrabilidad.** Probabilidad de que el trabajo aparezca ante quien lo necesita y sea reconocido como pertinente. *Definición operacional:* se prueba escribiendo cinco consultas que haría un lector objetivo y comprobando cuántos de sus términos están en título, resumen o palabras clave. *Contraejemplo:* un título ingenioso con un juego de palabras que no contiene ni la intervención ni el problema.

**Fuerza de la afirmación.** Grado de compromiso causal y de generalidad que expresa una frase. *Definición operacional:* se ubica en una escala: describe, asocia, sugiere efecto, afirma efecto, generaliza el efecto. *Contraejemplo:* «se asoció con» en el cuerpo y «redujo» en el título para el mismo hallazgo.

**Spin.** Presentación que hace parecer más favorables los resultados de lo que son. Boutron et al. (2010) lo estudiaron en informes de ensayos aleatorizados cuyo desenlace primario no fue estadísticamente significativo. *Definición operacional:* existe una versión de la misma información, igual de breve, que dejaría al lector con menos confianza y sería más fiel. *Contraejemplo:* destacar un resultado positivo que era el desenlace primario preespecificado y reportar junto a él su incertidumbre.

**Resumen estructurado.** Resumen con apartados fijos, por ejemplo contexto, métodos, resultados y conclusión. *Definición operacional:* cada apartado puede auditarse contra la sección correspondiente del manuscrito. *Contraejemplo:* un párrafo que dedica seis frases a la importancia del tema y una a lo que se hizo.

**Palabra clave.** Término declarado para indexación o búsqueda. *Definición operacional:* corresponde a una expresión que usa la comunidad lectora o a un descriptor de un vocabulario controlado, como MeSH en biomedicina. *Contraejemplo:* «innovación», «impacto», «IA» en un trabajo que no estudia ninguna de las tres cosas.

**Calificador de alcance.** Fragmento que fija dónde, en quién, cuándo o con qué diseño vale lo dicho. *Definición operacional:* al eliminarlo, la frase pasa a ser falsa o no comprobada. *Contraejemplo:* «un estudio interesante sobre»; se puede borrar sin cambiar nada.

## Desarrollo

### Anatomía de un título defendible

Un título informativo suele necesitar cuatro piezas: fenómeno o problema, intervención o variable de interés, contexto y tipo de estudio. No siempre caben las cuatro, y el orden de sacrificio importa: lo último que se elimina es aquello sin lo cual el lector inferiría algo falso. La longitud es una restricción real; Letchford, Moat y Preis (2015) encontraron una asociación entre títulos más cortos y más citas en su muestra, hallazgo correlacional que no autoriza a recortar calificadores esperando ganar citas.

| Versión | Encontrable | Fuerza | Diagnóstico |
|---|---|---|---|
| «Mensajes que curan distancias» | No | Indefinida | Ingenioso y opaco |
| «Análisis de asistencia en dos establecimientos» | Poco | Describe | Esconde la intervención |
| «Recordatorios por SMS y asistencia a controles en dos centros rurales: estudio antes-después» | Sí | Asocia | Defendible |
| «Los SMS reducen el ausentismo rural» | Sí | Afirma efecto | El diseño no lo sostiene |
| «La salud móvil resuelve el ausentismo» | Sí | Generaliza | Spin |

### El resumen como compresión con pérdidas controladas

Comprimir obliga a perder información. La disciplina consiste en decidir qué pérdidas son admisibles. Se puede perder detalle de procedimiento. No se puede perder el diseño, el tamaño de la muestra, el resultado principal con su magnitud ni la limitación que cambiaría la interpretación. Una prueba útil: entrega solo el resumen a alguien y pídele que escriba el titular de prensa que haría con él. Si su titular te parece falso, el resumen lo permitió. Sumner et al. (2014) encontraron que la exageración en noticias de salud se asociaba fuertemente con exageración ya presente en los comunicados de prensa académicos: la cadena de amplificación suele empezar cerca de los autores.

### Procedimiento de trabajo

```mermaid
flowchart TD
    A[Manuscrito con resultados cerrados] --> B[Escribir la afirmacion mas fuerte que el diseno permite]
    B --> C[Listar 5 consultas de un lector objetivo]
    C --> D[Redactar titulo y resumen]
    D --> E{Algun verbo excede el diseno?}
    E -->|Si| D
    E -->|No| F{Las consultas encuentran sus terminos?}
    F -->|No| G[Ajustar terminos y palabras clave]
    G --> D
    F -->|Si| H[Prueba del titular con otra persona]
    H -->|Titular falso| D
    H -->|Titular fiel| I[Registrar version y fecha]
```

### Pedir ayuda a la IA sin heredar su entusiasmo

Los modelos tienden a producir títulos con el registro de lo que abunda en sus textos de entrenamiento, que incluye mucho lenguaje promocional. Tres restricciones mejoran el resultado: entregar el diseño del estudio junto con el texto, dar una lista de verbos prohibidos para ese diseño (en uno observacional: reduce, mejora, previene, causa) y pedir que cada opción indique qué frase del manuscrito la respalda. Después se revisa igual, porque un modelo puede citar como respaldo una frase que no dice eso. Las traducciones merecen una pasada propia: «is associated with» traducido como «influye en» sube un peldaño la fuerza de la afirmación sin que nadie lo haya decidido.

## Ejemplo trabajado paso a paso

Retomamos el estudio ficticio de los recordatorios. Cifras sintéticas: 500 controles agendados antes y 500 después.

1. **Calcula lo que se observó.** Antes: 120 inasistencias de 500, 24 %. Después: 95 de 500, 19 %.
2. **Expresa la magnitud de dos formas.** Diferencia absoluta: 5 puntos porcentuales. Diferencia relativa: 5/24 ≈ 20,8 %. «Cayó un 21 %» y «cayó 5 puntos» describen lo mismo e impresionan distinto; el resumen dará ambos denominadores.
3. **Fija el peldaño máximo.** Antes-después, sin grupo de comparación y con un cambio concurrente de transporte: el máximo es «asocia».
4. **Escribe cinco consultas objetivo.** «recordatorios SMS controles», «inasistencia atención primaria», «ausentismo salud rural», «mensajes de texto citas médicas», «mHealth asistencia».
5. **Audita el borrador de título.** «Los SMS reducen el ausentismo en salud rural»: contiene términos buscables y usa «reducen», que excede el paso 3. Se rechaza.
6. **Reescribe.** «Recordatorios por SMS e inasistencia a controles en dos centros de salud rurales: estudio antes-después».
7. **Redacta el resumen por apartados.** Contexto: la inasistencia interrumpe el seguimiento. Métodos: comparación antes-después en dos centros, 500 controles por periodo. Resultados: la inasistencia pasó de 120/500 (24 %) a 95/500 (19 %). Limitaciones: sin grupo de comparación; un centro incorporó transporte en el mismo periodo. Conclusión: los datos justifican una evaluación controlada y no permiten atribuir el cambio a los mensajes.
8. **Elige palabras clave.** «mensajes de texto», «sistemas recordatorios», «pacientes que no asisten», «atención primaria», «salud rural»; antes de enviar, se comprueban los descriptores exactos en el vocabulario que pida el destino.
9. **Prueba del titular.** Una colega lee solo el resumen y escribe: «Piloto con SMS coincide con menos inasistencias; falta saber si fue por los mensajes». Se acepta.

## Qué sostiene la evidencia y qué no

Hay evidencia empírica de que el spin aparece en títulos, resúmenes y conclusiones de ensayos publicados (Boutron et al., 2010) y de que la exageración en comunicados se asocia con exageración en noticias (Sumner et al., 2014). Ambos trabajos estudian literatura biomédica y de salud; extender sus frecuencias a otras áreas no está justificado.

No está establecido que exista una longitud de título óptima, que acortar cause más citas ni que un resumen estructurado sea superior para todo género. Tampoco hay un algoritmo de buscador estable para el cual «optimizar»: los criterios de ordenamiento de las plataformas cambian y no suelen ser transparentes. Los límites de palabras y el número de palabras clave los fija cada destino; compruébalos en sus instrucciones vigentes.

## Ejercicio guiado

Toma un artículo propio o uno sintético y produce cinco títulos, uno por cada peldaño de fuerza. Marca cuál es el máximo que permite su diseño y justifica en dos frases por qué el peldaño siguiente queda prohibido.

## Laboratorio aplicado

Escribe un resumen de 200 a 250 palabras por apartados. Entrégalo, sin el manuscrito, a otra persona y pídele un titular. Compara su titular con tu conclusión, corrige el resumen y conserva ambas versiones.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: Una encuesta única a 300 docentes encontró que quienes usan rúbricas reportan menos reclamos de notas. ¿Qué título y qué frase de conclusión escribirías, y qué verbo no podrías usar?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B23C04.md).

## Producto de evaluación

Ficha de difusión: título, resumen por apartados, palabras clave con su justificación de búsqueda y registro de versiones descartadas con el motivo.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Ubica cada frase en la escala (describe, asocia, sugiere efecto, afirma efecto, generaliza): (a) «El 31 % de los repositorios revisados no tenía licencia»; (b) «La revisión en parejas previene defectos»; (c) «El tiempo de sueño se correlacionó con la nota»; (d) «Los resultados son compatibles con un beneficio del tutorial».

<details><summary>Solución</summary>

(a) Describe. (b) Generaliza el efecto: verbo causal, en presente y sin contexto. (c) Asocia. (d) Sugiere efecto. Fíjate en que (b) es la más corta y la más fácil de recordar; por eso es también la que más circula sin sus condiciones.

</details>

**Intermedio.** Un resumen ficticio dice: «El tutor automático duplicó la tasa de finalización». En el cuerpo, la finalización pasó de 4 de 200 estudiantes a 8 de 200. Reescribe la frase.

<details><summary>Solución</summary>

«La finalización pasó de 4/200 (2 %) a 8/200 (4 %), una diferencia de 2 puntos porcentuales». «Duplicó» es aritméticamente cierto y oculta que se trata de cuatro personas; además atribuye el cambio al tutor, cosa que solo corresponde si el diseño lo permite. La versión corregida da conteos, denominadores y diferencia absoluta.

</details>

**Avanzado.** Tu ensayo aleatorizado ficticio no encontró diferencia en el desenlace primario (retención a 6 meses) y sí en uno de siete desenlaces secundarios (satisfacción). Redacta título y conclusión del resumen sin spin, y describe cómo sería la versión con spin.

<details><summary>Solución</summary>

Título: «Tutorías entre pares y retención a seis meses en primer año: ensayo aleatorizado». Conclusión: «No se observó una diferencia clara en el desenlace primario, la retención a seis meses. Uno de siete desenlaces secundarios, satisfacción, favoreció a la intervención; dado el número de comparaciones, debe tratarse como exploratorio». La versión con spin titularía «Las tutorías entre pares mejoran la experiencia en primer año», abriría el resumen con la satisfacción y relegaría la retención a una subordinada. Ninguna de sus frases sería literalmente falsa, y ahí está su peligro.

</details>

## Errores frecuentes

- **Escribir el título antes de tener los resultados.** El texto se organiza para cumplir la promesa.
- **Dar solo el cambio relativo.** Con tasas base pequeñas, un porcentaje grande puede corresponder a muy pocos casos.
- **Quitar el tipo de estudio para ahorrar palabras.** Es a menudo el calificador que impide leer causalidad.
- **Elegir palabras clave por prestigio.** Términos de moda atraen a lectores que no necesitan el trabajo y no llegan a quienes sí.
- **Traducir sin auditar los verbos.** La fuerza causal puede cambiar entre la versión en inglés y la versión en español.
- **Dejar que el comunicado diga lo que el resumen no se atrevió.** La disciplina termina cuando termina el último texto que firmas sobre el trabajo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Fuerza de la afirmación | Excede el diseño | Coincide con el diseño | Justifica por qué el peldaño siguiente está prohibido |
| Encontrabilidad | Sin términos buscables | Cubre las consultas principales | Probada con consultas escritas y vocabulario verificado |
| Resumen | Faltan resultados o límites | Diseño, muestra, magnitud y límite | Supera la prueba del titular con un lector externo |
| Magnitudes | Solo relativas | Conteos y denominadores | Absolutas y relativas, con incertidumbre cuando existe |
| Uso de IA | Acepta la primera opción | Revisa cada opción | Documenta opciones rechazadas y por qué |

## Fuentes de apoyo

- Boutron, I., et al. (2010). *Reporting and Interpretation of Randomized Controlled Trials With Statistically Nonsignificant Results for Primary Outcomes*. JAMA. [DOI](https://doi.org/10.1001/jama.2010.651) — Sostiene el concepto de spin; lee la clasificación de estrategias y sus ejemplos en resumen y conclusiones.
- Sumner, P., et al. (2014). *The association between exaggeration in health related science news and academic press releases: retrospective observational study*. BMJ. [DOI](https://doi.org/10.1136/bmj.g7015) — Sostiene la cadena comunicado-noticia; lee resultados y la discusión sobre qué permite inferir un diseño observacional.
- Letchford, A., Moat, H. S., y Preis, T. (2015). *The advantage of short paper titles*. Royal Society Open Science. [DOI](https://doi.org/10.1098/rsos.150266) — Evidencia correlacional sobre longitud del título y citas; lee métodos antes de convertirla en regla.
- National Library of Medicine. *Medical Subject Headings (MeSH)*. [Sitio oficial](https://www.nlm.nih.gov/mesh/meshhome.html) — Ejemplo de vocabulario controlado para elegir palabras clave en biomedicina.

## Para seguir

- [B23C01 — Arquitectura del manuscrito e IMRaD](B23C01-arquitectura-del-manuscrito-e-imrad.md): de dónde salen las afirmaciones que aquí se comprimen.
- [B23C05 — Preparar un envío editorial](B23C05-preparar-un-envio-editorial.md): dónde se usan título, resumen y palabras clave.
- [B25C04 — Manipulación de métricas](../25-metricas-bibliometricas-citas-e-indice-h/B25C04-manipulacion-de-metricas.md): la frontera entre hacer encontrable un trabajo y manipular su visibilidad.
- [Solución orientativa de esta clase](../../solutions/B23C04.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B23C03 · Revisión editorial, defensa y respuesta a pares](B23C03-revision-editorial-defensa-y-respuesta-a-pares.md) | [Bloque 23](README.md) · [Índice](../INDEX.md) | [B23C05 · Preparar un envío editorial →](B23C05-preparar-un-envio-editorial.md) |
<!-- /nav -->
