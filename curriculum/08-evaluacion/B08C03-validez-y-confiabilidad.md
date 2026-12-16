<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B08C02 · Defensa oral y revisión](B08C02-defensa-oral-y-revision.md) | [Bloque 08](README.md) · [Índice](../INDEX.md) | [B08C04 · Calibración entre evaluadores →](B08C04-calibracion-entre-evaluadores.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B08C03 — Validez y confiabilidad

Bloque: Evaluación · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Distinguir puntuación de competencia.

## Concepto y glosario
Validez concierne a la interpretación y uso de resultados; confiabilidad es consistencia bajo condiciones comparables.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Diseña tabla de especificaciones, revisión de ítems y acuerdo entre evaluadores; no declares una escala validada sin estudio.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Cobertura real frente a cobertura deseada de un test de 20 ítems en terminología, detección y corrección](../../assets/diagramas/clases/B08C03.svg)

## Caso de apertura

Un programa de formación tiene un test de opción múltiple sobre método científico. Se aplica dos veces con diez días de diferencia y los puntajes apenas cambian. Con ese dato, la dirección propone usarlo para decidir quién puede conducir un proyecto de investigación sin supervisión. «Está comprobado que es confiable».

Lo está, en un sentido preciso: da resultados parecidos al repetirlo. Pero una persona puede saber qué es una variable de confusión y ser incapaz de encontrarla en sus propios datos, y lo que se quiere autorizar es lo segundo. La decisión difícil es qué contestarle a la dirección sin descartar un instrumento útil ni permitir que se use para algo que nadie ha comprobado que pueda hacer.

> 💡 **Ejemplo breve.** Un examen de memorización puede ser consistente pero inadecuado para medir investigación original.

## Conceptos clave en detalle

**Constructo.** Atributo que se quiere inferir y que no se observa directamente. *Definición operacional:* una definición escrita que dice qué incluye, qué excluye y en qué conductas debería manifestarse. *Contraejemplo:* «competencia investigadora» definida como «lo que mide nuestro test» es circular y vuelve irrefutable al instrumento.

**Confiabilidad.** Consistencia de los resultados bajo condiciones que deberían ser equivalentes. *Definición operacional:* se estima respecto de una fuente de variación concreta: ocasiones, ítems, formas paralelas o evaluadores. *Contraejemplo:* informar «confiabilidad alta» por acuerdo entre ítems cuando la decisión depende de que dos evaluadores coincidan.

**Validez.** Grado en que evidencia y teoría respaldan una interpretación de los puntajes para un uso determinado. *Definición operacional:* se formula como argumento: «de este puntaje inferimos esto, para decidir aquello, porque…», y cada tramo tiene evidencia o está marcado como supuesto. *Contraejemplo:* «el test está validado», sin decir para qué, con quién ni cuándo.

**Infrarrepresentación del constructo.** El instrumento deja fuera parte relevante de lo que se quiere medir. *Definición operacional:* la tabla de especificaciones muestra celdas importantes sin ítems. *Contraejemplo:* que un test tenga pocos ítems no implica por sí solo este problema; importa qué celdas cubren.

**Varianza irrelevante.** El puntaje cambia por algo ajeno al constructo. *Definición operacional:* se puede nombrar un factor que movería el puntaje de dos personas igualmente competentes. *Contraejemplo:* que la redacción científica influya en un examen **de redacción científica** no es varianza irrelevante; en uno de estadística, puede serlo.

## Desarrollo

### Las dos propiedades se separan

| | Poco confiable | Confiable |
|---|---|---|
| **Interpretación mal respaldada** | Ruido sobre lo que no importa | El caso peligroso: números estables sobre otra cosa |
| **Interpretación bien respaldada** | Difícil de sostener: el ruido limita cuánto puede inferirse de un puntaje individual | Lo que se busca, para ese uso y esa población |

La celda superior derecha es peligrosa porque la estabilidad se experimenta como credibilidad. Un test de vocabulario metodológico puede ordenar a las personas igual mes tras mes.

### La validez es un argumento sobre el uso

Messick (1995) trata la validez como un juicio integrado sobre las inferencias y acciones basadas en los puntajes, incluidas sus consecuencias, y sitúa en la infrarrepresentación y la varianza irrelevante las dos amenazas generales. Kane (2013) lo vuelve operativo: primero se escribe el argumento de interpretación y uso, con todas sus inferencias, y después se evalúa si cada una se sostiene. Para el caso de apertura, la cadena sería:

