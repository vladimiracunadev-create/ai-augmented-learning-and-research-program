<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B23C01 · Arquitectura del manuscrito e IMRaD](B23C01-arquitectura-del-manuscrito-e-imrad.md) | [Bloque 23](README.md) · [Índice](../INDEX.md) | [B23C03 · Revisión editorial, defensa y respuesta a pares →](B23C03-revision-editorial-defensa-y-respuesta-a-pares.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B23C02 — LaTeX, Markdown, Word y referencias

Bloque: Ingeniería de papers asistida por IA. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Crear manuscritos y citas reproducibles. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

LaTeX es maquetación declarativa; Markdown estructura texto; Word permite edición visual; BibTeX organiza metadatos de citas. PDF es formato de distribución, no fuente principal de edición.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un artículo escrito en Markdown puede convertirse a DOCX o TeX, pero requiere revisión de bibliografía, ecuaciones, tablas y formato editorial.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Fuente canónica con sus tres derivados y el resultado del control de claves de cita del ejemplo trabajado](../../assets/diagramas/clases/B23C02.svg)

## Caso de apertura

Tres coautoras escriben un artículo metodológico. Una trabaja en LaTeX desde hace años, otra escribe en Markdown dentro del repositorio donde vive el análisis y la tercera, clínica, solo revisará en Word con control de cambios. Faltan diez días. Han circulado siete archivos, uno llamado `final_v3_ahora_si.docx`, y la tabla 2 tiene valores distintos en dos de ellos. La bibliografía contiene 48 entradas; alguien pidió a un asistente de IA «completar los DOI que faltan».

La decisión difícil tiene dos partes. Primero, elegir una única fuente de verdad cuando cualquier elección le impone costo a alguien: migrar todo a LaTeX excluye a la clínica, pasar todo a Word rompe la conexión con el código que genera las tablas. Segundo, decidir qué hacer con los DOI añadidos por el asistente, que se ven perfectos. Revisarlos uno a uno cuesta una tarde; no revisarlos traslada el riesgo al registro publicado. Ninguna herramienta resuelve esto por sí sola. Lo que lo resuelve es un flujo de trabajo donde cada artefacto tiene un origen conocido.

## Conceptos clave en detalle

**Fuente canónica.** El archivo desde el que se regeneran todos los demás. *Definición operacional:* si borras los derivados (PDF, DOCX para revisión), puedes reconstruirlos sin pérdida de contenido. *Contraejemplo:* un PDF corregido a mano en un editor de PDF; la corrección desaparece en la siguiente exportación.

**Artefacto derivado.** Salida producida por una transformación de la fuente. *Definición operacional:* se conoce el comando o la secuencia de pasos que lo generó. *Contraejemplo:* una figura retocada en un programa gráfico sin guardar el original ni anotar el retoque.

**Clave de cita.** Identificador corto que une una mención en el texto con una entrada bibliográfica. *Definición operacional:* cada clave usada tiene exactamente una entrada y cada entrada conservada se usa. *Contraejemplo:* `seglen97` en el archivo `.bib` y `seglen1997` en el texto; para una persona son lo mismo, para el procesador no.

**Verificación de referencia.** Comprobación de que la obra existe, es la que se cree y dice lo que se le atribuye. *Definición operacional:* tres actos separados: resolver el identificador, cotejar metadatos y leer el pasaje pertinente. *Contraejemplo:* un DOI que resuelve a un artículo real sobre otro tema supera el primer acto y falla el segundo.

**Referencia cruzada.** Enlace interno a una figura, tabla, ecuación o sección. *Definición operacional:* el número visible se calcula a partir de una etiqueta. *Contraejemplo:* escribir «véase la tabla 3» a mano y luego insertar una tabla nueva antes.

**Compilación limpia.** Construcción del documento desde cero en un entorno que no depende de archivos residuales. *Definición operacional:* en una copia nueva de la carpeta, el comando documentado produce el PDF sin intervención. *Contraejemplo:* «en mi máquina compila», gracias a un estilo instalado localmente que no está en el repositorio.

## Desarrollo

### Qué resuelve cada formato

