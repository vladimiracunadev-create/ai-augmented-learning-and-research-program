<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B27C01 · Protocolo, datos y análisis reproducible](B27C01-protocolo-datos-y-analisis-reproducible.md) | [Bloque 27](README.md) · [Índice](../INDEX.md) | [B27C03 · Empaquetado y depósito preparado →](B27C03-empaquetado-y-deposito-preparado.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B27C02 — Laboratorio de citas y fuentes verificables

Bloque: Laboratorio autónomo de producción científica. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Prevenir referencias inventadas y afirmaciones sin respaldo. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Afirmación: proposición a comprobar; fuente primaria: evidencia originaria; verificación: cotejo concreto de contenido, no solo URL existente.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un identificador puede apuntar a un artículo auténtico pero no apoyar la conclusión; la cita requiere correspondencia semántica y contextual.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Las tres preguntas para verificar una cita: existencia, identidad y apoyo, y qué parte puede automatizarse](../../assets/diagramas/clases/B27C02.svg)

## Caso de apertura

Revisas el borrador de un compañero (caso ficticio). El segundo párrafo dice: «Está demostrado que la tutoría con IA mejora la retención a largo plazo», seguido de una cita con autor, año, revista y DOI. El DOI resuelve. El artículo existe. Lo abres: es un estudio de dos semanas, con estudiantes de una sola asignatura, que midió satisfacción con la herramienta y no midió retención.

Faltan cuatro horas para que lo envíe a su tutora. Puedes dejar pasar la frase porque «la cita es real», borrarla y dejar un hueco en el argumento, o reescribirla para que diga lo que el artículo permite decir y abrir una búsqueda para lo demás. La dificultad es que este error no lo detecta ningún comprobador de enlaces: todos los campos son correctos y la afirmación es falsa respecto de su fuente. El trabajo de esta clase es montar un registro que obligue a hacer la comprobación que falta y que deje constancia de quién la hizo.

## Conceptos clave en detalle

**Afirmación atómica.** *Definición:* proposición que puede ser verdadera o falsa por sí sola. *Definición operacional:* si puedes imaginar que la mitad de la frase se sostenga y la otra no, hay que dividirla en dos filas. *Contraejemplo:* «la técnica es barata y mejora la retención» contiene una afirmación de costo y otra de efecto, con fuentes probablemente distintas.

**Localizador.** *Definición:* indicación del lugar de la fuente donde está el apoyo. *Definición operacional:* página, sección, tabla, figura o línea, con precisión suficiente para que un tercero lo encuentre en pocos minutos. *Contraejemplo:* el DOI de un libro de 400 páginas identifica el libro y no localiza nada.

**Fuente primaria.** *Definición:* documento que origina la evidencia o la norma de la que se habla. *Definición operacional:* para un resultado, el informe del estudio; para una política, el texto publicado por quien la dicta. *Contraejemplo:* una revisión que resume el estudio es secundaria respecto de su resultado, aunque sea primaria respecto de su propia síntesis.

**Referencia fabricada.** *Definición:* entrada bibliográfica que no corresponde a ningún documento existente, o que combina datos de documentos distintos. *Definición operacional:* la búsqueda por identificador y por título en índices independientes no devuelve un registro que coincida en título, autores y año. *Contraejemplo:* un artículo real citado con una errata en la página es un error bibliográfico, no una fabricación.

**Desajuste de apoyo.** *Definición:* la fuente existe y no sostiene la afirmación tal como está escrita. *Definición operacional:* al comparar población, variable, magnitud, periodo y fuerza del verbo, al menos uno excede lo que contiene la fuente. *Contraejemplo:* una paráfrasis más breve que conserva población, variable y alcance no es desajuste.

**Estado de verificación.** *Definición:* resultado declarado del cotejo. *Definición operacional:* en `claims.csv`, uno de `pending`, `verified` o `refuted`, con fuente, localizador y nota de revisión. *Contraejemplo:* marcar `verified` porque un modelo respondió que la cita es correcta: no hubo cotejo.