```mermaid
flowchart LR
    A[Respuestas] -->|corrección| B[Puntaje]
    B -->|generalización| C[Rendimiento en ítems similares]
    C -->|extrapolación| D[Desempeño en un proyecto real]
    D -->|decisión| E[Autorizar trabajo sin supervisión]
```

La repetición a diez días respalda, parcialmente, la segunda flecha. No dice nada de la tercera ni de la cuarta, que son justamente las que la dirección necesita.

### La tabla de especificaciones

Es la herramienta más barata contra la infrarrepresentación. En las filas van los contenidos; en las columnas, lo que la persona debe poder hacer con ellos (reconocer, aplicar, diagnosticar, diseñar); en cada celda, el número de ítems y su peso. Se construye antes de escribir ítems. Después, una revisora que no los escribió asigna cada ítem a una celda por su cuenta: cuando ella ubica en «reconocer» lo que tú creías «diagnosticar», encontraste un ítem que no hace lo que pensabas.

### Qué puede hacer un piloto pequeño

Con diez personas no se valida una escala. Sí se descubren ítems ambiguos, instrucciones incomprensibles, tiempos irreales, ítems que todos aciertan y corrección inconsistente. Informa esas cosas con su nombre: «revisión de contenido por dos personas y piloto con diez». La palabra *validado* queda reservada para cuando exista un estudio que respalde la interpretación, y aun entonces va acompañada del uso y la población.

## Ejemplo trabajado paso a paso

Instrumento ficticio de 20 ítems para inferir «capacidad de auditar un análisis de datos».

1. **Escribir el uso.** Decidir quién recibe un taller de refuerzo. Es una decisión reversible y de bajo riesgo.
2. **Definir el constructo.** Detectar errores en un análisis ajeno (peso deseado 50%), proponer la corrección (30%) y conocer los términos (20%).
3. **Clasificar los ítems reales.** Al revisarlos resultan ser: 14 de terminología, 4 de detección y 2 de corrección.
4. **Calcular la cobertura.** Terminología: 14/20 = 70%. Detección: 4/20 = 20%. Corrección: 2/20 = 10%.
5. **Comparar con lo deseado.** Terminología está 50 puntos sobre su peso; detección, 30 por debajo; corrección, 20 por debajo.
6. **Construir un contraejemplo.** Una persona que acierta los 14 de terminología y falla todos los demás obtiene 70/100. Con un corte de aprobación en 70, quedaría **fuera** del refuerzo sin haber detectado un solo error.
7. **Corregir el diseño.** Para 20 ítems con los pesos deseados: 10 de detección, 6 de corrección y 4 de términos. La misma persona obtendría ahora 4/20 = 20/100.
8. **Redactar el alcance.** «Versión 2, con cobertura ajustada al constructo declarado. No se ha estudiado su relación con el desempeño en auditorías reales. Uso permitido: asignación a un taller reversible».

No hizo falta ningún coeficiente para encontrar el problema principal. Calcular un índice de consistencia sobre la versión 1 podría incluso haber dado un valor alto.

## Qué sostiene la evidencia y qué no

La distinción entre consistencia y respaldo de la interpretación, y la idea de validar usos en vez de instrumentos en abstracto, son posiciones centrales en la teoría contemporánea de la medición, desarrolladas por Messick (1995) y Kane (2013), entre otros.

Permanece en debate cuánto deben pesar las consecuencias sociales dentro del concepto mismo de validez, y no existe un umbral universal de confiabilidad válido para toda decisión: depende de lo que cueste equivocarse. Nada en esta clase valida los instrumentos de este programa; sus rúbricas y puntajes son material formativo sin estudio psicométrico que autorice decisiones de alto impacto. Una revisión de ítems hecha con un modelo de lenguaje puede sugerir ambigüedades, pero no constituye evidencia de validez.

## Ejercicios graduados

**Básico.** Una balanza marca siempre 2 kg de más. Di qué propiedad tiene, cuál le falta para «pesar a una persona» y para «saber si ha engordado desde ayer».

<details><summary>Solución</summary>

Es consistente. Para informar el peso absoluto, la interpretación no se sostiene: hay un error sistemático de 2 kg. Para detectar un cambio entre ayer y hoy, con la misma balanza y el mismo sesgo, la interpretación puede sostenerse porque el sesgo se cancela en la diferencia. El mismo instrumento sirve para un uso y no para otro.

</details>