| Necesidad | Markdown | LaTeX | Word |
|---|---|---|---|
| Diferencias legibles en control de versiones | Muy buenas | Buenas | Pobres sin herramientas adicionales |
| Ecuaciones extensas | Aceptables, según conversor | Muy buenas | Aceptables |
| Comentarios de personas no técnicas | Incómodos | Incómodos | Muy buenos |
| Plantillas editoriales | Dependen de conversión | Frecuentes en física, matemática, computación | Frecuentes en muchas áreas |
| Integración con código y datos | Directa | Buena | Débil |
| Curva de entrada | Baja | Alta | Baja |

La tabla orienta; la restricción dura suele ponerla el destino. Antes de elegir, abre las instrucciones para autores vigentes de la revista o congreso y comprueba qué formatos acepta para envío y para versión final. La lista [VENUE-CHECKLIST.md](../../templates/VENUE-CHECKLIST.md) sirve para registrarlo.

### La cadena de conversión pierde información

Cada conversión es una función con pérdidas. De Markdown a DOCX se conservan bien encabezados y énfasis; se pueden degradar tablas complejas, notas y posiciones de figuras. De DOCX a LaTeX el riesgo se concentra en ecuaciones y caracteres especiales. De PDF hacia cualquier formato editable se reconstruye una estructura que el PDF ya no guarda de forma fiable. De ahí una regla: las conversiones van en una sola dirección, desde la fuente canónica hacia los derivados, y los comentarios recibidos en un derivado se incorporan a mano en la fuente.

```mermaid
flowchart LR
    D[Datos y codigo] --> F[Fuente canonica]
    B[Bibliografia .bib verificada] --> F
    F --> P[PDF de lectura]
    F --> W[DOCX para revision]
    F --> T[Paquete de envio]
    W -.comentarios, incorporados a mano.-> F
```

### Verificar una referencia en tres actos

El primer acto es resolver: abrir `https://doi.org/<DOI>` o consultar la agencia de registro. Para DOI registrados en Crossref, `https://api.crossref.org/works/<DOI>` devuelve metadatos en JSON. No todos los DOI son de Crossref (DataCite registra muchos conjuntos de datos y depósitos), así que una respuesta vacía allí no prueba inexistencia. El segundo acto es cotejar título, autores, año y lugar de publicación contra lo que vas a citar. El tercero es leer: la obra puede existir y no sostener tu frase. Walters y Wilder (2023) documentaron tanto referencias fabricadas como referencias reales con errores sustantivos en respuestas de ChatGPT, que son dos fallas distintas y exigen controles distintos.

### Lo automatizable y lo que no

Se puede automatizar la correspondencia entre claves y entradas, la detección de duplicados, la compilación y la comparación de cifras entre tablas generadas y texto. Se puede semiautomatizar la resolución de identificadores, con revisión humana de los desajustes. No se puede delegar a un script la pregunta de si la fuente sostiene la afirmación. Sandve et al. (2013) proponen reglas para investigación computacional reproducible que encajan con esta división: registrar cómo se produjo cada resultado y evitar pasos manuales de manipulación de datos.

## Ejemplo trabajado paso a paso

Un manuscrito mínimo en Markdown cita cuatro obras; el archivo de bibliografía tiene cuatro entradas. A simple vista cuadra.

1. **Extrae las claves citadas** del texto: `hirsch2005`, `hicks2015`, `waltman2016`, `seglen1997`.
2. **Extrae las claves definidas** en el `.bib`: `hirsch2005`, `hicks2015`, `seglen97`, `newman2001`.
3. **Compara los conjuntos** con un script de biblioteca estándar (ejecutado para esta clase):

```python
import re

texto = """El índice h fue propuesto por [@hirsch2005]. Su uso tiene límites
[@hicks2015; @waltman2016] y el factor de impacto también [@seglen1997]."""
bib = """@article{hirsch2005, doi = {10.1073/pnas.0507655102}}
@article{hicks2015, doi = {10.1038/520429a}}
@article{seglen97, doi = {10.1136/bmj.314.7079.497}}
@article{newman2001, doi = {10.1073/pnas.98.2.404}}"""

citadas = set(re.findall(r"@([\w:-]+)", texto))
definidas = set(re.findall(r"@\w+\{([^,]+),", bib))
print("citadas sin entrada:", sorted(citadas - definidas))
print("entradas sin citar:", sorted(definidas - citadas))
```