## Desarrollo

### Tres preguntas en orden

Verificar una cita son tres comprobaciones distintas, y conviene hacerlas de la más barata a la más cara.

```mermaid
flowchart TD
    A[Afirmación atómica] --> B{¿Existe la fuente?}
    B -->|No| R[Eliminar la referencia y revisar la afirmación]
    B -->|Sí| C{¿Es la fuente citada? título, autores, año}
    C -->|No| R
    C -->|Sí| D{¿Sostiene la frase? población, variable, magnitud, verbo}
    D -->|Sí| V[verified + localizador + nota]
    D -->|En parte| E[Reescribir la afirmación y volver a cotejar]
    D -->|La contradice| F[refuted]
    E --> D
```

Las dos primeras admiten ayuda automática: un registro de DOI puede consultarse y compararse. La tercera requiere leer.

### Por qué los modelos de lenguaje agravan el problema

Un modelo de lenguaje produce la secuencia plausible, y una referencia bibliográfica es un género muy predecible: apellidos, año, título con aspecto de título, revista del área. Walters y Wilder (2023) examinaron citas generadas por ChatGPT y documentaron tanto referencias inexistentes como errores en referencias reales; las proporciones dependen de la versión evaluada y no deben trasladarse a los modelos actuales. La implicación práctica no depende de la proporción: ninguna referencia sugerida por un modelo entra en el registro hasta haberla abierto.

### Qué hace y qué no hace `paper-audit`

La herramienta es deliberadamente modesta. Conviene conocer su alcance exacto, leído de `src/advanced_learning/papers.py`:

| Situación | ¿La señala `paper-audit`? |
|---|---|
| Cabecera distinta de la esperada | Sí, con error |
| ID vacío o repetido | Sí |
| Afirmación vacía | Sí |
| Estado fuera de los tres admitidos | Sí |
| Fila `pending` o `refuted` | Sí, como no verificada |
| `verified` sin fuente, localizador o nota | Sí |
| `verified` con un localizador inventado | No |
| Fuente inexistente escrita en la columna `source` | No |
| Fuente real que no sostiene la frase | No |

Las tres últimas filas son precisamente el caso de apertura. Por eso la salida incluye una advertencia y el campo se llama `complete_declared`: informa de completitud declarada.

### Calibrar el verbo

Buena parte de los desajustes se corrigen cambiando el verbo y añadiendo el alcance. «Demuestra que X mejora Y» exige un diseño capaz de sostener causalidad. «Encontró una asociación entre X e Y en 40 estudiantes de una asignatura» exige mucho menos y suele ser lo que la fuente dice. Una regla útil: escribe primero la nota de revisión, con población, medida y diseño, y redacta después la frase del manuscrito a partir de la nota.

### Refutadas y retractadas

Una fila `refuted` es información valiosa: evita que la misma afirmación reaparezca en el siguiente borrador. No la borres para conseguir una auditoría limpia; saca la afirmación del manuscrito y conserva la fila en el historial. Comprueba también el estado editorial de la fuente, porque un artículo puede haber recibido una corrección o una retractación después de publicarse, y anota la fecha en que lo miraste.

## Ejemplo trabajado paso a paso

Registro **sintético** de cuatro filas, ejecutado con la CLI del repositorio.

1. Escribe `work/claims.csv` con este contenido:

```text
id,claim,source,locator,status,reviewer_note
A1,El dataset tiene columna retention30,datasets/synthetic_learning.csv,cabecera,verified,Abierto y leido
A2,El dataset demuestra eficacia de la tutoria,datasets/synthetic_learning.csv,todo el archivo,refuted,Datos sinteticos
A3,El informe es descriptivo,cli.py,,verified,Leido
A3,El informe calcula medias,cli.py,funcion report,verified,Leido
```

