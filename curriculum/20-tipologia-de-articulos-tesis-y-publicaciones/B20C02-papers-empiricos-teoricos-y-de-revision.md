<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B20C01 · Ensayos, memorias, tesinas y tesis](B20C01-ensayos-memorias-tesinas-y-tesis.md) | [Bloque 20](README.md) · [Índice](../INDEX.md) | [B20C03 · Preprints, informes, datos y software →](B20C03-preprints-informes-datos-y-software.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B20C02 — Papers empíricos, teóricos y de revisión

Bloque: Tipología de artículos, tesis y publicaciones. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Diferenciar métodos y estructura de artículos. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Paper empírico: resultados observacionales o experimentales; teórico: modelo o argumento formal; review: síntesis; revisión sistemática: protocolo explícito de búsqueda y selección; meta-análisis: síntesis cuantitativa compatible.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Una revisión narrativa describe tendencias; una sistemática registra consultas y exclusiones. Un meta-análisis exige medidas compatibles y considera heterogeneidad.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Tres estudios sintéticos con sus intervalos y la combinación de efecto fijo y de efectos aleatorios](../../assets/diagramas/clases/B20C02.svg)

## Caso de apertura

Un equipo docente (caso ficticio) debe decidir antes de marzo si compra licencias de un tutor con IA para 600 estudiantes de álgebra. Le encargan a Diego «un paper que diga si funciona». En dos tardes reúne tres evaluaciones publicadas por grupos distintos: una informa un efecto casi nulo, otra uno modesto y la tercera uno grande. Un asistente de IA le propone promediar los tres números y redactar «la evidencia muestra un efecto positivo de 0,32».

La decisión difícil no es aritmética: puede firmar una revisión narrativa, una sistemática, un meta-análisis, un piloto empírico o un análisis teórico, y cada opción responde otra pregunta y falla de otro modo. Entregar el promedio sería elegir la última operación de un método sin haber hecho ninguna de las anteriores.

## Conceptos clave en detalle

**1. Artículo empírico.** Responde con datos observados o producidos por el propio diseño. *Definición operacional:* se pueden señalar unidad de análisis, muestra, medición, procedimiento y resultado, y otra persona podría intentar repetirlo. *Contraejemplo:* un texto que cuenta «lo probé con mis alumnos y les encantó» reporta una experiencia, sin medición definida ni procedimiento repetible.

**2. Revisión sistemática.** Síntesis en la que búsqueda, selección y extracción siguen un protocolo explícito. *Definición operacional:* otra persona puede ejecutar la misma consulta en las mismas fuentes, aplicar los criterios y reconstruir por qué cada registro entró o salió. *Contraejemplo:* una revisión con un diagrama de flujo añadido después de haber elegido los artículos a mano.

**3. Meta-análisis.** Combinación estadística de estimaciones de estudios que miden algo suficientemente comparable. *Definición operacional:* cada estudio aporta un tamaño de efecto en la misma escala y una medida de incertidumbre, y se reporta la heterogeneidad. *Contraejemplo:* promediar «porcentaje de estudiantes satisfechos» con «puntos ganados en una prueba».

**4. Heterogeneidad.** Variación entre efectos estimados que excede lo atribuible al error muestral. *Definición operacional:* se cuantifica, por ejemplo, con la Q de Cochran, I² o tau², y se intenta explicar con características de los estudios. *Contraejemplo:* tres resultados numéricamente distintos pero con intervalos muy anchos pueden ser compatibles con un único efecto; diferencia visible no equivale a heterogeneidad demostrada.

## Desarrollo

### La pregunta decide la arquitectura

El orden de secciones de un artículo refleja qué debe poder auditar el lector. En un empírico, el riesgo está entre la medición y la conclusión, por eso métodos ocupa el centro. En un teórico, el riesgo está en los supuestos, por eso se declaran antes de derivar. En una revisión sistemática, el riesgo está en qué se incluyó, por eso la selección es un resultado en sí misma.

| Tipo | Pregunta típica | Objeto auditable | Falla característica |
|---|---|---|---|
| Empírico | ¿Cambió Y en esta población? | Diseño y datos | Explicación rival no controlada |
| Teórico | ¿Qué se sigue si vale S? | Supuestos y derivación | Supuesto oculto o conclusión circular |
| Narrativa | ¿Cómo entender este debate? | Cobertura y argumento | Selección a favor de la tesis |
| Sistemática | ¿Qué se ha encontrado sobre P? | Protocolo y flujo de selección | Búsqueda incompleta |
| Meta-análisis | ¿Cuál es la magnitud y cuánto varía? | Efectos, pesos, heterogeneidad | Combinar lo incombinable |

### Efecto fijo y efectos aleatorios

Si se decide combinar, hay que decidir qué se supone. Un modelo de efecto fijo supone que todos los estudios estiman un mismo efecto verdadero y que difieren solo por muestreo; pondera cada uno por el inverso de su varianza. Un modelo de efectos aleatorios supone una distribución de efectos verdaderos y añade a cada varianza la varianza entre estudios, tau². Borenstein y colaboradores (2010) ofrecen una introducción accesible a la diferencia. La consecuencia práctica: con heterogeneidad, el modelo aleatorio reparte los pesos de forma más pareja y produce un intervalo más ancho. Elegir el modelo después de ver cuál da un intervalo más favorable invalida el procedimiento.

