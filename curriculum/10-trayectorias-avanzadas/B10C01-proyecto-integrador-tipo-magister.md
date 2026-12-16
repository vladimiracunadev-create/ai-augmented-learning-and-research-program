<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B09C03 · Agencia humana y límites de ayuda](../09-independencia-cognitiva/B09C03-agencia-humana-y-limites-de-ayuda.md) | [Bloque 10](README.md) · [Índice](../INDEX.md) | [B10C02 · Contribución de investigación doctoral →](B10C02-contribucion-de-investigacion-doctoral.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B10C01 — Proyecto integrador tipo magíster

Bloque: Trayectorias avanzadas · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Resolver un problema de complejidad avanzada.

## Concepto y glosario
Integración combina saber disciplinario, metodología y aplicación justificada; su nivel debe demostrarse con productos.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Una coordinadora de un centro de tutorías quiere dejar de llevar en hojas de cálculo el seguimiento de 1.200 estudiantes (cifra ficticia). Te encarga «elegir la base de datos». Tienes seis semanas parciales, ningún equipo de operaciones y un servidor modesto. Un colega propone PostgreSQL porque es lo que se usa en producción; otro propone SQLite porque es un archivo y no hay nada que administrar; un tercero propone guardar todo en archivos Parquet porque el uso principal serán informes.

La decisión difícil no es cuál de las tres tecnologías es mejor, porque esa pregunta no tiene respuesta. Es qué debes averiguar antes de recomendar, qué vas a medir, qué peso tendrá cada criterio y quién decide esos pesos. Si eliges primero y justificas después, el informe saldrá impecable y no demostrará nada: cualquier opción admite una defensa retrospectiva. Si intentas medirlo todo, se te acaban las seis semanas antes de escribir la primera conclusión.

Un proyecto integrador de nivel avanzado se distingue justamente ahí. No por la dificultad de la tecnología, sino por la cadena visible que une problema, requisitos, alternativas, mediciones, decisión y condiciones bajo las cuales la decisión dejaría de ser correcta.

> 💡 **Ejemplo breve.** Comparar tres arquitecturas de almacenamiento con requisitos, mediciones y límites aporta una solución documentada.

![Matriz de decisión ponderada de tres alternativas de almacenamiento y punto en que cambia la ganadora](../../assets/diagramas/clases/B10C01.svg)

## Conceptos clave en detalle

**Restricción dura.** Definición: condición que descarta una alternativa con independencia de sus demás méritos. Definición operacional: se evalúa con sí o no antes de puntuar. Contraejemplo: «sería preferible que costara poco» es una preferencia; «no puede haber datos de menores fuera del servidor institucional» es una restricción dura.

**Criterio ponderado.** Definición: dimensión compensable en la que más es mejor o peor y que se combina con otras mediante un peso. Definición operacional: tiene unidad de medida, procedimiento de obtención, escala de conversión y peso fijados antes de mirar resultados. Contraejemplo: un criterio «calidad general» puntuado a ojo al final absorbe la preferencia previa del autor.

**Línea base.** Definición: la opción de no cambiar o de hacer lo más simple razonable. Definición operacional: se mide con el mismo protocolo que las alternativas. Contraejemplo: comparar tres bases de datos sin medir cuánto tarda hoy la hoja de cálculo impide saber si el proyecto era necesario.

**Análisis de sensibilidad.** Definición: examen de cuánto cambia la conclusión al variar supuestos discutibles. Definición operacional: se identifica el valor de un peso o de un dato a partir del cual cambia la alternativa ganadora. Contraejemplo: repetir la misma medición diez veces estima ruido, pero no dice nada sobre la dependencia respecto de los pesos.

**Integración.** Definición: uso coordinado de conocimientos distintos de modo que uno cambie lo que se hace con otro. Definición operacional: puedes señalar al menos una decisión técnica que se modificó por una razón pedagógica, legal o económica. Contraejemplo: un informe con un capítulo técnico y un capítulo ético que no se afectan entre sí es yuxtaposición.

## Desarrollo

### De la petición a la pregunta evaluable

La petición llega en forma de solución («elige una base de datos»). El primer trabajo es devolverla a forma de problema. Sirven cuatro preguntas: quién sufre hoy qué dificultad; con qué frecuencia; qué observaríamos si estuviera resuelta; y qué no se va a abordar. En el caso, la respuesta podría ser: tres tutoras pierden tiempo consolidando asistencia cada viernes; se considerará resuelto si el informe semanal se obtiene en menos de cinco minutos sin copiar celdas; queda fuera la predicción de abandono. Esa última línea ahorra semanas.

### Separar lo que descarta de lo que puntúa

Mezclar restricciones y preferencias en una misma suma produce recomendaciones absurdas: una opción que incumple la ley puede ganar por barata. El orden correcto es en dos etapas. Primero se filtra por restricciones duras. Después se puntúan las supervivientes con criterios ponderados. Cada restricción debe tener dueño: alguien que puede confirmarla o levantarla. Las que nadie puede confirmar suelen ser supuestos del autor.

### Medir de forma que otro pueda repetir

Un informe reproducible registra la versión del software, el equipo, el conjunto de datos de prueba (con su generador y semilla si es sintético), el comando exacto y el número de repeticiones. Para tiempos de respuesta conviene reportar mediana y un percentil alto, porque la media oculta las esperas que la usuaria recordará. Si una medición no se pudo hacer, se escribe que no se hizo; no se sustituye por una cifra de la documentación del fabricante sin rotularla.

### El recorrido completo

```mermaid
flowchart TD
    A[Petición] --> B[Problema delimitado]
    B --> C{Restricciones duras}
    C -->|incumple| D[Descartada, con razón escrita]
    C -->|cumple| E[Medición con protocolo común]
    E --> F[Puntuación ponderada]
    F --> G[Análisis de sensibilidad]
    G --> H[Recomendación y condiciones de fallo]
    H --> I[Revisión independiente]
    I -->|objeción válida| B
```

### Qué significa «tipo magíster»

La expresión describe aquí un orden de complejidad y de documentación que recuerda al de un trabajo final de maestría profesional. No implica equivalencia, crédito ni grado alguno: este programa no otorga títulos ni acredita. Los requisitos reales de tesis o proyecto final varían por país, universidad y año, y deben comprobarse en el reglamento vigente de la institución que interese.

## Ejemplo trabajado paso a paso

Todos los valores siguientes son **sintéticos** y sirven para mostrar el procedimiento; no describen el rendimiento real de ninguna tecnología.

1. **Restricciones.** Datos en servidor institucional y copia de seguridad diaria. Las tres alternativas cumplen.
2. **Criterios y pesos, fijados antes de medir.** Latencia del informe 0,40; costo anual 0,35; esfuerzo de operación 0,25.
3. **Puntuación de 1 a 5** según umbrales escritos previamente.

| Alternativa | Latencia (0,40) | Costo (0,35) | Operación (0,25) | Total |
|---|---:|---:|---:|---:|
| SQLite | 4 | 5 | 4 | 4,35 |
| PostgreSQL | 5 | 3 | 3 | 3,80 |
| Parquet y scripts | 2 | 4 | 3 | 2,95 |

4. **Comprobación manual de una fila.** SQLite: 0,40 × 4 + 0,35 × 5 + 0,25 × 4 = 1,60 + 1,75 + 1,00 = 4,35.
5. **Sensibilidad.** Sea *w* el peso de la latencia y reparte el resto entre costo y operación manteniendo la proporción 35:25. SQLite obtiene 4*w* + (55/12)(1 − *w*); PostgreSQL obtiene 5*w* + 3(1 − *w*). Se igualan en *w* = 19/31 ≈ 0,61. Mientras la latencia pese menos del 61 %, gana SQLite.
6. **Condición de fallo.** El modelo supone una sola persona escribiendo a la vez. Si el centro decide que veinte tutoras registren asistencia simultáneamente, la concurrencia de escritura pasa a ser restricción y hay que medirla antes de sostener la recomendación.
7. **Redacción.** «Para el uso descrito recomendamos SQLite. La recomendación es estable frente a aumentos moderados del peso de la latencia y debe revisarse si se introduce escritura concurrente».

## Qué sostiene la evidencia y qué no

**Sostiene** que documentar datos, código, versiones y pasos reduce el esfuerzo necesario para que otra persona, o tú meses después, rehaga un trabajo computacional; es el núcleo de guías de práctica ampliamente usadas (véase Wilson et al. en *Para seguir*, que es una guía de recomendaciones y no un experimento).

**No sostiene** que una matriz de decisión vuelva objetiva la elección. Los pesos y las escalas siguen siendo juicios; la matriz los hace visibles y discutibles.

**No sostiene** que completar un proyecto de este tipo certifique competencia de nivel magíster. Un producto bien hecho es evidencia de lo que ese producto muestra, en ese problema, con la ayuda que se haya declarado.

## Laboratorio guiado
Selecciona un problema realista y escribe alcance, criterios, artefactos y plan de evaluación.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Explica la elección técnica y un escenario donde fallaría.

## Producto evaluable
Informe integrador reproducible.

## Verificación
- ¿El producto cumple el objetivo «resolver un problema de complejidad avanzada»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica como restricción dura o criterio ponderado, para una app de práctica de idiomas en un colegio: (a) funciona sin conexión en aulas sin internet; (b) tiempo de arranque; (c) precio por estudiante, con presupuesto máximo aprobado; (d) claridad de los informes para docentes.

<details><summary>Solución</summary>

(a) Restricción dura si hay aulas sin conexión donde debe usarse. (b) Criterio ponderado, salvo que exista un máximo tolerable acordado. (c) Ambas cosas: superar el presupuesto aprobado descarta; por debajo de él, el precio puntúa. (d) Criterio ponderado, que necesita operacionalizarse, por ejemplo como porcentaje de docentes que responden correctamente tres preguntas leyendo el informe.

</details>

**Ejercicio 2 (intermedio).** Dos plataformas reciben en aprendizaje (peso 0,6) 3 y 5 puntos, y en costo (peso 0,4) 5 y 2 puntos. Calcula el total de cada una y el peso del aprendizaje a partir del cual cambia la ganadora.

<details><summary>Solución</summary>

Con 0,6: la primera obtiene 0,6 × 3 + 0,4 × 5 = 3,8 y la segunda 0,6 × 5 + 0,4 × 2 = 3,8. Están empatadas, de modo que 0,6 es exactamente el punto de cambio: con *w* general, 3*w* + 5(1 − *w*) = 5*w* + 2(1 − *w*) da *w* = 0,6. La lección es que presentar cualquiera de las dos como ganadora sería engañoso; hace falta otra evidencia o una conversación explícita sobre prioridades.

</details>

**Ejercicio 3 (avanzado).** Un informe concluye que un sistema de corrección automática «ahorra un 70 % del tiempo docente». Se midió con 15 ensayos de una sola profesora, que además diseñó el sistema, cronometrando la corrección automática pero no la revisión posterior. Identifica tres amenazas y rediseña la medición en no más de cinco pasos.

<details><summary>Solución</summary>

Amenazas: se omite una parte del costo (revisar y corregir errores del sistema); hay conflicto de interés y familiaridad con la herramienta; la muestra es de una persona y un tipo de ensayo. Rediseño: (1) definir tiempo total hasta nota publicable; (2) reclutar al menos tres docentes ajenas al desarrollo; (3) asignar ensayos comparables a ambas modalidades en orden alternado; (4) registrar también discrepancias de nota frente a una segunda corrección ciega; (5) reportar mediana, rango por docente y casos en que la automatización tardó más.

</details>

## Errores frecuentes

1. **Elegir y luego construir la matriz.** Ocurre porque la intuición llega antes que el método. Se detecta cuando los criterios se parecen sospechosamente a las virtudes de la ganadora; se previene fechando criterios y pesos antes de medir.
2. **Omitir la línea base.** Sin medir la situación actual no puedes afirmar mejora, solo diferencias entre propuestas.
3. **Confundir volumen con integración.** Añadir capítulos de ética, costos y pedagogía no integra si ninguno modificó una decisión.
4. **Escribir limitaciones genéricas.** «Se necesita más investigación» no ayuda. Una limitación útil nombra la condición concreta bajo la cual cambiarías la recomendación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Delimitación | Tema amplio sin frontera | Actor, necesidad y exclusiones explícitas | Criterio de éxito acordado con quien sufre el problema |
| Alternativas | Una sola opción justificada | Tres opciones y línea base | Descartes documentados con su restricción |
| Medición | Impresiones o cifras de terceros | Protocolo común y repetible | Otra persona lo ejecutó y obtuvo resultados compatibles |
| Decisión | Ganadora sin condiciones | Sensibilidad a pesos o supuestos | Punto de cambio calculado y condición de fallo comprobable |
| Autoría y ayuda | Uso de IA no declarado | Aporte de IA registrado | Defensa oral sin asistencia de cada decisión central |

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Fuentes de apoyo

- Wilson, G., Bryan, J., Cranston, K., Kitzes, J., Nederbragt, L. y Teal, T. K. (2017). *Good enough practices in scientific computing*. PLOS Computational Biology. [DOI](https://doi.org/10.1371/journal.pcbi.1005510) — Sostiene la documentación de datos, código y pasos del informe; lee las secciones de gestión de datos y de organización del proyecto.
- Sandve, G. K., Nekrutenko, A., Taylor, J. y Hovig, E. (2013). *Ten Simple Rules for Reproducible Computational Research*. PLoS Computational Biology. [DOI](https://doi.org/10.1371/journal.pcbi.1003285) — Sostiene el protocolo de medición repetible; lee las reglas sobre versiones y pasos manuales.

## Para seguir

- [B10C02 — Contribución de investigación doctoral](B10C02-contribucion-de-investigacion-doctoral.md): el paso de resolver bien un problema a aportar algo que no se sabía.
- [B11C02 — Replicación y artefactos abiertos](../11-publicacion-cientifica/B11C02-replicacion-y-artefactos-abiertos.md): cómo empaquetar el informe para que otros lo ejecuten.
- [B09C01 — Auditoría de dependencia](../09-independencia-cognitiva/B09C01-auditoria-de-dependencia.md): para medir qué parte del proyecto puedes sostener sin IA.
- [Solución orientativa de esta clase](../../solutions/B10C01.md). Ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B09C03 · Agencia humana y límites de ayuda](../09-independencia-cognitiva/B09C03-agencia-humana-y-limites-de-ayuda.md) | [Bloque 10](README.md) · [Índice](../INDEX.md) | [B10C02 · Contribución de investigación doctoral →](B10C02-contribucion-de-investigacion-doctoral.md) |
<!-- /nav -->