4. **Lee la salida:** `citadas sin entrada: ['seglen1997', 'waltman2016']` y `entradas sin citar: ['newman2001', 'seglen97']`.
5. **Diagnostica cada caso por separado.** `seglen97` y `seglen1997` son la misma obra con clave inconsistente: se unifica. `waltman2016` falta de verdad: hay que buscarla, verificarla y añadirla. `newman2001` sobra: se elimina o se descubre qué frase debía citarla. Contar entradas (4 y 4) habría ocultado los tres problemas.
6. **Verifica metadatos** de las entradas que quedan resolviendo cada DOI y cotejando título y autores.
7. **Compila en limpio** y revisa el PDF página por página: signos `?` donde debía ir un número, tablas cortadas, figuras fuera de sitio.
8. **Registra** fecha, versión de las herramientas, comando usado y qué verificaste a mano.

El script es deliberadamente simple: confundiría una dirección de correo con una cita, por ejemplo. Sirve para enseñar el control, no para reemplazar un procesador de citas.

## Qué sostiene la evidencia y qué no

Hay evidencia directa de que los modelos de lenguaje pueden producir referencias inexistentes o con datos erróneos (Walters y Wilder, 2023); las tasas concretas dependen del modelo, la versión, la fecha y la tarea, por lo que no conviene trasladarlas a la herramienta que uses hoy. También hay un consenso amplio en la comunidad de computación científica sobre registrar el proceso que produce cada resultado (Sandve et al., 2013).

No hay base para declarar un formato superior en general. Tampoco un documento que compila es un documento correcto, ni una bibliografía sin errores de sintaxis es una bibliografía honesta. Los controles de esta clase reducen errores mecánicos; el error de atribución, que es el más dañino, sigue requiriendo lectura.

## Ejercicio guiado

Edita plantilla de artículo y completa tres citas existentes verificadas; usa el catálogo de formatos incluido y compila LaTeX cuando tengas entorno instalado.

## Laboratorio aplicado

Verifica que las citas del texto correspondan a bibliografía, referencias cruzadas y figuras; convierte a PDF y revisa visualmente.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Un DOI con apariencia válida basta para citar?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B23C02.md).

## Producto de evaluación

Manuscrito en fuente editable y exportación.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Para cada archivo, di si es fuente canónica o derivado en un proyecto que escribe en Markdown y genera todo con un comando: `paper.md`, `paper.pdf`, `refs.bib`, `paper-para-revision.docx`, `figura1.png` producida por `plot.py`.

<details><summary>Solución</summary>

Fuentes: `paper.md`, `refs.bib` y también `plot.py` junto con los datos que lee. Derivados: `paper.pdf`, `paper-para-revision.docx` y `figura1.png`. El caso instructivo es la figura: parece un insumo del manuscrito, pero si la editas a mano el cambio se pierde al volver a ejecutar el script.

</details>

**Intermedio.** Una entrada (ficticia) dice: autora «García, M.», año 2021, título «Sleep and recall in medical students». El DOI resuelve a un artículo real de 2021 cuyo título es «Sleep quality and burnout in medical residents» y cuyos autores no incluyen a ninguna García. ¿Qué acto de verificación falló y qué haces?

<details><summary>Solución</summary>

Pasó la resolución y falló el cotejo de metadatos. No se «corrige» la entrada copiando los datos del DOI, porque eso citaría una obra que nadie eligió. Vuelves a la afirmación del texto, buscas si existe una fuente que la sostenga, la lees y la citas; si no aparece, eliminas la afirmación o la marcas como sin fuente. Además, revisas el resto de entradas del mismo origen, porque el error sugiere un proceso defectuoso y no un caso aislado.

</details>

**Avanzado.** Diseña el flujo para las tres coautoras del caso de apertura, incluyendo qué ocurre cuando la clínica cambia una cifra de la tabla 2 con control de cambios en Word.

<details><summary>Solución</summary>

