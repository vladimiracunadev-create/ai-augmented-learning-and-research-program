<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B24C03 · Escala alternativa de aportes científicos](../24-reconocimiento-academico-basado-en-contribuciones/B24C03-escala-alternativa-de-aportes-cientificos.md) | [Bloque 25](README.md) · [Índice](../INDEX.md) | [B25C02 · Evaluación responsable y métricas editoriales →](B25C02-evaluacion-responsable-y-metricas-editoriales.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B25C01 — Citas, índice h y métricas básicas

Bloque: Métricas bibliométricas, citas e índice h. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Calcular indicadores sin confundirlos con calidad. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

El índice h es el mayor entero h tal que hay al menos h trabajos con h o más citas. Citas miden referencias registradas, no necesariamente aprobación.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Con citas 12, 8, 4, 3, 1, h=3: el cuarto trabajo tiene 3 citas, no 4. El total es 28 y media 5,6; estas métricas no prueban rigor.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Barras de citas de ocho trabajos sintéticos y el cuadrado que determina un índice h igual a 5](../../assets/diagramas/clases/B25C01.svg)

## Caso de apertura

Una comisión interna, ficticia, debe repartir un fondo de viajes entre dos postdoctorandas. Alguien pegó en la hoja de cálculo el índice h de cada una: 11 y 6. «Entonces está resuelto». Otra persona abre los perfiles. El h de 11 viene de un buscador académico que indexa preprints, tesis y pósters, y corresponde a alguien con nueve años desde su primer artículo en inmunología, casi siempre en consorcios de treinta autores. El h de 6 viene de una base curada, con cuatro años de carrera en historia de la ciencia y la mitad de su producción en capítulos de libro que esa base no recoge.

Los dos números están bien calculados y la comparación no significa nada. La comisión tiene que decidir si normaliza, si recalcula en una misma fuente, si usa otro indicador o si reconoce que para un fondo de viajes la pregunta pertinente es qué va a hacer cada una en el congreso. Antes de poder discutir eso con seriedad hay que saber calcular los indicadores a mano y saber qué borra cada uno.

## Conceptos clave en detalle

**Cita registrada.** Referencia de un documento a otro que una base de datos ha detectado y enlazado. *Definición operacional:* un conteo de citas lleva siempre fuente y fecha de consulta. *Contraejemplo:* «este artículo tiene 140 citas» sin decir dónde ni cuándo; otra base puede dar 85.

**Índice h.** Propuesto por Hirsch (2005): el mayor entero h tal que h trabajos tienen al menos h citas cada uno. *Definición operacional:* se ordenan los trabajos de más a menos citados y se busca la última posición cuyo conteo es mayor o igual que la posición. *Contraejemplo:* llamar h al número de trabajos con al menos una cita.

**Media de citas.** Total de citas dividido por número de trabajos. *Definición operacional:* se reporta con el tamaño del conjunto y junto a la mediana. *Contraejemplo:* describir como «típico» un perfil con media de 40 cuando un solo trabajo aporta el 90 % de las citas.

**Mediana de citas.** Valor central de la lista ordenada. *Definición operacional:* con n par, es el promedio de los dos valores centrales. *Contraejemplo:* usar la mediana para hablar del impacto total de un programa; es insensible precisamente a los trabajos excepcionales.

**Ventana de citación.** Periodo durante el cual se cuentan las citas. *Definición operacional:* se declara inicio y fin, y se comparan trabajos con ventanas iguales. *Contraejemplo:* comparar un artículo de 2012 con uno de 2024 por citas acumuladas.

**Normalización por campo.** Comparación de un conteo con el valor de referencia de trabajos de área, año y tipo documental similares. *Definición operacional:* cociente entre citas observadas y citas medias del grupo de referencia, con el grupo declarado. *Contraejemplo:* dividir por el promedio de «ciencia en general».

## Desarrollo

### Qué comprime el índice h

El h toma una lista de números y devuelve uno. Es útil entender qué se pierde. Todo lo que ocurre por encima del cuadrado h × h es invisible: un trabajo puede pasar de 30 a 3.000 citas sin moverlo. Todo lo que ocurre en la cola también: veinte trabajos con dos citas no suman nada a un h de 5. Por construcción no puede superar el número de trabajos, no baja con la inactividad y tiende a crecer con los años. Waltman (2016) revisa estas propiedades y las de muchos indicadores alternativos, incluidas inconsistencias del h al comparar o agregar perfiles.

```mermaid
flowchart TD
    A[Lista de trabajos de una fuente y fecha] --> B[Deduplicar y verificar autoria]
    B --> C[Ordenar de mayor a menor por citas]
    C --> D[Recorrer posiciones i = 1, 2, 3...]
    D --> E{citas en i >= i?}
    E -->|Si| F[h = i, seguir]
    F --> D
    E -->|No| G[Detenerse: h es la ultima i que cumplio]
    G --> H[Reportar con fuente, fecha, n, total, mediana]
```

### La misma cifra, perfiles distintos

