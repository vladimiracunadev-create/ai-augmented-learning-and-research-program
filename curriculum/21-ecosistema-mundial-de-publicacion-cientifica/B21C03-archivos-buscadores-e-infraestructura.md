<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B21C02 · Revistas, editoriales, congresos e índices](B21C02-revistas-editoriales-congresos-e-indices.md) | [Bloque 21](README.md) · [Índice](../INDEX.md) | [B21C04 · Revistas y congresos depredadores →](B21C04-revistas-y-congresos-depredadores.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B21C03 — Archivos, buscadores e infraestructura

Bloque: Ecosistema mundial de publicación científica. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Relacionar arXiv, Zenodo, HAL, SciELO y buscadores. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Repositorio archiva; buscador descubre; metadatos permiten identificar; índice selecciona publicaciones según reglas; DOI identifica un objeto. Crossref y DataCite son infraestructuras de identificadores, no evaluadores científicos.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Zenodo genera DOI para registros publicados; HAL archiva trabajos; SciELO facilita acceso a revistas y Google Scholar descubre literatura. No todos son lugares donde enviar un paper.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Versiones de un mismo trabajo y cómo cambia la cifra citada de 18 a 11 por ciento](../../assets/diagramas/clases/B21C03.svg)

## Caso de apertura

Sofía está cerrando un informe (caso ficticio) y debe citar «el estudio de 2023 sobre tutores de programación». Encuentra cinco cosas: un preprint v1 en un servidor, una v3 en el mismo servidor, el artículo en la web de una revista, una copia en un repositorio institucional y una ficha en un buscador académico con 112 citas agregadas. La cifra principal es 18 % en v1 y 11 % en el artículo.

Su asistente de IA le entregó la cifra de 18 % con un enlace a la ficha del buscador. La cita «funciona», en el sentido de que el enlace abre. Sofía tiene que decidir qué objeto está citando, qué versión respalda su frase y cómo dejarlo registrado para que quien lea su informe dentro de un año llegue al mismo sitio.

## Conceptos clave en detalle

**1. Repositorio.** Servicio que recibe y conserva objetos depositados. *Definición operacional:* tiene procedimiento de depósito, política de conservación y página por registro. *Contraejemplo:* un buscador que muestra un PDF alojado por otros no lo está archivando para ti.

**2. Buscador o servicio de descubrimiento.** Sistema que ayuda a encontrar objetos, normalmente agregando metadatos de muchas fuentes. *Definición operacional:* la entrada es una consulta y la salida, una lista ordenada por reglas del servicio. *Contraejemplo:* Zenodo tiene caja de búsqueda, pero su función definitoria es recibir depósitos.

**3. Metadatos.** Descripción estructurada del objeto: autoría, título, fecha, versión, relaciones, licencia. *Definición operacional:* campos que una máquina puede leer e intercambiar. *Contraejemplo:* «ver portada del PDF» no es un valor utilizable en el campo autor.

**4. Identificador persistente.** Cadena asignada a un objeto con un compromiso de mantener su resolución. *Definición operacional:* resuelve a una página del objeto aunque cambie su ubicación, mientras el responsable actualice el registro. *Contraejemplo:* la URL de descarga de un PDF en la web de un laboratorio.

**5. Procedencia.** Registro de cómo llegaste a una afirmación. *Definición operacional:* consulta, servicio, fecha, identificador, versión y página o tabla de la que sale el dato. *Contraejemplo:* «fuente: Google Scholar».

## Desarrollo

### Seis funciones distintas

| Función | Pregunta que responde | Ejemplos | Lo que no hace |
|---|---|---|---|
| Depositar | ¿Dónde queda el objeto? | Zenodo, HAL, arXiv, OSF | No equivale a arbitraje |
| Publicar en revista | ¿Quién lo editó y evaluó? | Revistas, incluidas las de la red SciELO | No garantiza corrección |
| Registrar identificadores | ¿Cómo se resuelve? | Crossref, DataCite | No evalúa ciencia |
| Descubrir | ¿Qué existe sobre esto? | OpenAlex, Semantic Scholar, Google Scholar | No asegura cobertura completa |
| Identificar personas | ¿Quién es esta autora? | ORCID | No certifica su obra |
| Trabajar | ¿Cómo organizo y desarrollo? | Zotero, GitHub | No preserva por sí solo |

Algunas herramientas cubren más de una función. La tabla sirve para preguntar qué función estás usando en cada momento.

### Cómo viajan los metadatos

Una editorial registra un artículo en Crossref con sus metadatos (Hendricks et al., 2020, describen esa infraestructura). Los agregadores los toman, los combinan con otras fuentes e intentan agrupar versiones y desambiguar autores. Cada paso puede introducir errores: dos versiones fundidas en una, un autor partido en dos, citas atribuidas al registro equivocado. Por eso el conteo de citas de una ficha depende del servicio y de la fecha, y por eso el dato sustantivo se toma siempre del objeto.