**Intermedio.** Un examen de programación se rinde en 30 minutos, en inglés, en una plataforma que la mitad del grupo nunca ha usado. Se quiere inferir capacidad de depurar código. Nombra dos fuentes de varianza irrelevante y una prueba para cada una.

<details><summary>Solución</summary>

Idioma: aplicar versiones equivalentes en español e inglés, asignadas por sorteo, a personas de competencia comparable; una diferencia sistemática sugiere que se está midiendo lectura en inglés. Familiaridad con la plataforma: ofrecer 15 minutos de práctica a una mitad elegida por sorteo y comparar. El límite de tiempo sería una tercera: es irrelevante solo si depurar rápido no forma parte del constructo declarado.

</details>

**Avanzado.** Escribe el argumento de interpretación y uso para «usar la nota de un portafolio para otorgar una beca de investigación» y señala la inferencia más débil.

<details><summary>Solución</summary>

Cadena: (1) la nota refleja la aplicación correcta de la rúbrica; (2) otro par de evaluadores daría una nota parecida; (3) la calidad del portafolio refleja capacidad de la persona y no ayuda recibida; (4) esa capacidad predice desempeño durante la beca; (5) ordenar por nota produce una asignación aceptable en sus consecuencias. Con asistencia de IA y recursos desiguales, la (3) suele ser la más débil; la (4) es la que menos frecuentemente tiene datos. Evidencia razonable para la (3): defensa oral y tarea presencial. Es válido elegir otra, si se argumenta y se dice qué dato la pondría a prueba.

</details>

## Errores frecuentes

1. **Decir «test validado».** Omite uso, población y fecha, que son parte de la afirmación.
2. **Inferir validez desde confiabilidad.** La consistencia es compatible con medir establemente otra cosa.
3. **Escribir los ítems antes que la tabla de especificaciones.** Se termina midiendo lo que es fácil de preguntar.
4. **Ampliar el uso sin nueva evidencia.** Lo que servía para asignar un taller no queda autorizado para despedir o certificar.
5. **Sobreinterpretar un piloto.** Diez personas detectan problemas; no establecen propiedades.
6. **Olvidar las consecuencias.** Cuando un puntaje se vuelve meta, la enseñanza se desplaza hacia sus ítems y la inferencia original se degrada.

## Prueba de autonomía
Identifica tres amenazas de interpretación en tu instrumento.

## Producto evaluable
Informe de calidad del instrumento.

## Verificación
- ¿El producto cumple el objetivo «distinguir puntuación de competencia»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Constructo | Definido por el propio test | Definición con inclusiones y exclusiones | Incluye conductas que lo refutarían |
| Cobertura | Sin tabla | Tabla de especificaciones | Ítems asignados por una revisora independiente |
| Amenazas | Genéricas | Tres amenazas concretas del instrumento | Cada una con una prueba factible |
| Uso | Implícito | Uso y población declarados | Argumento completo con la inferencia más débil marcada |
| Lenguaje | «Validado» sin estudio | Alcance descrito con precisión | Usos no autorizados explicitados |

## Fuentes de apoyo

- Messick, S. (1995). *Validity of psychological assessment: validation of inferences from persons' responses and performances as scientific inquiry into score meaning*. American Psychologist, 50(9). [https://doi.org/10.1037/0003-066X.50.9.741](https://doi.org/10.1037/0003-066X.50.9.741) — Concepción unificada de validez y sus dos amenazas generales.
- Kane, M. T. (2013). *Validating the interpretations and uses of test scores*. Journal of Educational Measurement, 50(1). [https://doi.org/10.1111/jedm.12000](https://doi.org/10.1111/jedm.12000) — Método del argumento de interpretación y uso; aplícalo a la cadena de la clase.

## Para seguir

- [B08C04 — Calibración entre evaluadores](B08C04-calibracion-entre-evaluadores.md): la fuente de inconsistencia que más pesa cuando corrigen personas.
- [B08C01 — Rúbricas y anclajes](B08C01-rubricas-y-anclajes.md): el instrumento sobre el que se aplica este análisis.
- [B16C01 — Piloto y verificación de instrumentos](../16-validacion-del-programa/B16C01-piloto-y-verificacion-de-instrumentos.md): cómo organizar el piloto.
- [Solución orientativa de esta clase](../../solutions/B08C03.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B08C02 · Defensa oral y revisión](B08C02-defensa-oral-y-revision.md) | [Bloque 08](README.md) · [Índice](../INDEX.md) | [B08C04 · Calibración entre evaluadores →](B08C04-calibracion-entre-evaluadores.md) |
<!-- /nav -->
