<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B05C05 · Evaluar un modelo para tu tarea](../05-agentes-e-ia/B05C05-evaluar-un-modelo-para-tu-tarea.md) | [Bloque 06](README.md) · [Índice](../INDEX.md) | [B06C02 · RAG y fragmentación →](B06C02-rag-y-fragmentacion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B06C01 — Búsqueda bibliográfica y fuentes

Bloque: Motor de conocimiento · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Seleccionar literatura apropiada.

## Concepto y glosario
Fuentes primarias presentan investigación; secundarias sintetizan; una prepublicación puede no tener revisión formal.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Una estudiante encuentra en un servidor de prepublicaciones un artículo que describe exactamente la técnica que necesita para su tesis. Tiene código, resultados llamativos y está citado en varios blogs. Le quedan diez días para entregar el capítulo de métodos.

Antes de construir sobre él, su tutor le pide tres cosas: que compruebe si existe una versión publicada posterior, que mire si hay correcciones o retractación y que busque quién ha intentado reproducirlo. La primera comprobación revela que sí hay versión en revista, con otro título y con una tabla de resultados distinta de la del preprint.

La decisión ahora no es trivial. Citar el preprint es citar lo que leyó, pero no lo que los autores sostienen hoy. Citar la versión publicada sin leerla es atribuirse una lectura que no hizo. Rehacer el capítulo con la versión nueva cuesta tres de sus diez días. Elegir bien exige tratar «el artículo» como lo que es: una obra con varias versiones, cada una con fecha, identificador y estado.

> 💡 **Ejemplo breve.** Busca una técnica en arXiv y comprueba si existe publicación posterior o retractación.

![Cinco registros de dos índices agrupados en dos obras por DOI normalizado y un registro enviado a revisión manual](../../assets/diagramas/clases/B06C01.svg)

## Conceptos clave en detalle

**Fuente primaria.** Documento que presenta de primera mano la investigación, los datos o el argumento en cuestión. *Definición operacional:* contiene o referencia directamente el método con que se obtuvo lo que afirma. *Contraejemplo:* una revisión que resume ese estudio es secundaria, aunque esté publicada en una revista prestigiosa. La clasificación depende de la pregunta: esa misma revisión es fuente primaria si estudias cómo se revisa el campo.

**Prepublicación.** Versión difundida antes o al margen de la revisión formal por pares de una revista. *Definición operacional:* tiene fecha e identificador de versión en el repositorio. *Contraejemplo:* suponer que por estar en un repositorio conocido fue revisada por pares.

**Versión de registro.** Versión que el editor mantiene como oficial, junto con sus correcciones y avisos. *Definición operacional:* se llega a ella por el DOI del editor y se comprueban sus actualizaciones. *Contraejemplo:* un PDF guardado hace tres años en tu disco.

**Ecuación de búsqueda.** Combinación de términos, operadores, campos y filtros enviada a un índice. *Definición operacional:* puede copiarse y ejecutarse de nuevo, con fecha. *Contraejemplo:* una pregunta en lenguaje natural a un asistente cuyos documentos consultados no puedes enumerar.

**Exhaustividad y precisión de búsqueda.** La primera es la fracción de lo pertinente que la búsqueda recupera; la segunda, la fracción de lo recuperado que es pertinente. *Definición operacional:* la exhaustividad se aproxima comprobando cuántos artículos conocidos de antemano aparecen. *Contraejemplo:* juzgar buena una búsqueda porque sus diez primeros resultados son pertinentes; eso dice algo de precisión y nada de lo que faltó.

**Deduplicación.** Identificación de registros que corresponden a la misma obra. *Definición operacional:* se aplica una clave explícita (DOI normalizado) y una revisión manual para lo que no la tiene. *Contraejemplo:* borrar filas con títulos parecidos, que puede fusionar un artículo con su fe de erratas.

## Desarrollo

### Construir la ecuación

Parte la pregunta en dos o tres bloques conceptuales. Dentro de cada bloque une sinónimos con `OR`; entre bloques usa `AND`. Para «¿la práctica de recuperación mejora la retención en programación?»:

```text
("retrieval practice" OR "testing effect")
AND (programming OR "computer science education")
AND (retention OR "delayed test")
```

Cada `AND` añadido sube la precisión y arriesga exhaustividad: un estudio pertinente que no use ninguna palabra del tercer bloque desaparece. Por eso se prueba la ecuación contra dos o tres artículos que ya sabes que deben salir (artículos semilla). Si no salen, el problema está en la ecuación o en la cobertura del índice, y conviene saber en cuál.

### Elegir índices

Los buscadores académicos no son intercambiables. Gusenbauer y Haddaway (2020) evaluaron 28 sistemas y concluyeron que varios, entre ellos Google Scholar, tienen limitaciones importantes para usarse como sistema principal en revisiones sistemáticas, aunque pueden servir como complemento. Las interfaces cambian desde esa fecha, así que comprueba operadores y cobertura vigentes. La regla que se mantiene: usa al menos dos fuentes de naturaleza distinta y documenta cada una. PRISMA-S (Rethlefsen et al., 2021) ofrece una lista de lo que conviene reportar de una búsqueda.

### Clasificar por tipo y por calidad, por separado

Tipo y calidad son ejes diferentes. Una prepublicación puede ser excelente y un artículo publicado, débil.

| Documento | Tipo | Qué comprobar antes de usarlo |
|---|---|---|
| Artículo empírico en revista | Primaria | Diseño, muestra, correcciones, retractación |
| Revisión sistemática | Secundaria | Estrategia de búsqueda, fecha de corte |
| Prepublicación | Primaria sin revisión formal asegurada | Versión, existencia de publicación posterior |
| Documentación técnica oficial | Primaria sobre el producto | Versión del software, fecha |
| Entrada de blog | Variable | A qué fuente remite; úsala para llegar a ella |
| Respuesta de un asistente | No es fuente | Sirve como pista de búsqueda |

### Seguir la obra en el tiempo

```mermaid
flowchart TD
    A[Documento candidato] --> B{¿Tiene DOI?}
    B -->|Sí| C[Contrastar título y autores en el registro]
    B -->|No| D[Registrar URL, fecha de acceso y versión]
    C --> E{¿Hay versión posterior, corrección o retractación?}
    D --> E
    E -->|Retractado| F[No usar como evidencia; citar solo si se discute]
    E -->|Versión nueva| G[Leer diferencias en métodos y resultados]
    E -->|Sin novedades halladas| H[Incluir con fecha de comprobación]
```

«Sin novedades halladas» no significa que no existan. Por eso la fecha de comprobación forma parte del registro y se repite antes de entregar o publicar.

## Ejemplo trabajado paso a paso

Deduplicar un registro pequeño. Los dos DOI son reales; la agrupación de filas y el informe técnico son **material de ejercicio**.

1. **Exportación cruda.** Cinco filas procedentes de dos índices: `10.1145/3447772`, `https://doi.org/10.1145/3447772`, `DOI:10.1136/BMJ.N71`, `10.1136/bmj.n71` y un informe técnico sin DOI.
2. **Problema.** Una comparación literal diría que hay cinco obras distintas. El prefijo y las mayúsculas cambian; los DOI no distinguen mayúsculas de minúsculas.
3. **Regla.** Quitar prefijos `https://doi.org/` y `doi:`, pasar a minúsculas y agrupar. Lo que no tenga DOI va a revisión manual.
4. **Código.**

```python
import re
filas = [
    ("10.1145/3447772", "Knowledge Graphs"),
    ("https://doi.org/10.1145/3447772", "Knowledge graphs"),
    ("DOI:10.1136/BMJ.N71", "The PRISMA 2020 statement"),
    ("10.1136/bmj.n71", "PRISMA 2020"),
    ("", "Informe técnico ficticio"),
]
def clave(doi):
    d = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", doi.strip(), flags=re.I)
    return d.lower() or None
grupos, sin_doi = {}, []
for doi, titulo in filas:
    k = clave(doi)
    if k: grupos.setdefault(k, []).append(titulo)
    else: sin_doi.append(titulo)
for k, t in grupos.items(): print(k, len(t))
print("revisar a mano:", sin_doi)
```

5. **Salida.** `10.1145/3447772 2`, `10.1136/bmj.n71 2` y `revisar a mano: ['Informe técnico ficticio']`.
6. **Balance.** 5 registros → 2 obras con DOI + 1 pendiente de revisión. Se conservan los índices de procedencia de cada fila: saber que ambos índices la hallaron es información.
7. **Límite.** La clave no une un preprint con su versión de revista, que suelen tener DOI distintos. Esa relación se anota a mano como «versión de», sin fusionar, porque los contenidos pueden diferir.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que la elección del sistema de búsqueda condiciona qué se encuentra y cuán reproducible es la consulta (Gusenbauer y Haddaway, 2020).

**Sostiene por consenso metodológico** que las búsquedas deben reportarse con suficiente detalle para repetirlas; PRISMA-S recoge ese consenso para revisiones sistemáticas (Rethlefsen et al., 2021).

**No sostiene** que la revisión por pares garantice que un resultado sea correcto, ni que su ausencia lo invalide. No sostiene que un número alto de citas mida calidad. Y no sostiene que una búsqueda sin retractaciones halladas certifique que la obra está libre de problemas: certifica qué se consultó y cuándo.

## Laboratorio guiado
Diseña ecuaciones de búsqueda, utiliza dos índices y registra DOI/URL y criterios de selección.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Clasifica documentos por tipo y calidad sin IA.

## Producto evaluable
Registro bibliográfico deduplicado.

## Verificación
- ¿El producto cumple el objetivo «seleccionar literatura apropiada»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica por tipo y di qué comprobarías primero: (a) un manual oficial de una biblioteca de Python; (b) un metaanálisis; (c) un hilo en una red social donde un investigador anuncia sus resultados.

<details><summary>Solución</summary>

(a) Fuente primaria sobre el comportamiento documentado del producto; comprobar que la versión coincide con la que usas. (b) Fuente secundaria; comprobar fecha de corte y estrategia de búsqueda. (c) Anuncio de parte interesada; sirve para localizar el artículo o preprint, y lo primero es llegar a ese documento y leer los métodos.

</details>

**Ejercicio 2 (intermedio).** Conoces de antemano 8 artículos pertinentes. La ecuación A devuelve 400 registros e incluye 7 de ellos; la B devuelve 60 e incluye 4. En una muestra aleatoria de 40 resultados de cada una, juzgas pertinentes 6 en A y 18 en B. Estima exhaustividad sobre semillas y precisión en muestra, y elige.

<details><summary>Solución</summary>

A: exhaustividad sobre semillas 7/8 = 87,5 %; precisión en muestra 6/40 = 15 %. B: 4/8 = 50 %; 18/40 = 45 %. Para una revisión que afirmará algo sobre ausencia de estudios, A es preferible: B deja fuera la mitad de lo que ya sabías que existía. Para orientarse en una tarde, B puede bastar. Conviene leer qué términos usa la semilla que A tampoco encontró. Con 8 semillas, cada una mueve la estimación 12,5 puntos.

</details>

**Ejercicio 3 (avanzado).** Tu capítulo cita un artículo que fue retractado después de que lo leyeras. Su resultado sostiene uno de tus tres argumentos. Describe el procedimiento completo, incluido qué escribes en el capítulo.

<details><summary>Solución</summary>

Primero leer el aviso de retractación y su motivo, con fecha. Segundo, identificar qué afirmaciones tuyas dependen del artículo y marcarlas. Tercero, buscar evidencia independiente, descartando trabajos cuyo único apoyo sea el retractado. Cuarto, reescribir: si hay evidencia independiente, sustituir; si no, retirar el argumento o presentarlo como hipótesis. Quinto, dejar constancia en el registro bibliográfico. Si la retractación es parte de la historia del problema, se puede citar señalándola de forma explícita. No basta con borrar la cita y conservar la frase que dependía de ella.

</details>

## Errores frecuentes

- **Buscar con la frase de la pregunta.** Solo recupera a quien escribe como tú; los sinónimos y el vocabulario del campo quedan fuera.
- **Confundir tipo con calidad.** «Publicado» y «sólido» son atributos distintos; hay que leer el diseño.
- **Citar el preprint sin mirar si cambió.** Se puede terminar atribuyendo a los autores un resultado que ellos mismos corrigieron.
- **Deduplicar por parecido de títulos.** Fusiona obras distintas, como un artículo y su corrección, que es justo el documento que no se debe perder.
- **No guardar la ecuación ni la fecha.** La búsqueda deja de poder actualizarse o defenderse seis meses después.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Ecuación | Palabras sueltas | Bloques con sinónimos y operadores | Probada contra artículos semilla y revisada |
| Índices | Uno, sin documentar | Dos, con fecha y filtros | Explica qué aportó en exclusiva cada uno |
| Clasificación | Por prestigio | Tipo y calidad por separado | Justifica la calidad con rasgos del diseño |
| Versiones | No se comprueban | Versión posterior y avisos revisados | Documenta diferencias entre versiones |
| Registro | Lista de enlaces | Deduplicado con DOI o URL y criterio | Procedencia conservada y pendientes visibles |

## Fuentes de apoyo

- Gusenbauer, M. y Haddaway, N. R. (2020). *Which academic search systems are suitable for systematic reviews or meta-analyses? Evaluating retrieval qualities of Google Scholar, PubMed, and 26 other resources*. Research Synthesis Methods. [DOI](https://doi.org/10.1002/jrsm.1378) — Sostiene que la elección del índice importa; lee la tabla comparativa y la discusión.
- Rethlefsen, M. L. et al. (2021). *PRISMA-S: an extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews*. Systematic Reviews. [DOI](https://doi.org/10.1186/s13643-020-01542-z) — Respalda qué debe constar de una búsqueda para poder repetirla; usa su lista de ítems.

## Para seguir

- Antes: [B04C02 · Revisión del estado del arte](../04-metodologia-cientifica/B04C02-revision-del-estado-del-arte.md), donde se decide para qué se busca.
- Después: [B06C02 · RAG y fragmentación](B06C02-rag-y-fragmentacion.md), sobre recuperación dentro de un corpus propio, y [B06C03 · Grafos y gestión de contradicciones](B06C03-grafos-y-gestion-de-contradicciones.md).
- Solución orientativa de la prueba de autonomía: [B06C01](../../solutions/B06C01.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B05C05 · Evaluar un modelo para tu tarea](../05-agentes-e-ia/B05C05-evaluar-un-modelo-para-tu-tarea.md) | [Bloque 06](README.md) · [Índice](../INDEX.md) | [B06C02 · RAG y fragmentación →](B06C02-rag-y-fragmentacion.md) |
<!-- /nav -->