### Normalizar antes de comparar

El mismo DOI puede aparecer escrito de varias formas. Los DOI no distinguen mayúsculas de minúsculas en caracteres ASCII, así que para deduplicar una bibliografía conviene normalizarlos:

```python
def normalizar(doi):
    d = doi.strip().lower()
    for p in ("https://doi.org/", "http://dx.doi.org/", "doi:"):
        d = d.removeprefix(p)
    return d

refs = ["https://doi.org/10.1038/SDATA.2016.18", "doi:10.1038/sdata.2016.18",
        "10.1038/sdata.2016.18 "]
print({normalizar(r) for r in refs})  # {'10.1038/sdata.2016.18'}
```

Tres entradas, un solo objeto. El código no comprueba que el DOI exista ni que corresponda a la obra citada: eso exige resolverlo y leer.

### Cobertura y silencio

Gusenbauer y Haddaway (2020) evaluaron 28 sistemas de búsqueda académica y encontraron diferencias importantes en su idoneidad para revisiones sistemáticas. La consecuencia: «no aparece» es una afirmación sobre un servicio, una consulta y una fecha. Para sostener que algo no existe hace falta mucho más.

## Ejemplo trabajado paso a paso

Sofía reconstruye su cita. Caso **sintético**.

1. **Parte de la afirmación.** «El tutor mejoró la tasa de aprobación en 18 %».
2. **Lista los objetos.** v1, v3, artículo, copia institucional, ficha del buscador.
3. **Agrupa.** La copia institucional es el manuscrito aceptado; la ficha no es un objeto citable, sino un índice hacia los demás. Quedan cuatro estados de un mismo trabajo.
4. **Localiza la cifra en cada uno.** v1: 18 %. v3: 11 %. Manuscrito aceptado: 11 %. Artículo: 11 %.
5. **Busca la razón.** Las notas de v3 indican que se excluyeron estudiantes duplicados. En v1 había 500 registros con 290 aprobados (58 %); tras retirar 60 duplicados, 44 de ellos aprobados, quedan 246 de 440 (55,9 %). Ese cambio modifica la comparación con el grupo control.
6. **Elige el objeto.** Cita el artículo por su DOI y lee la copia institucional para el texto.
7. **Corrige la frase.** «Se informó una mejora de 11 % (versión editorial; la v1 del preprint informaba 18 % antes de eliminar duplicados)».
8. **Registra procedencia.** Consulta usada, fecha, identificadores, versión leída, tabla de origen y el hecho de que la primera cifra provino de una respuesta de IA no verificada.

## Qué sostiene la evidencia y qué no

**Se sostiene:** que los sistemas de búsqueda difieren en cobertura y funciones, con evaluaciones publicadas, y que existen infraestructuras comunitarias de identificadores y metadatos.

**Se sostiene con condiciones:** que un identificador persistente mantiene accesible una referencia. Depende de que la organización responsable siga actualizando el registro.

**No se sostiene:** que el primer resultado sea la mejor fuente, que un conteo de citas sea igual entre servicios o que la presencia en una infraestructura implique evaluación científica.

**Queda abierto:** cómo citar y preservar respuestas de sistemas que combinan búsqueda y generación, cuya salida puede no repetirse.

## Ejercicio guiado

Crea un mapa de herramientas: Zenodo, HAL, SciELO, OSF, arXiv, Crossref, OpenAlex, Semantic Scholar, Google Scholar, Zotero, ORCID y GitHub.

## Laboratorio aplicado

Selecciona una investigación pública y sigue su identificador, repositorio y versión editorial sin copiar material no autorizado.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Dónde encontrar y dónde depositar un paper son la misma tarea?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B21C03.md).

## Producto de evaluación

Mapa interoperable y registro de procedencia.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Elige la función y una herramienta para cada tarea: (a) dejar citable el dataset de un taller; (b) averiguar qué se ha escrito sobre andamiaje con IA; (c) distinguir a dos autoras llamadas igual.

<details><summary>Solución</summary>

(a) Depositar, por ejemplo en Zenodo, tras comprobar permisos. (b) Descubrir, con al menos dos servicios (por ejemplo OpenAlex y Semantic Scholar), registrando consulta y fecha. (c) Identificar personas, con ORCID, contrastando las obras vinculadas y la fuente de cada vínculo.

</details>

**Ejercicio 2 (intermedio).** Ejecuta mentalmente `normalizar` sobre `"HTTPS://DOI.ORG/10.1136/BMJ.N71"` y sobre `"https://dx.doi.org/10.1136/bmj.n71"`. ¿Coinciden los resultados? Si no, corrige.

