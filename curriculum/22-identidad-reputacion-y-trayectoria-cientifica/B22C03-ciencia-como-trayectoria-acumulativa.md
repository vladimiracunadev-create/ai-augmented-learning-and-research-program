<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B22C02 · Portafolio, contribuciones y trayectoria](B22C02-portafolio-contribuciones-y-trayectoria.md) | [Bloque 22](README.md) · [Índice](../INDEX.md) | [B23C01 · Arquitectura del manuscrito e IMRaD →](../23-ingenieria-de-papers-asistida-por-ia/B23C01-arquitectura-del-manuscrito-e-imrad.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B22C03 — Ciencia como trayectoria acumulativa

Bloque: Identidad, reputación y trayectoria científica. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Construir líneas sostenibles y comunicación profesional. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Línea de investigación: preguntas relacionadas y contribuciones acumulativas. Reputación: confianza construida por transparencia, corrección y aportes revisados.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Investigar agentes de software puede comenzar con evaluación de trazabilidad, continuar con independencia cognitiva y luego reproducibilidad en varios entornos.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Reparto de 264 horas anuales en hitos de investigación y margen para correcciones](../../assets/diagramas/clases/B22C03.svg)

## Caso de apertura

En enero, Lucía se propone publicar doce preprints en el año sobre evaluación de tutores con IA (caso ficticio). Tiene un empleo de jornada completa y unas seis horas semanales para investigar. En abril ha subido cuatro. En mayo, una lectora le escribe: el conjunto de prueba del segundo contiene ejemplos que también estaban en los materiales con los que ajustó el tutor. El tercero y el cuarto reutilizan ese conjunto.

Puede seguir al ritmo previsto y añadir una nota al pie en el quinto, o detener la producción dos meses para rehacer tres trabajos, publicar correcciones y ver cómo su contador anual se desploma. La decisión es difícil porque el sistema que ella misma diseñó premia la primera opción. Esta clase trata de cómo diseñar una línea de trabajo en la que la segunda sea la respuesta normal.

## Conceptos clave en detalle

**1. Línea de investigación.** Secuencia de preguntas en la que cada trabajo depende de lo aprendido en los anteriores. *Definición operacional:* puedes dibujar qué resultado de A hace posible o necesaria la pregunta de B. *Contraejemplo:* cinco artículos sobre cinco herramientas de moda, intercambiables de orden.

**2. Acumulación.** Aumento de lo que puede darse por establecido, con su alcance. *Definición operacional:* al final del periodo existe un artefacto o afirmación que otros pueden usar sin rehacer tu trabajo. *Contraejemplo:* más páginas sobre la misma pregunta abierta, sin reducir ninguna incertidumbre.

**3. Hito adaptable.** Punto de control con un producto y una decisión asociada. *Definición operacional:* tiene fecha, evidencia de cumplimiento y regla para continuar, cambiar o detener. *Contraejemplo:* «avanzar en el manuscrito durante marzo».

**4. Reputación.** Confianza que otros depositan en tu trabajo a partir de su historial. *Definición operacional:* se observa en conductas ajenas: reutilizan, invitan a revisar, preguntan antes de decidir. *Contraejemplo:* el número de seguidores.

**5. Política de corrección.** Reglas escritas, antes de necesitarlas, sobre cómo se atiende un error. *Definición operacional:* define canal de aviso, plazo de respuesta, niveles de gravedad y qué se publica en cada uno. *Contraejemplo:* reemplazar el PDF en silencio.

## Desarrollo

### Diseñar desde la capacidad

Un plan empieza por las horas disponibles, no por los productos deseados. Se estiman horas brutas, se reserva margen para imprevistos y correcciones, y solo el resto se asigna a hitos. Si el plan no cabe, se recorta alcance antes de empezar.

### Puntos de decisión

```mermaid
flowchart TD
    A[Revisión: ¿la pregunta sigue abierta?] -->|No| Z[Cambiar pregunta y registrar por qué]
    A -->|Sí| B[Prototipo: ¿se puede medir?]
    B -->|No| Z
    B -->|Sí| C[Comparación contra línea base]
    C --> D[Revisión externa]
    D -->|Objeción grave| C
    D -->|Sin objeción grave| E[Manuscrito]
    E --> F[Mantenimiento y correcciones]
```

Lo importante del diagrama son las flechas hacia atrás. Un plan sin ellas convierte cualquier hallazgo incómodo en un retraso culpable.

### Correcciones proporcionales

