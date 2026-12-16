<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B06C01 · Búsqueda bibliográfica y fuentes](B06C01-busqueda-bibliografica-y-fuentes.md) | [Bloque 06](README.md) · [Índice](../INDEX.md) | [B06C03 · Grafos y gestión de contradicciones →](B06C03-grafos-y-gestion-de-contradicciones.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B06C02 — RAG y fragmentación

Bloque: Motor de conocimiento · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Construir una recuperación trazable.

## Concepto y glosario
RAG recupera documentos relevantes antes de generar una respuesta; un embedding representa texto numéricamente, no certifica su verdad.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Un equipo monta un asistente sobre el reglamento de prácticas de su facultad. En la demostración alguien pregunta: «¿puedo convalidar las prácticas con experiencia laboral?». El asistente responde que sí y cita el reglamento. La cita existe. Lo que no llegó al modelo fue el párrafo siguiente, que empieza por «No obstante, quedan excluidos…», porque el fragmentador cortaba cada 500 caracteres.

El lanzamiento está previsto para la semana que viene. Hay tres propuestas sobre la mesa: cambiar a un modelo más potente, añadir una base de datos vectorial o detenerse a construir veinte preguntas con los pasajes correctos marcados a mano. Las dos primeras son más vistosas. Ninguna permite saber si el problema quedará resuelto.

El fallo ocurrió antes de generar una sola palabra: la evidencia necesaria no estaba en el contexto. Por eso la clase empieza por la recuperación y por cómo evaluarla, y deja los vectores para después.

> 💡 **Ejemplo breve.** Un fragmento con ID y sección permite localizar el contexto cuando una respuesta cita la clase.

![Tabla de cuatro consultas sintéticas con sus tres pasajes recuperados, los relevantes resaltados y las métricas resultantes](../../assets/diagramas/clases/B06C02.svg)

## Conceptos clave en detalle

**RAG (generación aumentada por recuperación).** Arquitectura que recupera pasajes de un corpus y los entrega al modelo como contexto para responder. *Definición operacional:* para cada respuesta puedes listar los identificadores de los pasajes recuperados. *Contraejemplo:* un modelo que responde de memoria y añade después una cita que parece encajar.

**Fragmento (chunk).** Unidad de texto que se indexa y se recupera. *Definición operacional:* tiene límites definidos por una regla, un identificador y la referencia a su documento de origen. *Contraejemplo:* un corte que separa una regla de su excepción produce dos fragmentos, ninguno de los cuales contiene la norma vigente completa.

**Metadatos.** Campos que acompañan al fragmento: origen, sección, versión, fecha, permisos. *Definición operacional:* permiten filtrar antes de buscar o localizar después de responder. *Contraejemplo:* un fragmento perfecto de la versión derogada del reglamento, sin campo de versión.

**Juicio de relevancia.** Decisión humana sobre qué fragmentos sirven para contestar una consulta dada. *Definición operacional:* una tabla consulta → conjunto de identificadores relevantes, hecha sin mirar lo que devuelve el sistema. *Contraejemplo:* marcar como relevantes los tres primeros resultados del propio buscador; la evaluación se vuelve circular.

**Recall@k, precisión@k y MRR.** Fracción de los relevantes que aparece entre los k primeros; fracción de los k primeros que es relevante; media del inverso de la posición del primer relevante. *Definición operacional:* se calculan sobre la tabla de juicios. *Contraejemplo:* «las respuestas se ven bien» no es ninguna de las tres.

**Fidelidad a la evidencia.** Grado en que la respuesta generada está sostenida por los pasajes recuperados. *Definición operacional:* cada afirmación de la respuesta se puede emparejar con un pasaje que la respalda. *Contraejemplo:* recuperación perfecta seguida de una respuesta que añade un plazo que ningún pasaje menciona.

## Desarrollo

### La cadena completa y dónde se rompe

```mermaid
flowchart LR
    A[Documentos] --> B[Fragmentar]
    B --> C[Indexar con metadatos]
    Q[Consulta] --> D[Recuperar k]
    C --> D
    D --> E[Construir contexto]
    E --> F[Generar]
    F --> G[Respuesta con IDs]
```

Cada etapa tiene un fallo característico: fragmentar puede partir la evidencia; indexar puede incluir versiones obsoletas; recuperar puede no traer el pasaje; construir el contexto puede truncarlo; generar puede contradecirlo. Diagnosticar consiste en preguntar, en ese orden, hasta dónde llegó viva la información correcta.

### Qué hace este repositorio

`export` recorre las clases del catálogo, parte cada archivo por sus encabezados de nivel `##` y escribe un JSONL con los campos `id`, `lesson_id`, `title`, `source` y `text`:

```bash
python3 run.py export --out fragmentos.jsonl
python3 run.py search "retención"
```

El `id` combina la clase y el ordinal de la sección, por ejemplo `B01C01:1`. Tres observaciones para el laboratorio. Primera, un ordinal cambia si se inserta una sección antes, así que no es un identificador estable entre versiones. Segunda, las subsecciones `###` quedan dentro de su sección `##`, de modo que los tamaños son muy desiguales. Tercera, `search` no lee ese JSONL: cuenta apariciones de los términos (sin acentos ni mayúsculas, incluso dentro de otras palabras) en el texto completo de cada clase y ordena clases, no fragmentos. Es una línea base transparente contra la que comparar.

### Estrategias de fragmentación

| Estrategia | Ventaja | Riesgo |
|---|---|---|
| Longitud fija | Trivial y uniforme | Corta reglas, tablas y excepciones |
| Longitud fija con solapamiento | Reduce cortes en la frontera | Duplica texto y resultados |
| Por estructura (secciones) | Respeta unidades del autor | Secciones enormes o mínimas |
| Por estructura con contexto heredado | El fragmento conserva título y ruta | Más trabajo de preparación |
| Recuperar fragmento y devolver sección | Búsqueda fina, contexto amplio | Contextos largos |

No hay ganadora general. Se elige mirando el corpus y se confirma con la tabla de juicios.

### Léxico antes que vectorial

Una función de ranking léxico como BM25, cuya fundamentación exponen Robertson y Zaragoza (2009), pondera frecuencia del término, rareza en la colección y longitud del documento. Es barata, explicable y difícil de superar con nombres propios, códigos o siglas. Los embeddings ayudan cuando consulta y documento dicen lo mismo con palabras distintas. El orden de trabajo recomendable es: juicios de relevancia, línea base léxica, análisis de fallos y, solo entonces, vectores, midiendo si resuelven los fallos observados.

## Ejemplo trabajado paso a paso

Cuatro consultas **sintéticas**, con k = 3.

1. **Juicios hechos a mano.** q1: {a}. q2: {f, z}. q3: {h}. q4: {y}.
2. **Resultados del recuperador.** q1: a, b, c. q2: d, e, f. q3: g, h, i. q4: j, k, l.
3. **Recall@3 por consulta.** 1; 0,5 (falta z); 1; 0. Media: 2,5/4 = 0,625.
4. **Precisión@3 por consulta.** 1/3; 1/3; 1/3; 0. Media: 0,25.
5. **Inverso del primer acierto.** 1; 1/3 (f está tercero); 1/2; 0. MRR: (11/6)/4 ≈ 0,458.
6. **Comprobación en código.**

```python
ranking = {"q1": ["a","b","c"], "q2": ["d","e","f"], "q3": ["g","h","i"], "q4": ["j","k","l"]}
relevantes = {"q1": {"a"}, "q2": {"f","z"}, "q3": {"h"}, "q4": {"y"}}
k = 3; R = P = RR = 0
for q, docs in ranking.items():
    top, rel = docs[:k], relevantes[q]
    hits = [d in rel for d in top]
    R += sum(hits) / len(rel)
    P += sum(hits) / k
    RR += 1 / (hits.index(True) + 1) if any(hits) else 0
n = len(ranking)
print(f"recall@3={R/n:.3f} precision@3={P/n:.3f} MRR={RR/n:.3f}")
```

Imprime `recall@3=0.625 precision@3=0.250 MRR=0.458`.

7. **Leer los fallos, no solo la media.** q4 no recupera nada: hay que abrir `y` y ver si la consulta usa otro vocabulario, si el fragmento está mal cortado o si ni siquiera se indexó. q2 recupera la mitad: si `z` era la excepción a `f`, este «0,5» es el fallo del caso de apertura.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que la recuperación puede evaluarse por separado de la generación con juicios de relevancia, una práctica establecida en recuperación de información, y que los modelos léxicos tipo BM25 tienen una fundamentación conocida (Robertson y Zaragoza, 2009).

**Sostiene de forma dependiente del corpus** cualquier afirmación sobre tamaño de fragmento, solapamiento o superioridad de vectores frente a búsqueda léxica. Un resultado en un benchmark ajeno no decide tu caso.

**No sostiene** que RAG elimine las respuestas inventadas, que un pasaje recuperado sea verdadero ni que la presencia de una cita demuestre fidelidad. La similitud entre representaciones numéricas mide parecido según un modelo; no mide vigencia, autoridad ni verdad.

## Laboratorio guiado
Ejecuta export y search; inspecciona el JSONL; define estrategia de chunking, metadatos y prueba de recuperación antes de añadir vectores.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Encuentra a mano dos pasajes y explica cuál resuelve la pregunta.

## Producto evaluable
Conjunto de consultas y juicios de relevancia.

## Verificación
- ¿El producto cumple el objetivo «construir una recuperación trazable»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Parte este texto ficticio en fragmentos recuperables y asígnales metadatos mínimos: «Art. 4. Se admiten entregas tardías hasta 48 horas. Excepción: no se admiten en el examen final. Art. 5. Las reclamaciones se presentan por escrito».

<details><summary>Solución</summary>

Dos fragmentos, uno por artículo. El primero conserva regla y excepción juntas; separarlas permitiría recuperar «se admiten» sin su límite. Metadatos mínimos: documento, versión o fecha de vigencia, artículo y un identificador, por ejemplo `reglamento-ejemplo:v1:art4`. Si el documento tuviera permisos de acceso, también irían aquí.

</details>

**Ejercicio 2 (intermedio).** Con k = 4, un sistema devuelve [p, q, r, s] para la consulta 1, cuyos relevantes son {r, s, t}, y [u, v, w, x] para la consulta 2, cuyo único relevante es {u}. Calcula recall@4, precisión@4 y MRR medios.

<details><summary>Solución</summary>

Consulta 1: recall 2/3, precisión 2/4 = 0,5, inverso del primer acierto 1/3. Consulta 2: recall 1, precisión 1/4 = 0,25, inverso 1. Medias: recall ≈ 0,833, precisión 0,375, MRR = (1/3 + 1)/2 ≈ 0,667. Observa que la consulta 2 tiene precisión baja por construcción: con un solo relevante, la precisión@4 máxima posible es 0,25.

</details>

**Ejercicio 3 (avanzado).** Al pasar de búsqueda léxica a vectorial, tu recall@5 medio sube de 0,70 a 0,78 en 50 consultas. Al desagregar, en las 10 consultas que contienen códigos de asignatura (como «INF-204») baja de 0,90 a 0,40. Calcula el recall en las otras 40 antes y después y propón una decisión.

<details><summary>Solución</summary>

Antes: (0,70·50 − 0,90·10)/40 = (35 − 9)/40 = 0,65. Después: (0,78·50 − 0,40·10)/40 = (39 − 4)/40 = 0,875. La mejora en consultas sin código es grande y la regresión en consultas con código, grave; la media ocultaba ambas. Opciones a evaluar: búsqueda híbrida, enrutar a léxica cuando se detecta un código o filtrar por metadato `asignatura`. La decisión se toma midiendo la opción elegida sobre los dos subconjuntos, idealmente con consultas nuevas que no se usaron para diseñarla.

</details>

## Errores frecuentes

- **Empezar por la base vectorial.** Sin juicios de relevancia no hay forma de saber si la infraestructura mejoró algo.
- **Evaluar leyendo respuestas finales.** Una respuesta fluida oculta si el pasaje correcto fue recuperado; se diagnostica etapa por etapa.
- **Cortar por caracteres en textos normativos.** Las excepciones y condiciones suelen ir después de la regla y quedan en otro fragmento.
- **Reportar solo la media.** Un subconjunto entero de consultas puede empeorar mientras el promedio sube.
- **Indexar sin versión ni permisos.** Se recuperan documentos derogados o, peor, documentos que quien pregunta no debía ver.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Fragmentación | Corte arbitrario | Regla explícita acorde al corpus | Comparación de dos reglas con la misma batería |
| Metadatos | Solo texto | ID, origen y sección | Versión, vigencia y permisos considerados |
| Juicios de relevancia | Derivados del propio buscador | Consultas con relevantes marcados a mano | Incluye consultas sin respuesta en el corpus |
| Medición | Impresión general | Recall@k y precisión@k calculados | Desagregación por tipo de consulta |
| Trazabilidad | Cita genérica | La respuesta remite a IDs localizables | Fallo diagnosticado hasta la etapa responsable |

## Fuentes de apoyo

- Robertson, S. y Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. Foundations and Trends in Information Retrieval. [DOI](https://doi.org/10.1561/1500000019) — Fundamento de la línea base léxica; lee la derivación de BM25.
- Karpukhin, V. et al. (2020). *Dense Passage Retrieval for Open-Domain Question Answering*. Proceedings of EMNLP 2020. [DOI](https://doi.org/10.18653/v1/2020.emnlp-main.550) — Ejemplo de recuperación vectorial comparada con BM25; lee experimentos y dónde gana cada una.
- Liu, N. F. et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics. [DOI](https://doi.org/10.1162/tacl_a_00638) — Respalda que recuperar el pasaje no garantiza que se use; lee el resumen de resultados.

## Para seguir

- Antes: [B06C01 · Búsqueda bibliográfica y fuentes](B06C01-busqueda-bibliografica-y-fuentes.md) y [B05C02 · Prompts, contexto y trazabilidad](../05-agentes-e-ia/B05C02-prompts-contexto-y-trazabilidad.md).
- Después: [B06C03 · Grafos y gestión de contradicciones](B06C03-grafos-y-gestion-de-contradicciones.md), para cuando dos pasajes recuperados no coinciden.
- Solución orientativa de la prueba de autonomía: [B06C02](../../solutions/B06C02.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B06C01 · Búsqueda bibliográfica y fuentes](B06C01-busqueda-bibliografica-y-fuentes.md) | [Bloque 06](README.md) · [Índice](../INDEX.md) | [B06C03 · Grafos y gestión de contradicciones →](B06C03-grafos-y-gestion-de-contradicciones.md) |
<!-- /nav -->