| Perfil sintético | Citas por trabajo | n | Total | Media | Mediana | h |
|---|---|---|---|---|---|---|
| X | 5, 5, 5, 5, 5 | 5 | 25 | 5,0 | 5 | 5 |
| Y | 900, 60, 12, 7, 5 | 5 | 984 | 196,8 | 12 | 5 |
| Z | 6, 6, 6, 5, 5, 1, 0, 0, 0, 0 | 10 | 29 | 2,9 | 3 | 5 |

Los tres tienen h = 5. Sus totales van de 25 a 984. Cualquier decisión que solo mire la última columna trata como iguales a tres trayectorias que no se parecen en nada.

### Sesgos antes que fórmulas

Cuatro factores mueven los conteos con independencia de la calidad. La **antigüedad**: citar toma tiempo. La **cobertura**: cada base indexa distinto, con diferencias marcadas por idioma, área y tipo documental (Mongeon y Paul-Hus, 2015, lo estudian para revistas en Web of Science y Scopus). El **tamaño y los hábitos de la comunidad**: áreas con listas de referencias largas y mucha gente publicando generan más citas por trabajo. Y la **atribución**: el h da el mismo crédito a la autora de un artículo en solitario y a cada firmante de uno con cientos de autores.

### Calcular con la herramienta y a mano

El repositorio incluye `paper-metrics`, que recibe los conteos como argumentos y devuelve número de trabajos, total, h y media, junto con una advertencia. Por ejemplo, `python3 run.py paper-metrics 12 8 4 3 1`. No consulta ninguna base: la procedencia, la deduplicación y la fecha siguen siendo responsabilidad tuya. Calcula siempre un caso pequeño a mano antes de confiar en una implementación, incluidos los bordes: lista vacía, todos ceros, empates.

## Ejemplo trabajado paso a paso

Perfil sintético con ocho trabajos, citas en una fuente única y misma fecha de consulta: 6, 25, 2, 9, 17, 1, 6, 3.

1. **Ordena de mayor a menor:** 25, 17, 9, 6, 6, 3, 2, 1.
2. **Compara posición y citas:** 1→25 cumple, 2→17 cumple, 3→9 cumple, 4→6 cumple, 5→6 cumple, 6→3 no cumple.
3. **Lee h:** la última posición que cumple es 5. h = 5.
4. **Total:** 25 + 17 + 9 + 6 + 6 + 3 + 2 + 1 = 69.
5. **Media:** 69 / 8 = 8,625.
6. **Mediana:** con ocho valores, los centrales son el cuarto y el quinto: (6 + 6) / 2 = 6.
7. **Prueba de sensibilidad 1:** el trabajo de 25 citas pasa a 300. Total: 344. Media: 43. Mediana: 6. h: sigue en 5. La media se multiplicó casi por cinco y el h no se enteró.
8. **Prueba de sensibilidad 2:** en lugar de eso, el trabajo de 3 citas pasa a 6. Lista: 25, 17, 9, 6, 6, 6, 2, 1. Ahora la sexta posición cumple: h = 6, con solo tres citas nuevas. Total: 72.
9. **Escribe el reporte.** «8 trabajos, 69 citas, mediana 6, h = 5 (datos sintéticos). El trabajo más citado concentra el 36 % de las citas (25/69). No se normalizó por campo ni antigüedad».

Los pasos 7 y 8 juntos son la lección: 275 citas en el lugar equivocado no mueven el índice y 3 citas en el lugar justo sí.

## Qué sostiene la evidencia y qué no

Las propiedades matemáticas del h son ciertas por definición y están ampliamente estudiadas (Hirsch, 2005; Waltman, 2016). Que las distribuciones de citas suelen ser muy asimétricas, y que la cobertura de las bases es desigual, está bien documentado.

No está sostenido que el h, el total o la media midan calidad, rigor, honestidad o capacidad futura de una persona. Un trabajo puede ser muy citado por estar equivocado, por ser un recurso cómodo o por pertenecer a un tema de moda. Tampoco la normalización elimina el problema: traslada parte de la decisión a la elección del grupo de referencia. El Manifiesto de Leiden (Hicks et al., 2015) resume la posición prudente: la evaluación cuantitativa debe apoyar el juicio experto cualitativo, sin sustituirlo.

## Ejercicio guiado

Ejecuta paper-metrics y compara resultados con el cálculo manual. Añade un trabajo altamente citado y observa que h puede no cambiar.

## Laboratorio aplicado

Construye perfiles sintéticos de dos campos distintos y explica sesgos de antigüedad, cobertura y tamaño de comunidad.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: Para 10, 6, 5, 4, 0, ¿cuál es h?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B25C01.md).

## Producto de evaluación

Cálculos, tabla y advertencias.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Calcula h, total, media y mediana para estas citas sintéticas: 3, 14, 0, 7, 2, 7, 1.

<details><summary>Solución</summary>

Ordenadas: 14, 7, 7, 3, 2, 1, 0. Posiciones: 1→14 sí, 2→7 sí, 3→7 sí, 4→3 no. h = 3. Total 34, media 34/7 ≈ 4,86, mediana 3 (el cuarto valor de siete).

</details>