### Reportar no es hacer bien

PRISMA 2020 (Page y colaboradores) es una guía de reporte: indica qué informar. Un modelo de lenguaje puede rellenar su lista sobre un trabajo que nunca se hizo, así que cada casilla debe enlazar a un artefacto: consulta guardada, exportación o registro de exclusiones.

## Ejemplo trabajado paso a paso

Volvemos a Diego. Los tres estudios son **sintéticos**: diferencias de medias estandarizadas d con su error estándar.

1. **Comprobar comparabilidad.** Los tres miden rendimiento en álgebra con prueba posterior y grupo de comparación. Se puede considerar una combinación exploratoria.

| Estudio ficticio | d | EE | Peso fijo 1/EE² |
|---|---:|---:|---:|
| A | 0,10 | 0,10 | 100,00 |
| B | 0,30 | 0,12 | 69,44 |
| C | 0,55 | 0,15 | 44,44 |

2. **Estimar con efecto fijo.** La media ponderada es Σ(peso·d)/Σpeso = 0,258. El error estándar es 1/√213,89 = 0,068, y el intervalo de 95 %, aproximadamente 0,12 a 0,39.
3. **Medir heterogeneidad.** Q = Σ peso·(d − 0,258)² = 6,41, con 2 grados de libertad. I² = (6,41 − 2)/6,41 = 68,8 %. Una parte grande de la variación observada no se explica por muestreo, aunque con tres estudios esta estimación es muy inestable.
4. **Estimar tau² (DerSimonian-Laird).** tau² = (Q − gl)/(Σw − Σw²/Σw) = 0,033.
5. **Reestimar con efectos aleatorios.** Con pesos 1/(EE² + tau²), que quedan en 23,5, 21,3 y 18,2, la media es 0,297 y el intervalo de 95 % aproximado, 0,05 a 0,54.
6. **Leer el resultado.** El intervalo aleatorio abarca desde un efecto casi irrelevante hasta uno considerable. Para una compra, esa amplitud es la noticia.
7. **Buscar la fuente de la diferencia.** En la ficha, C fue el único con docentes capacitados durante 20 horas. Es una hipótesis, no un hallazgo: con tres estudios no se puede sostener un análisis de moderadores.
8. **Elegir el producto.** Diego entrega una revisión breve con protocolo, declara que la combinación es exploratoria y recomienda un piloto empírico con capacitación controlada antes de comprar 600 licencias. El «0,32» propuesto no salía de ninguno de los dos modelos.

## Qué sostiene la evidencia y qué no

**Se sostiene:** que existen guías de reporte consensuadas para revisiones sistemáticas (PRISMA 2020) y que los modelos de efecto fijo y de efectos aleatorios responden a supuestos distintos.

**Se sostiene con condiciones:** que un meta-análisis mejora la precisión. Es así cuando los estudios son comparables y la selección no está sesgada; si solo se publicaron los resultados favorables, combinar produce un número preciso y equivocado.

**No se sostiene:** que un tipo de artículo sea superior a otro con independencia de la pregunta, ni que I² tenga umbrales que decidan mecánicamente si se puede combinar.

## Ejercicio guiado

Selecciona tres fuentes y clasifica pregunta, diseño, unidad de análisis, hallazgos y sesgo. Diseña el esquema de un paper por cada método.

## Laboratorio aplicado

Construye un protocolo de revisión, una ficha de extracción y una lista de exclusiones; no cuantifiques efectos incompatibles.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Toda revisión sistemática requiere meta-análisis?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B20C02.md).

## Producto de evaluación

Esquemas de papers y protocolo de revisión.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Asigna un tipo de artículo a cada pregunta: (a) ¿qué instrumentos se han usado para medir dependencia de IA en estudiantes?; (b) ¿disminuye el tiempo de depuración al usar un asistente en este curso?; (c) si la verificación cuesta c y el error cuesta e, ¿cuándo conviene verificar todas las respuestas?

<details><summary>Solución</summary>

(a) Revisión de alcance o sistemática: el objeto es lo ya publicado y se quiere mapearlo con criterios explícitos. (b) Empírico: requiere medición y comparación en ese curso. (c) Teórico: se deriva de supuestos sobre costos y probabilidad de error; después podría contrastarse empíricamente. Fíjate en el verbo de la pregunta: mapear, medir, derivar.

</details>

**Ejercicio 2 (intermedio).** Dos estudios sintéticos informan d = 0,20 con EE = 0,10 y d = 0,50 con EE = 0,20. Calcula la estimación de efecto fijo y explica por qué no queda en el punto medio 0,35.

<details><summary>Solución</summary>

Los pesos son 1/0,10² = 100 y 1/0,20² = 25. La media ponderada es (100·0,20 + 25·0,50)/125 = 32,5/125 = 0,26. Se acerca a 0,20 porque ese estudio tiene la mitad de error estándar y, por tanto, cuatro veces el peso. La ponderación refleja precisión muestral; no corrige un mal diseño: si el estudio preciso tuviera un sesgo serio, la combinación heredaría ese sesgo con mucho peso.