| Gravedad | Ejemplo | Respuesta |
|---|---|---|
| Menor | Errata en una cita | Nueva versión con nota de cambios |
| Sustantiva | Cifra mal calculada, conclusión intacta | Versión nueva, explicación pública, datos recalculados |
| Mayor | La conclusión principal no se sostiene | Aviso visible, suspensión del uso, contacto con quienes dependen del trabajo |
| Material no autorizado | Datos personales publicados | Restringir acceso primero; después, explicar lo que pueda explicarse |

Cuando interviene una revista o un servidor, su procedimiento de corrección o retirada manda sobre esta tabla.

### Qué se comunica y a quién

La comunicación profesional acompaña a la acumulación: una página de la línea con preguntas, estado y próximos hitos; notas breves cuando algo cambia; mensajes precisos a quienes pueden criticar. Separa versiones públicas y privadas: los borradores, datos sin permiso de difusión y correspondencia de revisión permanecen privados. Y ten presente que los incentivos externos empujan hacia lo contable: el Manifiesto de Leiden (Hicks et al., 2015) y los Principios de Hong Kong (Moher et al., 2020) argumentan por evaluaciones que no se reduzcan a contar. Tu plan personal puede adoptar ese criterio aunque tu entorno tarde en hacerlo.

## Ejemplo trabajado paso a paso

Replanificamos el año de Lucía. Estimaciones **sintéticas**.

1. **Horas brutas.** 6 horas semanales por 44 semanas útiles: 264 horas.
2. **Margen.** Reserva 25 % para imprevistos y correcciones: 66 horas. Quedan 198 asignables.
3. **Problema prioritario.** «¿Cuánto cae la exactitud declarada de un tutor cuando se elimina la contaminación entre ajuste y prueba?». Convierte su error en la pregunta.
4. **Asignación.** Revisión 35 h, prototipo de detección 55 h, comparación 50 h, revisión externa 18 h, manuscrito 40 h. Suma: 198 h.
5. **Calendario.** A 6 h por semana, la revisión ocupa unas 6 semanas, el prototipo 9, la comparación 8, la revisión externa 3 y el manuscrito 7: 33 semanas. Las 11 restantes, hasta 44, corresponden al margen (66/6).
6. **Reglas de decisión.** Si al final de la semana 15 el detector no identifica al menos los casos de contaminación ya conocidos, se reduce el alcance a un informe metodológico.
7. **Corrección en curso.** Los tres preprints afectados reciben en la semana 1 un aviso visible, con cargo a 12 horas del margen. Margen restante: 54 horas.
8. **Balance.** El año producirá un manuscrito en vez de doce, tres correcciones públicas y un detector reutilizable. Ese último artefacto es lo que hace posible la pregunta del año siguiente.

## Qué sostiene la evidencia y qué no

**Se sostiene:** que el reconocimiento científico tiende a acumularse de manera desigual a favor de quien ya lo tiene, patrón descrito por Merton (1968), y que hay propuestas influyentes para evaluar más allá del conteo.

**Se sostiene con matices:** que una línea sostenida produce más conocimiento útil que trabajos dispersos. Es razonable en muchos campos, pero la exploración amplia también genera hallazgos.

**No se sostiene:** que exista una frecuencia de publicación óptima para todos, ni que corregir públicamente garantice conservar o ganar reputación; es lo debido aun cuando tenga costos.

**Queda abierto:** cómo cambiarán los criterios de productividad cuando producir texto con apariencia de artículo cueste muy poco.

## Ejercicio guiado

Diseña un plan de 12 meses con hitos adaptables: revisión, prototipo, comparación, revisión externa y manuscrito; prioriza un problema concreto.

## Laboratorio aplicado

Organiza versiones públicas y privadas; define cómo corregirás afirmaciones equivocadas y retirarás material no autorizado.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Un artículo por semana es un indicador suficiente de éxito?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B22C03.md).

## Producto de evaluación

Roadmap personal y política de corrección.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Reescribe como hito adaptable: «en marzo trabajaré en la revisión de literatura».

<details><summary>Solución</summary>

«Al 31 de marzo tendré una matriz de 25 trabajos con pregunta, método y limitación de cada uno. Si al menos dos responden ya mi pregunta con un diseño comparable, reformularé antes de construir el prototipo». Tiene fecha, producto comprobable y regla de decisión. Los números pueden ser otros.

</details>

**Ejercicio 2 (intermedio).** Dispones de 4 horas semanales durante 40 semanas y quieres reservar 20 % de margen. Tu plan pide revisión 40 h, experimento 70 h y manuscrito 45 h. ¿Cabe? Si no, propón un recorte.

<details><summary>Solución</summary>