Fuente canónica en Markdown o LaTeX dentro del repositorio; la tabla 2 la genera el código. Se exporta un DOCX etiquetado con fecha y versión para revisión. Los cambios de redacción de la clínica se incorporan a mano en la fuente y se le devuelve una nueva exportación. Un cambio de cifra no se incorpora como texto: abre una incidencia. Se comprueba si el error está en los datos, en el código o en la lectura de la clínica; si está en datos o código, se corrige allí y se regenera. La respuesta queda registrada. Así nunca existe una cifra en el manuscrito que el análisis no produzca.

</details>

## Errores frecuentes

- **Mantener dos fuentes «sincronizadas a mano».** Divergen en cuanto alguien tiene prisa, y después nadie sabe cuál contiene la corrección válida.
- **Dar por verificado lo que resuelve.** Que un enlace abra solo prueba que hay algo al otro lado.
- **Contar entradas en lugar de comparar claves.** Dos errores de signo opuesto dejan el total intacto, como en el ejemplo trabajado.
- **No mirar el PDF final.** Una compilación sin errores puede producir una tabla fuera del margen o un símbolo sustituido.
- **Aceptar metadatos completados por IA.** Volumen, páginas y DOI son exactamente los campos donde una invención plausible es difícil de ver.
- **Subir material con datos sensibles en comentarios o historial.** Un DOCX con control de cambios puede contener texto eliminado y nombres; revisa el archivo antes de compartirlo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Fuente canónica | Varias versiones compiten | Una fuente, derivados identificados | Comando documentado que regenera todo |
| Citas | Claves rotas o huérfanas | Correspondencia completa | Control automatizado y repetible |
| Verificación | Solo formato | DOI resuelto y metadatos cotejados | Además, pasaje leído y localizado |
| Referencias cruzadas | Numeración manual | Etiquetas que se calculan | PDF revisado página por página con registro |
| Entrega | Solo PDF | Fuente editable y exportación | Compila en una copia limpia por otra persona |

## Fuentes de apoyo

- Sandve, G. K., Nekrutenko, A., Taylor, J., y Hovig, E. (2013). *Ten Simple Rules for Reproducible Computational Research*. PLoS Computational Biology. [DOI](https://doi.org/10.1371/journal.pcbi.1003285) — Sostiene la separación entre fuente, proceso y derivados; lee las reglas sobre registrar y automatizar.
- Walters, W. H., y Wilder, E. I. (2023). *Fabrication and errors in the bibliographic citations generated by ChatGPT*. Scientific Reports. [DOI](https://doi.org/10.1038/s41598-023-41032-5) — Sostiene la verificación en tres actos; lee la distinción entre citas fabricadas y citas reales con errores.
- MacFarlane, J.. *Pandoc User’s Guide*. [Sitio oficial](https://pandoc.org/MANUAL.html) — Documentación del conversor entre Markdown, LaTeX y DOCX; lee la sección de citas.

## Para seguir

- [B23C01 — Arquitectura del manuscrito e IMRaD](B23C01-arquitectura-del-manuscrito-e-imrad.md): la estructura argumental que este flujo transporta.
- [B23C05 — Preparar un envío editorial](B23C05-preparar-un-envio-editorial.md): qué se congela y se envía.
- [B22C01 — ORCID, DOI y afiliación](../22-identidad-reputacion-y-trayectoria-cientifica/B22C01-orcid-doi-y-afiliacion.md): qué identifica un DOI y qué no.
- [Solución orientativa de esta clase](../../solutions/B23C02.md): ábrela solo después de tu intento.

## Lecturas y fuentes de partida

- [Zenodo, Digital Object Identifier](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/). Consulta la sección aplicable y registra su vigencia.
- [ORCID, What is an ORCID iD?](https://support.orcid.org/hc/en-us/articles/360006897334-What-is-an-ORCID-iD-and-how-do-I-use-it). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B23C01 · Arquitectura del manuscrito e IMRaD](B23C01-arquitectura-del-manuscrito-e-imrad.md) | [Bloque 23](README.md) · [Índice](../INDEX.md) | [B23C03 · Revisión editorial, defensa y respuesta a pares →](B23C03-revision-editorial-defensa-y-respuesta-a-pares.md) |
<!-- /nav -->
