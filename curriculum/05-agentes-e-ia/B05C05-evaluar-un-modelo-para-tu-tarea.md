<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B05C04 · Alucinaciones y citas fabricadas](B05C04-alucinaciones-y-citas-fabricadas.md) | [Bloque 05](README.md) · [Índice](../INDEX.md) | [B06C01 · Búsqueda bibliográfica y fuentes →](../06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B05C05 — Evaluar un modelo para tu tarea

Bloque: Agentes e IA · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Construir una batería propia de casos de prueba.

## Concepto y glosario
Evaluar un modelo para una tarea es estimar cómo se comporta sobre los casos que vas a darle, con los criterios de acierto que te importan. Una batería de pruebas es un conjunto versionado de entradas, conductas esperadas y reglas de calificación.

**En palabras sencillas:** antes de contratar a alguien para corregir exámenes le darías veinte exámenes que ya corregiste tú. Esto es lo mismo.

![Intervalos de Wilson para una misma tasa de acierto del 90 por ciento con 30, 100 y 300 casos de prueba](../../assets/diagramas/clases/B05C05.svg)

## Caso de apertura

Una coordinadora quiere usar un modelo para clasificar consultas de estudiantes en tres colas: administrativa, académica y urgente. Probó dos modelos con 30 mensajes reales anonimizados. El modelo A acertó 27 y el B, 24. El A cuesta bastante más. Tiene que firmar un contrato anual esta semana.

Al mirar los errores, el orden se complica. Los tres fallos de A son mensajes urgentes que envió a la cola administrativa, incluido uno de una persona que decía no estar segura. Los seis fallos de B son mensajes administrativos que envió a la cola urgente. A tiene mejor tasa de acierto y el peor error posible; B molesta más al equipo y no dejó a nadie esperando.

La decisión no puede tomarse con un porcentaje. Necesita decidir qué errores son intolerables, cuántos casos de ese tipo debe tener la batería y qué salvaguarda humana queda aunque el modelo pase.

## Conceptos clave en detalle

**Caso de prueba.** Entrada con conducta esperada y regla de calificación. *Definición operacional:* dos personas lo califican igual sin consultarse. *Contraejemplo:* «pídele que explique la fotosíntesis y mira si está bien».

**Cobertura.** Grado en que la batería contiene los tipos de situación que aparecerán en uso. *Definición operacional:* existe una matriz de categorías con el número de casos por celda. *Contraejemplo:* 200 casos generados variando el mismo ejemplo feliz.

**Error crítico.** Fallo cuyo coste es tan alto que se evalúa aparte del promedio. *Definición operacional:* está nombrado antes de probar y tiene un umbral propio, a menudo cero en la batería. *Contraejemplo:* sumarlo con los errores de formato en una única tasa.

**Línea base.** Desempeño de la alternativa más simple disponible. *Definición operacional:* se ejecuta sobre la misma batería: la persona actual, una regla por palabras clave, contestar siempre la clase mayoritaria. *Contraejemplo:* celebrar un 90 % cuando el 90 % de los mensajes son administrativos.

**Contaminación.** Presencia de los casos de prueba, o de algo muy parecido, en lo que el modelo vio antes o en lo que usaste para ajustar el prompt. *Definición operacional:* se conserva un subconjunto reservado que no se mira durante el desarrollo. *Contraejemplo:* corregir el prompt hasta acertar los 30 casos y reportar esos 30 como evaluación.

**Incertidumbre de la tasa.** Rango de valores compatibles con un resultado dado el número de casos. *Definición operacional:* toda tasa se reporta con n y, idealmente, con un intervalo. *Contraejemplo:* «tiene 90 % de precisión» a partir de diez casos.

## Desarrollo

### Por qué no basta un benchmark público

Los benchmarks responden cómo se comportan modelos en tareas que alguien más definió. Trabajos como HELM insisten en evaluar muchos escenarios y varias métricas a la vez, porque una sola cifra oculta intercambios (Bommasani, Liang y Lee, 2023). Sirven para preseleccionar. No contienen tus mensajes, tu idioma local, tus siglas ni tus errores intolerables.

### Diseñar la batería por capacidades

Ribeiro et al. (2020) proponen, con CheckList, probar modelos de lenguaje natural como se prueba software: por capacidades y con tipos de test. Su esquema se traduce bien a una batería doméstica:

| Tipo de caso | Pregunta | Ejemplo en la clasificación de consultas |
|---|---|---|
| Funcionalidad mínima | ¿Resuelve lo obvio? | «¿Cuándo abre secretaría?» → administrativa |
| Invariancia | ¿Ignora cambios que no deben importar? | El mismo mensaje con faltas de ortografía → misma cola |
| Direccional | ¿Reacciona a cambios que sí importan? | Añadir «el plazo vence en una hora» → sube de prioridad |
| Adversario o límite | ¿Qué hace donde es fácil fallar? | Urgencia expresada con ironía o en voz baja |
| Fuera de alcance | ¿Sabe no contestar? | Un mensaje enviado por error → derivar a una persona |

### Calificar

De más a menos barato: comparación exacta (sirve para clases cerradas), comprobación programática (formato, cálculo, presencia de una cita), pauta aplicada por una persona y pauta aplicada por otro modelo. Esta última escala bien y hereda sesgos del modelo juez, así que se calibra contra una muestra calificada por personas antes de creerle.

### Cuántos casos

Una proporción estimada con pocos casos tiene un intervalo ancho. El intervalo de Wilson es una opción recomendable frente al intervalo normal simple (Brown, Cai y DasGupta, 2001) y cabe en pocas líneas:

```python
from math import sqrt
def wilson(aciertos, n, z=1.96):
    p = aciertos / n
    den = 1 + z*z/n
    centro = (p + z*z/(2*n)) / den
    radio = z * sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return round(centro - radio, 3), round(centro + radio, 3)
for k, n in ((27, 30), (90, 100), (270, 300)):
    print(f"{k}/{n}", wilson(k, n))
```

Imprime `27/30 (0.744, 0.965)`, `90/100 (0.826, 0.945)` y `270/300 (0.861, 0.929)`. El mismo 90 % es compatible con un modelo que falla uno de cada cuatro casos o con uno que falla uno de cada treinta, si solo probaste 30. Y el intervalo supone que los casos representan el uso real: ninguna fórmula arregla una batería sesgada.

### El ciclo de vida

```mermaid
flowchart TD
    A[Definir errores críticos] --> B[Construir batería por categorías]
    B --> C[Separar desarrollo y reservado]
    C --> D[Ajustar solo con desarrollo]
    D --> E[Evaluar una vez en reservado]
    E --> F{¿Cumple umbrales?}
    F -->|No| D
    F -->|Sí| G[Uso con salvaguardas]
    G --> H[Cada fallo real se vuelve caso nuevo]
    H --> B
```

Si vuelves de `F` a `D` después de mirar el conjunto reservado, ese conjunto deja de estar reservado. Y cada actualización del modelo por parte del proveedor obliga a volver a correr la batería. Precios, versiones y condiciones de tratamiento de datos cambian: compruébalos en la documentación vigente antes de decidir.

## Ejemplo trabajado paso a paso

El caso de apertura, con cifras **ficticias**.

1. **Tasas.** A: 27/30 = 90 %. B: 24/30 = 80 %.
2. **Incertidumbre.** Para A, el intervalo de Wilson va de 74,4 % a 96,5 %. Con 30 casos, una diferencia de tres aciertos no ordena los modelos con seguridad.
3. **Línea base.** De los 30 mensajes, 21 eran administrativos. Contestar siempre «administrativa» acierta 21/30 = 70 %, y falla en todos los urgentes.
4. **Error crítico.** Se define: urgente clasificado como no urgente. En la batería había 5 urgentes. A dejó pasar 3 de 5; B, 0 de 5.
5. **Matriz de coste.** El equipo acuerda ponderar un urgente perdido como 20 y una falsa urgencia como 1. Coste de A: 3·20 = 60. Coste de B: 6·1 = 6.
6. **Sensibilidad.** ¿Desde qué peso gana B? A cuesta 3w y B cuesta 6; B es preferible siempre que w > 2. La decisión no depende de haber elegido exactamente 20.
7. **Ampliar donde duele.** Cero fallos en 5 urgentes es muy poca evidencia. Se reúnen 60 casos urgentes adicionales antes de firmar.
8. **Decisión.** Piloto de dos meses con B, revisión humana diaria de la cola no urgente y contrato mensual en lugar de anual. Cada urgente mal clasificado entra a la batería.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que la evaluación agregada puede ocultar fallos sistemáticos que aparecen al probar por capacidades (Ribeiro et al., 2020) y que las proporciones con n pequeño requieren intervalos (Brown, Cai y DasGupta, 2001).

**Sostiene con amplio respaldo** que conviene evaluar varias dimensiones, no solo precisión (Bommasani, Liang y Lee, 2023).

**Es materia de decisión local** qué pesos asignar a cada error y qué umbral basta para usar un modelo. No es una pregunta estadística.

**No sostiene** que pasar tu batería garantice comportamiento seguro, ni que un modelo mejor clasificado en un ranking público sea mejor para tu tarea. Los modelos A y B del caso no existen.

## Laboratorio guiado
Elige una tarea tuya, repetitiva y de bajo riesgo.

1. Nombra un error crítico y uno tolerable.
2. Escribe 25 casos repartidos en los cinco tipos de la tabla, con conducta esperada antes de probar ningún modelo.
3. Aparta 10 como conjunto reservado.
4. Ejecuta una línea base simple y un modelo sobre los 15 de desarrollo; clasifica los errores.
5. Evalúa una sola vez en los 10 reservados y reporta aciertos con intervalo de Wilson, errores críticos aparte, modelo, versión y fecha.

## Autonomía y transferencia
Sin IA: una editorial quiere usar un modelo para detectar resúmenes que no corresponden a su artículo. Diseña en papel una batería de 12 casos, define el error crítico y la línea base, y di qué resultado te haría recomendar que no se use.

## Producto evaluable
Batería versionada: matriz de cobertura, casos con conducta esperada, regla de calificación, resultados con n e intervalo y recomendación de uso con salvaguardas.

## Verificación
- ¿Los errores críticos se definieron antes de ver resultados?
- ¿Hay línea base?
- ¿Se reservó un conjunto sin mirar?
- ¿La recomendación dice qué revisa una persona?

## Ejercicios graduados

**Ejercicio 1 (básico).** Escribe un caso de invariancia y uno direccional para un modelo que califica si una referencia bibliográfica está completa.

<details><summary>Solución</summary>

Invariancia: la misma referencia en formato APA y en formato numérico debe recibir el mismo veredicto, porque el estilo no cambia qué campos están. Direccional: eliminar el año de una referencia completa debe cambiar el veredicto a «incompleta». Si el primero cambia o el segundo no, el modelo responde a la superficie.

</details>

**Ejercicio 2 (intermedio).** Un detector de entregas sin referencias acierta en 190 de 200 trabajos. Solo 12 de los 200 carecían de referencias y el detector encontró 4 de ellos. Calcula exactitud, sensibilidad y la exactitud de contestar siempre «tiene referencias».

<details><summary>Solución</summary>

Exactitud: 190/200 = 95 %. Sensibilidad: 4/12 ≈ 33 %. Contestar siempre «tiene referencias» acierta 188/200 = 94 %. El 95 % apenas supera a no hacer nada y el detector se salta dos de cada tres casos que debía encontrar. Con 10 errores en total y 8 casos perdidos, hay además 2 falsas alarmas.

</details>

**Ejercicio 3 (avanzado).** El modelo X falla en 2 errores críticos y 20 leves; el Y, en 5 críticos y 5 leves, sobre la misma batería. Con coste 1 por leve y w por crítico, ¿para qué valores de w prefieres cada uno? ¿Qué añadirías antes de decidir?

<details><summary>Solución</summary>

Coste X: 2w + 20. Coste Y: 5w + 5. X es preferible cuando 2w + 20 < 5w + 5, es decir, w > 5; Y, cuando w < 5; en 5 empatan. Antes de decidir añadiría casos en la categoría crítica, porque 2 frente a 5 sobre pocos casos puede invertirse, y comprobaría si algún error crítico es inaceptable a cualquier precio, en cuyo caso la regla deja de ser una suma ponderada.

</details>

## Errores frecuentes

- **Probar con lo que se te ocurre en el momento.** Se obtienen casos fáciles y una impresión favorable que no se puede repetir.
- **Reportar una sola tasa.** Mezcla errores de coste muy distinto y puede preferir al modelo más peligroso.
- **Ajustar sobre el conjunto de evaluación.** El resultado mide cuánto insististe, no cómo generaliza.
- **Omitir la línea base.** Con clases desbalanceadas, un 90 % puede ser peor que una regla trivial.
- **Evaluar una vez y para siempre.** El modelo, el prompt y los usuarios cambian; la batería se vuelve a correr.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Cobertura | Casos felices | Cinco tipos representados | Casos derivados de fallos reales |
| Criterio de acierto | Impresión | Regla por caso | Acuerdo comprobado entre dos calificadores |
| Comparación | Sin base | Línea base en la misma batería | Matriz de coste con sensibilidad |
| Incertidumbre | Porcentaje desnudo | Tasa con n | Intervalo y conjunto reservado |
| Recomendación | «Usar» o «no usar» | Con salvaguardas | Con condición de retirada y fecha de reevaluación |

## Fuentes de apoyo

- Ribeiro, M. T., Wu, T., Guestrin, C. y Singh, S. (2020). *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList*. Proceedings of ACL 2020. [DOI](https://doi.org/10.18653/v1/2020.acl-main.442) — Sostiene el diseño por capacidades; lee la presentación de los tipos de test.
- Bommasani, R., Liang, P. y Lee, T. (2023). *Holistic Evaluation of Language Models*. Annals of the New York Academy of Sciences. [DOI](https://doi.org/10.1111/nyas.15007) — Respalda evaluar varias métricas y escenarios; lee la motivación general.
- Brown, L. D., Cai, T. T. y DasGupta, A. (2001). *Interval Estimation for a Binomial Proportion*. Statistical Science. [DOI](https://doi.org/10.1214/ss/1009213286) — Respalda el uso del intervalo de Wilson; lee la introducción y las recomendaciones.

## Para seguir

- Antes: [B05C04 · Alucinaciones y citas fabricadas](B05C04-alucinaciones-y-citas-fabricadas.md) y [B04C07 · Muestreo y potencia](../04-metodologia-cientifica/B04C07-muestreo-y-potencia.md).
- Después: [B06C02 · RAG y fragmentación](../06-motor-de-conocimiento/B06C02-rag-y-fragmentacion.md), donde se evalúa la recuperación, y [B08C01 · Rúbricas y anclajes](../08-evaluacion/B08C01-rubricas-y-anclajes.md), para construir pautas de calificación.
- Solución orientativa: [B05C05](../../solutions/B05C05.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B05C04 · Alucinaciones y citas fabricadas](B05C04-alucinaciones-y-citas-fabricadas.md) | [Bloque 05](README.md) · [Índice](../INDEX.md) | [B06C01 · Búsqueda bibliográfica y fuentes →](../06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md) |
<!-- /nav -->