2. Predice antes de ejecutar: deberían saltar la fila refutada, el localizador vacío y el ID repetido.
3. Ejecuta `python run.py paper-audit work/claims.csv`.
4. Lee la salida. Informa `"claims": 4`, `"complete_declared": false` y tres incidencias: línea 3, `Afirmación no verificada: refuted`; línea 4, `Falta fuente, localizador o nota de revisión`; línea 5, `ID ausente o duplicado`.
5. Observa la numeración: la cabecera es la línea 1, así que A1 está en la 2.
6. Corrige por causas. A2 sale del manuscrito y se archiva en un registro de refutadas. A la primera A3 se le añade el localizador `funcion report, clave warning`. La segunda pasa a ser `A4`.
7. Vuelve a ejecutar sobre las tres filas verificadas: la lista de incidencias queda vacía y `complete_declared` pasa a `true`.
8. Haz la prueba adversa: cambia el localizador de A1 por `pagina 999`. La auditoría sigue diciendo `true`. Has comprobado por ti mismo dónde termina la herramienta.
9. Cierra con muestreo humano: una segunda persona elige filas al azar, sigue cada localizador sin ayuda y anota cuántas encontró y cuántas sostienen la frase.

## Qué sostiene la evidencia y qué no

**Sostiene** que los modelos de lenguaje pueden generar referencias inexistentes o con datos erróneos, documentado empíricamente por Walters y Wilder (2023) entre otros trabajos. **Sostiene** que un registro estructurado hace visibles las omisiones: un campo vacío se ve, una comprobación olvidada en la cabeza no.

**No sostiene** que un DOI válido respalde nada. **No sostiene** que conectar un modelo a un buscador elimine el desajuste de apoyo: puede traer una fuente real y atribuirle lo que no dice. **No sostiene** que `complete_declared: true` mida calidad.

**Queda abierto** cuánto puede delegarse el tercer paso, el del apoyo semántico. Un modelo puede señalar candidatos a desajuste y ahorrar tiempo de priorización; usar su veredicto como estado `verified` trasladaría el problema que se quería resolver.

## Ejercicio guiado

Usa el CSV de afirmaciones, registra cinco fuentes con localizador y revisión humana, ejecuta paper-audit y resuelve estados pendientes.

## Laboratorio aplicado

Elimina una referencia o cambia estado a pendiente; comprueba que la auditoría advierte la falta. Verifica los documentos manualmente.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿El script puede verificar automáticamente la verdad de una cita?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B27C02.md).

## Producto de evaluación

Registro de fuentes y auditoría.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Divide en afirmaciones atómicas: «El método es gratuito, fue adoptado por varias universidades y reduce el abandono un tercio». Para cada una, indica qué tipo de fuente primaria buscarías.

<details><summary>Solución</summary>

(1) «El método es gratuito»: condiciones publicadas por quien lo distribuye, con fecha de consulta. (2) «Fue adoptado por varias universidades»: documentos de esas universidades; conviene nombrarlas, porque «varias» no es cotejable. (3) «Reduce el abandono un tercio»: informe del estudio, con diseño, población, definición de abandono y comparación. La tercera es la más exigente por el verbo causal y la magnitud. Si solo encuentras fuente para (1) y (2), la frase original no puede marcarse `verified`.

</details>

### Ejercicio 2 (intermedio)

Predice, sin ejecutar, qué incidencias devuelve `paper-audit` para estas dos filas y después compruébalo: `B1,Frase uno,Informe X,p. 4,verified,` y `B2,,Informe Y,p. 9,pending,por leer`.

<details><summary>Solución</summary>

B1 (línea 2) produce `Falta fuente, localizador o nota de revisión`, porque la nota está vacía. B2 (línea 3) produce dos incidencias: `Afirmación vacía` y `Afirmación no verificada: pending`. Total: tres incidencias y `complete_declared: false`. Si predijiste dos, revisa que una misma fila puede acumular varias.

</details>

### Ejercicio 3 (avanzado)

