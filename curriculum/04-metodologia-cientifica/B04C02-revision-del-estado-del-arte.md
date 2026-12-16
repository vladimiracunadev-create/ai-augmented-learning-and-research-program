<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C01 · Preguntas, hipótesis y operacionalización](B04C01-preguntas-hipotesis-y-operacionalizacion.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C03 · Diseño y análisis de investigación →](B04C03-diseno-y-analisis-de-investigacion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B04C02 — Revisión del estado del arte

Bloque: Metodología científica · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Identificar una brecha verificable.

## Concepto y glosario
Una revisión organiza qué se conoce, cómo se estudió y qué problemas quedan abiertos.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Un estudiante de posgrado quiere proponer un estudio sobre retroalimentación generada por IA en cursos de programación. Ha pedido a un asistente «un resumen del estado del arte» y recibió cuatro párrafos fluidos que terminan con la frase habitual: faltan estudios longitudinales. Su directora le hace tres preguntas: ¿qué buscaste?, ¿qué descartaste y por qué?, ¿qué estudio concreto te haría retirar la palabra «faltan»?

No puede contestar ninguna. Tiene dos semanas antes de entregar el anteproyecto y dos caminos. El primero es pulir los cuatro párrafos y añadirles citas que los respalden, es decir, buscar literatura para una conclusión ya escrita. El segundo es tirar el texto, escribir un protocolo de búsqueda y aceptar que la brecha puede no existir, con lo que perdería su tema.

El segundo camino es más caro ahora y más barato después: descubrir en la defensa que la «brecha» fue cubierta por tres artículos con otro vocabulario cuesta un año. La clase trata de cómo producir una afirmación de ausencia que otra persona pueda auditar.

> 💡 **Ejemplo breve.** Dos estudios pueden discrepar porque usan instrumentos o poblaciones diferentes; no se resuelve contando votos.

![Embudo de revisión: de 420 registros a 9 estudios incluidos, con las exclusiones de cada etapa](../../assets/diagramas/clases/B04C02.svg)

## Conceptos clave en detalle

**Estado del arte.** Mapa argumentado de qué se ha preguntado, con qué métodos, con qué resultados y con qué límites. *Definición operacional:* cada afirmación sintética apunta a filas identificables de una matriz de literatura. *Contraejemplo:* una sucesión de resúmenes, un artículo por párrafo, sin comparación entre ellos.

**Protocolo de búsqueda.** Descripción de fuentes, cadenas, fechas y filtros suficiente para repetir la consulta. *Definición operacional:* incluye la cadena literal usada en cada base y la fecha de ejecución. *Contraejemplo:* «se buscó en bases académicas con palabras clave relacionadas».

**Criterios de inclusión y exclusión.** Reglas que deciden qué documentos entran. *Definición operacional:* dos lectores aplican las reglas a la misma muestra y sus discrepancias pueden resolverse citando una regla. *Contraejemplo:* «se incluyeron los estudios más relevantes», porque la relevancia se decide después de conocer el resultado.

**Matriz de literatura.** Tabla con una fila por estudio y columnas comparables: pregunta, población, diseño, instrumento, resultado, limitación, localizador. *Definición operacional:* puedes ordenar o filtrar por una columna y obtener una respuesta con sentido. *Contraejemplo:* una columna «notas» con texto libre distinto en cada fila.

**Brecha verificable.** Combinación de condiciones no cubierta por la literatura encontrada con un protocolo declarado, y cuya cobertura cambiaría alguna conclusión. *Definición operacional:* se enuncia como «con este protocolo y hasta esta fecha no se hallaron estudios que reúnan X, Y y Z» y va acompañada de la razón por la que importa. *Contraejemplo:* «nadie lo ha estudiado en mi universidad» es una ausencia cierta que, por sí sola, puede no cambiar nada.

**Saturación local.** Punto en que nuevas rondas de búsqueda dejan de aportar estudios que modifiquen la matriz. *Definición operacional:* se registra cuántos incluidos nuevos aportó cada ronda. *Contraejemplo:* parar porque se alcanzó el número de referencias que pide la plantilla.

## Desarrollo

### El embudo y sus pérdidas

Una revisión es una secuencia de reducciones: se identifican registros, se eliminan duplicados, se criban títulos y resúmenes, se leen textos completos y se incluye una parte. En cada paso se pierde algo, y la disciplina consiste en contar las pérdidas. La declaración PRISMA 2020 (Page et al., 2021) formaliza ese reporte para revisiones sistemáticas, especialmente en salud. No necesitas una revisión sistemática para un anteproyecto, pero sí te sirve su idea central: quien lee debe poder reconstruir cómo se pasó de cientos de registros a unos pocos estudios.

```mermaid
flowchart TD
    A[Registros identificados] --> B[Sin duplicados]
    B --> C[Cribado de titulo y resumen]
    C -->|excluidos con regla| X1[Contar]
    C --> D[Texto completo]
    D -->|no accesibles| X2[Contar aparte]
    D -->|excluidos con motivo| X3[Contar por motivo]
    D --> E[Incluidos en la matriz]
    E --> F[Sintesis y brecha]
```

### Leer en horizontal

El error de oficio más común es leer en vertical: terminar un artículo, resumirlo, pasar al siguiente. La síntesis aparece al leer en horizontal, columna por columna: todas las poblaciones, luego todos los instrumentos, luego todas las comparaciones. Es ahí donde se ve que los cinco estudios «a favor» midieron desempeño con la herramienta abierta y los dos «en contra» midieron desempeño sin ella. Esa frase vale más que siete resúmenes.

### Cuando los estudios discrepan

Ante resultados opuestos, recorre en orden cinco explicaciones antes de hablar de controversia: (1) miden constructos distintos con el mismo nombre; (2) estudian poblaciones distintas; (3) comparan contra cosas distintas; (4) miden en momentos distintos; (5) la precisión es tan baja que ambos resultados son compatibles con el mismo efecto. Contar cuántos artículos caen de cada lado ignora las cinco.

### El lugar de la IA y los límites del método

Un asistente puede proponer sinónimos para la cadena de búsqueda, sugerir columnas o señalar celdas vacías. No puede atestiguar que un artículo diga algo que tú no has leído. Regla práctica: ninguna celda de «resultado» se da por comprobada sin página, tabla o sección leída por una persona. Los límites restantes son estructurales: la literatura publicada sobrerrepresenta resultados llamativos, los índices cubren de forma desigual idiomas y disciplinas, y los textos inaccesibles no se vuelven irrelevantes por serlo.

## Ejemplo trabajado paso a paso

Los conteos siguientes son **ficticios**; el procedimiento es el que importa.

1. **Pregunta.** En cursos universitarios de programación, ¿qué efecto tiene la retroalimentación generada por IA sobre el desempeño posterior *sin* asistencia?
2. **Identificación.** La base A devuelve 240 registros y la base B, 180: 420 en total.
3. **Deduplicación.** 95 registros están repetidos. Quedan 420 − 95 = 325.
4. **Cribado.** Se excluyen 281 por título o resumen (no universitario, no programación, sin intervención). Pasan 44.
5. **Acceso.** 6 textos completos no se consiguen. Se leen 38 y se listan los 6 pendientes.
6. **Elegibilidad.** Se excluyen 29: 17 midieron solo desempeño asistido, 8 no tienen comparación y 4 son opiniones. Comprobación: 17 + 8 + 4 = 29. Se incluyen 9.
7. **Lectura horizontal.** De los 9, 7 miden en la misma semana de la intervención y 2 miden después de cuatro semanas o más.
8. **Enunciar la brecha.** «Con las bases A y B, la cadena del anexo y hasta la fecha de búsqueda, hallamos solo dos estudios comparativos que midan desempeño sin asistencia a cuatro semanas o más; seis textos no pudieron leerse». Esta frase puede ser refutada con un artículo concreto, que es exactamente lo que se le pide.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que reportar fuentes, estrategia y flujo de selección es lo que permite evaluar y actualizar una revisión; es la base de guías como PRISMA 2020 (Page et al., 2021) y de su extensión para reportar búsquedas, PRISMA-S (Rethlefsen et al., 2021).

**Sostiene con reservas** que seguir una guía de reporte garantice una buena revisión. Se puede documentar con todo detalle una búsqueda pobre. La guía hace visible la decisión; no la mejora sola.

**No sostiene** que la ausencia de resultados en tu búsqueda equivalga a ausencia de investigación, ni que exista un número de referencias a partir del cual el estado del arte esté completo. Tampoco sostiene que un resumen automático pueda sustituir la lectura de métodos: las diferencias que explican una discrepancia suelen estar ahí.

## Laboratorio guiado
Define consulta, inclusión y exclusión; lee tres artículos primarios accesibles y compara diseño, muestra y limitaciones.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Reformula la brecha sin consultar resúmenes automáticos.

## Producto evaluable
Matriz de literatura con páginas y citas comprobadas.

## Verificación
- ¿El producto cumple el objetivo «identificar una brecha verificable»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Reescribe esta frase de metodología para que otra persona pueda repetir la búsqueda: «Se consultaron artículos recientes e importantes sobre aprendizaje con IA».

<details><summary>Solución</summary>

Faltan base, cadena, fecha, periodo, idioma y criterios. Una versión aceptable (con valores de ejemplo): «El [fecha] se consultó [base] con la cadena ("retrieval practice" OR "testing effect") AND ("large language model" OR chatbot), periodo 2022–2026, inglés y español; se incluyeron estudios empíricos con estudiantes universitarios y una medida sin asistencia; se excluyeron editoriales y resúmenes de congreso sin texto completo». La palabra «importantes» desaparece: era un criterio inaplicable.

</details>

**Ejercicio 2 (intermedio).** Tres estudios ficticios sobre toma de apuntes con IA: E1, +12 puntos, prueba inmediata con apuntes a la vista, n = 30; E2, −6 puntos, prueba a los 21 días sin apuntes, n = 120; E3, +9 puntos, prueba inmediata con apuntes, n = 25. Un borrador concluye «la mayoría encuentra un efecto positivo». Escribe la síntesis que corresponde.

<details><summary>Solución</summary>

El conteo (2 contra 1) mezcla dos resultados distintos. Síntesis: en los dos estudios pequeños que miden desempeño inmediato con los apuntes disponibles se observan diferencias favorables; en el único que mide recuerdo diferido sin apuntes, que es además el de mayor muestra, la diferencia es desfavorable. La matriz no permite separar el efecto del momento del efecto de tener apuntes, porque ambas condiciones cambian juntas. La brecha candidata es un estudio que cruce esos dos factores.

</details>

**Ejercicio 3 (avanzado).** Tú y otra persona cribáis por separado los mismos 100 resúmenes. Coincidís en incluir 12 y en excluir 70; tú incluyes 10 que la otra persona excluye y ella incluye 8 que tú excluyes. Calcula el acuerdo observado, el acuerdo esperado por azar y el kappa de Cohen. Di qué harías con el resultado.

<details><summary>Solución</summary>

Acuerdo observado: (12 + 70)/100 = 0,82. Tú incluyes 22 y la otra persona 20, así que el acuerdo esperado es 0,22·0,20 + 0,78·0,80 = 0,044 + 0,624 = 0,668. Kappa = (0,82 − 0,668)/(1 − 0,668) = 0,152/0,332 ≈ 0,46. El 82 % parecía alto porque casi todo se excluye; sobre los 30 documentos que alguien quiso incluir solo coincidís en 12. Antes de seguir conviene leer las 18 discrepancias, identificar qué regla se interpreta de dos maneras, reescribirla y volver a cribar una muestra nueva.

</details>

## Errores frecuentes

- **Buscar respaldo para una brecha ya decidida.** La búsqueda se detiene en cuanto confirma y nunca prueba el vocabulario con el que otros habrían formulado lo mismo.
- **Contar votos.** Trata como equivalentes estudios que difieren en instrumento, comparación, momento y precisión.
- **Citar desde el resumen.** El resumen suele omitir la condición que limita el resultado; la afirmación termina siendo más general que el estudio.
- **Ocultar los textos inaccesibles.** Si seis documentos elegibles no se leyeron, la conclusión está condicionada a esa ausencia y debe decirlo.
- **Confundir novedad con relevancia.** Una combinación de población, país y herramienta casi siempre es nueva; falta argumentar qué conclusión cambiaría al estudiarla.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Búsqueda | Sin cadena ni fecha | Bases, cadenas y fecha reproducibles | Prueba la cadena contra artículos que ya sabía que debían aparecer |
| Selección | «Los más relevantes» | Criterios escritos y conteos por etapa | Doble cribado de una muestra con discrepancias resueltas |
| Matriz | Resúmenes sueltos | Columnas comparables y localizadores | Explica una discrepancia leyendo en horizontal |
| Brecha | «Faltan estudios» | Enunciado acotado por protocolo y fecha | Indica qué hallazgo la refutaría y por qué importa |
| Verificación de citas | Citas sin abrir | Tres fuentes leídas con página o sección | Separa lo leído, lo leído parcialmente y lo pendiente |

## Fuentes de apoyo

- Page, M. J. et al. (2021). *The PRISMA 2020 statement: an updated guideline for reporting systematic reviews*. BMJ. [DOI](https://doi.org/10.1136/bmj.n71) — Sostiene el reporte del embudo de selección; mira la lista de comprobación y el diagrama de flujo.
- Rethlefsen, M. L. et al. (2021). *PRISMA-S: an extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews*. Systematic Reviews. [DOI](https://doi.org/10.1186/s13643-020-01542-z) — Respalda qué debe constar de una búsqueda para poder repetirla; usa su lista de ítems.
- Grant, M. J. y Booth, A. (2009). *A typology of reviews: an analysis of 14 review types and associated methodologies*. Health Information & Libraries Journal. [DOI](https://doi.org/10.1111/j.1471-1842.2009.00848.x) — Ayuda a no llamar sistemática a una revisión rápida; lee la tabla de tipos.

## Para seguir

- Antes: [B04C01 · Preguntas, hipótesis y operacionalización](B04C01-preguntas-hipotesis-y-operacionalizacion.md), porque los criterios de inclusión salen de la pregunta.
- Después: [B04C03 · Diseño y análisis](B04C03-diseno-y-analisis-de-investigacion.md) para convertir la brecha en un diseño, y [B06C01 · Búsqueda bibliográfica y fuentes](../06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md) para la técnica de búsqueda en detalle.
- Solución orientativa de la prueba de autonomía: [B04C02](../../solutions/B04C02.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C01 · Preguntas, hipótesis y operacionalización](B04C01-preguntas-hipotesis-y-operacionalizacion.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C03 · Diseño y análisis de investigación →](B04C03-diseno-y-analisis-de-investigacion.md) |
<!-- /nav -->