</details>

**Ejercicio 3 (avanzado).** Un manuscrito se titula «Revisión sistemática de tutores con IA». Sus métodos dicen: «buscamos en un buscador académico y con ayuda de un chatbot, y seleccionamos los 18 trabajos más relevantes». Escribe un informe de revisor con cuatro exigencias verificables y propón un título honesto para la versión actual.

<details><summary>Solución</summary>

Exigencias: (1) consultas literales, fuentes, fecha y resultados por fuente; (2) criterios fijados antes de leer y razones de exclusión; (3) existencia comprobada de cada trabajo sugerido por el chatbot; (4) evaluación del riesgo de sesgo o retirada de toda afirmación sobre efectividad. Título honesto hoy: «Panorama narrativo de 18 trabajos sobre tutores con IA».

</details>

## Errores frecuentes

- **Llamar sistemática a una revisión cuidadosa.** El adjetivo describe un procedimiento reproducible, no el esfuerzo invertido.
- **Escribir los criterios de exclusión después de ver los resultados.** Permite, sin mala intención, quitar lo que molesta. Fecha el protocolo antes de extraer.
- **Presentar una teoría que ningún resultado contradiría.** Pregunta qué observación te obligaría a modificarla; si no hay ninguna, falta trabajo.
- **Aceptar referencias producidas por IA sin abrirlas.** Pueden combinar autores reales con títulos inexistentes. Resuelve el identificador y lee la fuente.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Ajuste pregunta-tipo | El tipo se eligió por costumbre | Justifica el tipo por la pregunta | Compara con un tipo rival y explica su costo |
| Protocolo de revisión | Lista de lecturas | Fuentes, consultas, criterios y fecha | Otra persona lo ejecuta y obtiene un conjunto equivalente |
| Ficha de extracción | Resúmenes libres | Campos fijos por estudio | Incluye riesgo de sesgo y localización del dato en la fuente |
| Uso de cifras | Promedios sin escala ni incertidumbre | Efectos con intervalo | Reporta heterogeneidad y análisis de sensibilidad |
| Alcance de la conclusión | Excede los datos | Proporcional al diseño | Indica qué evidencia cambiaría la conclusión |

## Fuentes de apoyo

- Grant y Booth (2009). *A typology of reviews: an analysis of 14 review types and associated methodologies*. Health Information & Libraries Journal. [doi:10.1111/j.1471-1842.2009.00848.x](https://doi.org/10.1111/j.1471-1842.2009.00848.x) — Sostiene la distinción entre tipos de revisión; usa su tabla comparativa.
- Page et al. (2021). *The PRISMA 2020 statement: an updated guideline for reporting systematic reviews*. BMJ. [doi:10.1136/bmj.n71](https://doi.org/10.1136/bmj.n71) — Guía de reporte; lee la lista de verificación.
- Borenstein, Hedges, Higgins y Rothstein (2010). *A basic introduction to fixed-effect and random-effects models for meta-analysis*. Research Synthesis Methods. [doi:10.1002/jrsm.12](https://doi.org/10.1002/jrsm.12) — Base del ejemplo trabajado con dos modelos.
- DerSimonian y Laird (1986). *Meta-analysis in clinical trials*. Controlled Clinical Trials. [doi:10.1016/0197-2456(86)90046-2](https://doi.org/10.1016/0197-2456(86)90046-2) — Estimador de tau² usado en el paso 4.

## Para seguir

- [B20C03 — Preprints, informes, datos y software](B20C03-preprints-informes-datos-y-software.md): qué productos acompañan a cada tipo de artículo.
- [B04C02 — Revisión del estado del arte](../04-metodologia-cientifica/B04C02-revision-del-estado-del-arte.md): la base de búsqueda y lectura que esta clase da por conocida.
- [B23C01 — Arquitectura del manuscrito e IMRaD](../23-ingenieria-de-papers-asistida-por-ia/B23C01-arquitectura-del-manuscrito-e-imrad.md): cómo se escribe el artículo empírico.
- [B26C01 — Estudio de la ciencia y reproducibilidad](../26-metaciencia-y-transformacion-del-sistema-academico/B26C01-estudio-de-la-ciencia-y-reproducibilidad.md): por qué la selección de lo publicable afecta a cualquier síntesis.


- [B20C04 — Revisión sistemática paso a paso](B20C04-revision-sistematica-paso-a-paso.md) y [B20C05 — Metaanálisis](B20C05-metanalisis.md): la ejecución completa de lo que aquí se introduce.

## Lecturas y fuentes de partida

- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.
- [European Higher Education Area, Qualification Frameworks](https://ehea.info/bologna-policy/qualification-frameworks/). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B20C01 · Ensayos, memorias, tesinas y tesis](B20C01-ensayos-memorias-tesinas-y-tesis.md) | [Bloque 20](README.md) · [Índice](../INDEX.md) | [B20C03 · Preprints, informes, datos y software →](B20C03-preprints-informes-datos-y-software.md) |
<!-- /nav -->