<details><summary>Solución</summary>

La primera da `10.1136/bmj.n71`, porque se pasa a minúsculas antes de quitar el prefijo. La segunda queda intacta: la tupla contiene `http://dx.doi.org/` pero no `https://dx.doi.org/`. Hay que añadir ese prefijo. Es un buen ejemplo de fallo silencioso: la función no lanza error, simplemente deja dos entradas para una misma obra.

</details>

**Ejercicio 3 (avanzado).** Un informe afirma: «No existen estudios latinoamericanos sobre tutores con IA en matemáticas (búsqueda en un índice internacional, en inglés)». Diseña la búsqueda mínima que permitiría sostener o corregir la frase y reescríbela para el caso de que no aparezca nada.

<details><summary>Solución</summary>

Añadir fuentes con cobertura regional (SciELO, repositorios institucionales, actas locales), consultas en español y portugués con sinónimos, búsqueda de tesis y seguimiento de referencias de dos trabajos cercanos. Registrar fecha, consultas y resultados por fuente. Si tampoco aparece: «No identificamos estudios latinoamericanos que cumplieran [criterios] en [fuentes], con [consultas], hasta [fecha]». La frase pasa de describir el mundo a describir lo que se hizo.

</details>

## Errores frecuentes

- **Citar la ficha del buscador.** Es un puntero mutable; cita el objeto y su versión.
- **Asumir que todas las versiones dicen lo mismo.** Las cifras pueden cambiar durante la revisión.
- **Confundir «tiene DOI» con «está publicado en revista».** Datasets, software y preprints también pueden tenerlo.
- **Tratar GitHub como archivo.** Un repositorio puede borrarse o reescribirse; deposita la versión que cites.
- **Inferir inexistencia desde una búsqueda.** La cobertura es parcial y la consulta, falible.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Mapa de funciones | Lista de marcas | Herramientas ubicadas por función | Indica qué no hace cada una |
| Seguimiento de versiones | Un enlace | Versiones identificadas | Explica diferencias sustantivas |
| Identificadores | Sin comprobar | Resueltos | Normalizados y contrastados con la obra |
| Procedencia | Ausente | Servicio, fecha y versión | Otra persona llega al mismo dato |
| Derechos | Copia material ajeno | Enlaza y cita | Distingue licencias por versión |

## Fuentes de apoyo

- Hendricks, Tkaczyk, Lin y Feeney (2020). *Crossref: The sustainable source of community-owned scholarly metadata*. Quantitative Science Studies. [doi:10.1162/qss_a_00022](https://doi.org/10.1162/qss_a_00022) — Cómo circulan los metadatos desde las editoriales.
- Gusenbauer y Haddaway (2020). *Which academic search systems are suitable for systematic reviews or meta-analyses?*. Research Synthesis Methods. [doi:10.1002/jrsm.1378](https://doi.org/10.1002/jrsm.1378) — Sostiene la sección de cobertura; lee la comparación entre sistemas.
- HAL. *Open archive*. [Página oficial](https://about.hal.science/en/) — Ejemplo de archivo abierto; revisa condiciones de depósito.
- Zenodo. *Reserve a DOI*. [Página oficial](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/) — Diferencia práctica entre reservar un DOI y publicar el registro.

## Para seguir

- [B22C01 — ORCID, DOI y afiliación](../22-identidad-reputacion-y-trayectoria-cientifica/B22C01-orcid-doi-y-afiliacion.md): identificadores aplicados a tu propia ficha.
- [B20C04 — Revisión sistemática paso a paso](../20-tipologia-de-articulos-tesis-y-publicaciones/B20C04-revision-sistematica-paso-a-paso.md): búsqueda reproducible sobre esta infraestructura.
- [B25C03 — Bibliometría, redes y sesgos](../25-metricas-bibliometricas-citas-e-indice-h/B25C03-bibliometria-redes-y-sesgos.md): sesgos de cobertura en los datos de citas.

## Lecturas y fuentes de partida

- [Zenodo, Digital Object Identifier](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/). Consulta la sección aplicable y registra su vigencia.
- [HAL, open archive and policies](https://about.hal.science/en/). Consulta la sección aplicable y registra su vigencia.
- [ORCID, What is an ORCID iD?](https://support.orcid.org/hc/en-us/articles/360006897334-What-is-an-ORCID-iD-and-how-do-I-use-it). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B21C02 · Revistas, editoriales, congresos e índices](B21C02-revistas-editoriales-congresos-e-indices.md) | [Bloque 21](README.md) · [Índice](../INDEX.md) | [B21C04 · Revistas y congresos depredadores →](B21C04-revistas-y-congresos-depredadores.md) |
<!-- /nav -->