Resumen de fuente **ficticia**: «Encuesta a 60 docentes de secundaria de una región; el 70 % declaró ahorrar tiempo de preparación usando un asistente». Borrador que la cita: «La IA reduce en un 70 % el tiempo de trabajo docente». Identifica cada desajuste y reescribe.

<details><summary>Solución</summary>

Hay cuatro desajustes. Magnitud: 70 % es la proporción de docentes (42 de 60), no la reducción de tiempo. Variable: se midió una declaración, no tiempo. Alcance: tiempo de preparación, no tiempo de trabajo total. Población y causalidad: docentes de una región, sin comparación que permita el verbo «reduce». Reescritura: «En una encuesta a 60 docentes de secundaria de una región, 42 (70 %) declararon ahorrar tiempo de preparación al usar un asistente de IA; la encuesta no midió cuánto tiempo».

</details>

## Errores frecuentes

1. **Verificar que el enlace abre.** Comprueba existencia y deja sin tocar el apoyo, que es donde suele estar el daño.
2. **Citar desde el resumen.** El resumen omite población, exclusiones y límites que cambian lo que la frase puede decir.
3. **Citar lo que otro artículo dice que dice la fuente.** Hereda sus errores; abre la primaria o declara que citas de forma indirecta.
4. **Poner localizadores genéricos.** «Ver resultados» no permite a un tercero rehacer el cotejo.
5. **Pedir al mismo modelo que valide sus referencias.** La respuesta se genera con el mismo mecanismo que produjo la referencia dudosa.
6. **Borrar filas refutadas para limpiar la auditoría.** Se pierde la memoria de qué se descartó y por qué.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Atomización | Párrafos enteros en una fila | Una proposición por fila | Separa además magnitud y alcance |
| Localización | Solo DOI o URL | Página, sección o tabla | Un tercero lo encuentra sin ayuda |
| Cotejo de apoyo | «La fuente existe» | Compara población, variable y verbo | Reescribe la frase desde la nota de revisión |
| Uso de la herramienta | Lee `true` como verdad | Interpreta cada incidencia | Demuestra con un caso qué no detecta |
| Trazabilidad | Sin fecha ni revisor | Nota de revisión y fecha | Conserva refutadas y comprueba retractaciones |

## Fuentes de apoyo

- Walters, W. H. y Wilder, E. I. (2023). *Fabrication and errors in the bibliographic citations generated by ChatGPT*. Scientific Reports. [doi:10.1038/s41598-023-41032-5](https://doi.org/10.1038/s41598-023-41032-5) — Evidencia sobre referencias fabricadas; leer método y versiones evaluadas.
- Jergas, H. y Baethge, C. (2015). *Quotation accuracy in medical journal articles—a systematic review and meta-analysis*. PeerJ. [doi:10.7717/peerj.1364](https://doi.org/10.7717/peerj.1364) — Evidencia sobre desajuste de apoyo en citas escritas por personas; leer la clasificación de errores.

## Para seguir

- [B27C01 — Protocolo, datos y análisis reproducible](B27C01-protocolo-datos-y-analisis-reproducible.md): el expediente donde vive `claims.csv`.
- [B27C03 — Empaquetado y depósito preparado](B27C03-empaquetado-y-deposito-preparado.md): la auditoría de fuentes como una de las puertas antes de compartir.
- [B28C02 — Agentes revisores y adversariales](../28-agentes-de-investigacion-revision-y-publicacion/B28C02-agentes-revisores-y-adversariales.md): cómo priorizar los desajustes encontrados.

## Lecturas y fuentes de partida

- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.
- [UNESCO, Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B27C01 · Protocolo, datos y análisis reproducible](B27C01-protocolo-datos-y-analisis-reproducible.md) | [Bloque 27](README.md) · [Índice](../INDEX.md) | [B27C03 · Empaquetado y depósito preparado →](B27C03-empaquetado-y-deposito-preparado.md) |
<!-- /nav -->