Horas brutas: 160. Margen: 32. Asignables: 128. El plan pide 155, de modo que faltan 27 horas. Un recorte coherente actúa sobre el alcance: reducir el experimento de 70 a 48 h usando una sola condición en vez de dos y la revisión a 35 h deja 35 + 48 + 45 = 128. Eliminar el margen haría «caber» el plan solo en el papel.

</details>

**Ejercicio 3 (avanzado).** Un curso de otra institución usa tu benchmark publicado para calificar trabajos. Descubres que 40 de sus 300 ítems tienen la respuesta de referencia equivocada. Redacta la secuencia de actuación y el aviso público en menos de 70 palabras.

<details><summary>Solución</summary>

Es un error mayor (13,3 % de los ítems y uso para calificar). Secuencia: confirmar con una segunda revisión; contactar hoy al curso; publicar el aviso; publicar versión corregida conservando la anterior marcada; recalcular resultados propios que dependan del benchmark; añadir una prueba que habría detectado el error. Aviso posible: «El benchmark v1.2 contiene al menos 40 de 300 respuestas de referencia erróneas. No lo uses para calificar ni comparar sistemas. Lista de ítems: [enlace]. Publicaremos v1.3 con notas de cambios y avisaremos aquí. Gracias a quien lo detecte por revisar el resto».

</details>

## Errores frecuentes

- **Planificar por cuota de productos.** Convierte cada problema de calidad en una amenaza a la meta.
- **Asignar el 100 % de las horas.** El primer imprevisto se paga con revisión o con descanso.
- **No escribir reglas de abandono.** Sin ellas, el costo hundido decide por ti.
- **Corregir en silencio.** Quien citó o reutilizó la versión anterior no se entera y sigue propagando el error.
- **Confundir visibilidad con reputación.** La primera se puede comprar; la segunda depende de conductas ajenas a lo largo del tiempo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Problema prioritario | Tema amplio | Pregunta concreta | Muestra qué habilita para el año siguiente |
| Capacidad | No estimada | Horas y margen explícitos | Recalcula ante un escenario adverso |
| Hitos | Actividades | Producto y fecha | Regla de continuar, cambiar o detener |
| Política de corrección | Ausente | Niveles y respuestas | Ensayada con un caso |
| Público y privado | Sin distinguir | Clasificación de materiales | Procedimiento de retirada de material no autorizado |

## Fuentes de apoyo

- Hicks, Wouters, Waltman, de Rijcke y Rafols (2015). *Bibliometrics: The Leiden Manifesto for research metrics*. Nature. [doi:10.1038/520429a](https://doi.org/10.1038/520429a) — Principios para no reducir la evaluación a conteos.
- Moher et al. (2020). *The Hong Kong Principles for assessing researchers: Fostering research integrity*. PLOS Biology. [doi:10.1371/journal.pbio.3000737](https://doi.org/10.1371/journal.pbio.3000737) — Qué prácticas valorar en una trayectoria.
- Merton (1968). *The Matthew Effect in Science*. Science. [doi:10.1126/science.159.3810.56](https://doi.org/10.1126/science.159.3810.56) — Acumulación desigual de reconocimiento.
- DORA. *San Francisco Declaration on Research Assessment*. [Página oficial](https://sfdora.org/read/) — Recomendaciones sobre evaluación de la investigación.
- NISO. *CRediT, Contributor Role Taxonomy*. [Página oficial](https://credit.niso.org/) — Los catorce roles para declarar quién hizo qué.
- Zenodo. *Reserve a DOI*. [Página oficial](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/) — Cómo se obtiene un DOI para datos, código o documentos antes de publicar el depósito.

## Para seguir

- [B22C02 — Portafolio, contribuciones y trayectoria](B22C02-portafolio-contribuciones-y-trayectoria.md): cómo se documenta cada paso de la línea.
- [B19C02 — Recursos, tiempo y costo de investigación](../19-investigacion-cientifica-independiente/B19C02-recursos-tiempo-y-costo-de-investigacion.md): presupuesto detrás del plan de horas.
- [B29C03 — Fraude científico, conflicto y corrección](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C03-fraude-cientifico-conflicto-y-correccion.md): correcciones y retractaciones en detalle.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B22C02 · Portafolio, contribuciones y trayectoria](B22C02-portafolio-contribuciones-y-trayectoria.md) | [Bloque 22](README.md) · [Índice](../INDEX.md) | [B23C01 · Arquitectura del manuscrito e IMRaD →](../23-ingenieria-de-papers-asistida-por-ia/B23C01-arquitectura-del-manuscrito-e-imrad.md) |
<!-- /nav -->