**Intermedio.** Un perfil sintético tiene citas 9, 9, 8, 7, 4, 4. ¿Cuál es su h y cuál es el número mínimo de citas nuevas para que suba en una unidad? Indica dónde caen.

<details><summary>Solución</summary>

Posición 4→7 cumple; posición 5→4 no cumple. h = 4. Para h = 5 hacen falta cinco trabajos con al menos 5 citas. Ya hay cuatro (9, 9, 8, 7), así que basta llevar uno de los de 4 a 5: una sola cita nueva, dirigida a uno de esos dos trabajos. Esta fragilidad es una de las razones por las que el indicador es vulnerable a la manipulación, tema de B25C04.

</details>

**Avanzado.** Dos artículos ficticios: A, de inmunología, tiene 48 citas y la media de su grupo de referencia (mismo año, área y tipo) es 40. B, de historia, tiene 9 citas y la media de su grupo es 3. Calcula el cociente normalizado de cada uno, interpreta y da dos razones para no concluir que B es mejor.

<details><summary>Solución</summary>

A: 48/40 = 1,2. B: 9/3 = 3,0. En bruto A tiene más de cinco veces las citas de B; en relación con su grupo, B está mucho más por encima de lo habitual. No se concluye que B sea mejor porque, primero, con medias de referencia pequeñas unas pocas citas cambian mucho el cociente (con 6 citas, B bajaría a 2,0); segundo, estar muy citado respecto del grupo no dice por qué se lo cita, y podría ser objeto de una polémica. Además, la cobertura de la base en historia puede hacer poco fiable el propio 3.

</details>

## Errores frecuentes

- **Citar un h sin fuente ni fecha.** Es un número sin unidad: no se puede verificar ni comparar.
- **Comparar personas de campos o etapas distintas.** La diferencia observada mezcla comunidad, antigüedad y cobertura.
- **Promediar índices h.** El h no es aditivo: el de un grupo no se obtiene promediando los de sus miembros.
- **Reportar solo la media.** En distribuciones asimétricas describe sobre todo al trabajo más citado.
- **No deduplicar.** Preprint y versión publicada contados como dos trabajos alteran n, total y a veces h.
- **Leer cita como aprobación.** Una refutación también cita, y un artículo retractado puede seguir acumulando menciones.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Cálculo | Errores de orden o de posición | h, total, media y mediana correctos | Verifica a mano y con la herramienta, incluidos empates |
| Procedencia | Sin fuente | Fuente y fecha | Fuente, fecha, deduplicación y cobertura |
| Sensibilidad | No se examina | Muestra un cambio | Explica qué cambios mueven cada indicador |
| Sesgos | Lista genérica | Nombra sesgos pertinentes | Estima su dirección en el caso concreto |
| Conclusión | Equipara h y calidad | Acotada y descriptiva | Propone qué evidencia cualitativa falta |

## Fuentes de apoyo

- Hirsch, J. E. (2005). *An index to quantify an individual’s scientific research output*. Proceedings of the National Academy of Sciences. [DOI](https://doi.org/10.1073/pnas.0507655102) — Definición original del índice h; lee la definición y las advertencias del autor.
- Waltman, L. (2016). *A review of the literature on citation impact indicators*. Journal of Informetrics. [DOI](https://doi.org/10.1016/j.joi.2016.02.007) — Sostiene las propiedades del h y la normalización por campo; lee esas dos secciones.
- Mongeon, P., y Paul-Hus, A. (2015). *The journal coverage of Web of Science and Scopus: a comparative analysis*. Scientometrics. [DOI](https://doi.org/10.1007/s11192-015-1765-5) — Sostiene el sesgo de cobertura entre bases; lee los resultados por área e idioma.
- Hicks, D., Wouters, P., Waltman, L., de Rijcke, S., y Rafols, I. (2015). *Bibliometrics: The Leiden Manifesto for research metrics*. Nature. [DOI](https://doi.org/10.1038/520429a) — Marco para usar indicadores como apoyo del juicio; lee los diez principios.
- DORA. *San Francisco Declaration on Research Assessment*. [Texto oficial](https://sfdora.org/read/) — Recomendaciones para no evaluar personas ni artículos por el factor de impacto de la revista.

## Para seguir

- [B25C02 — Evaluación responsable y métricas editoriales](B25C02-evaluacion-responsable-y-metricas-editoriales.md): qué hacer con estos números cuando hay que decidir.
- [B25C03 — Bibliometría, redes y sesgos](B25C03-bibliometria-redes-y-sesgos.md): de conteos a relaciones.
- [B25C04 — Manipulación de métricas](B25C04-manipulacion-de-metricas.md): cómo se explota la sensibilidad del h.
- [Solución orientativa de esta clase](../../solutions/B25C01.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B24C03 · Escala alternativa de aportes científicos](../24-reconocimiento-academico-basado-en-contribuciones/B24C03-escala-alternativa-de-aportes-cientificos.md) | [Bloque 25](README.md) · [Índice](../INDEX.md) | [B25C02 · Evaluación responsable y métricas editoriales →](B25C02-evaluacion-responsable-y-metricas-editoriales.md) |
<!-- /nav -->
