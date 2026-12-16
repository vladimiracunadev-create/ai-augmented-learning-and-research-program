<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B20C02 · Papers empíricos, teóricos y de revisión](B20C02-papers-empiricos-teoricos-y-de-revision.md) | [Bloque 20](README.md) · [Índice](../INDEX.md) | [B20C04 · Revisión sistemática paso a paso →](B20C04-revision-sistematica-paso-a-paso.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B20C03 — Preprints, informes, datos y software

Bloque: Tipología de artículos, tesis y publicaciones. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Elegir productos científicos complementarios. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Preprint: manuscrito difundido antes de revisión formal; working paper: trabajo en progreso; white paper: propuesta técnica o estratégica; data/software paper: describe artefactos científicos reutilizables.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un estudio computacional puede tener preprint, dataset autorizado, software versionado, informe técnico y artículo arbitrado relacionados por identificadores.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Manifiesto de producción: de 4.800 preguntas a 3.504 liberables y los objetos que se publican](../../assets/diagramas/clases/B20C03.svg)

## Caso de apertura

Un grupo de tres personas (caso ficticio) construyó un corpus de 4.800 preguntas de estudiantes a un tutor con IA, etiquetadas por tipo de error, y un script que detecta respuestas que entregan la solución completa cuando debían dar una pista. Un congreso cierra en cinco semanas y una de ellas propone: «metemos todo en un PDF de doce páginas, lo subimos a un servidor de preprints y ya tenemos la publicación».

Pero las preguntas contienen algún teléfono, un convenio prohíbe redistribuir textos y quien quiera reutilizar el detector no necesita doce páginas, sino código ejecutable. La pregunta deja de ser «¿dónde lo publicamos?» y pasa a ser **cuántos objetos distintos hay aquí, quién necesita cada uno y cuáles se pueden liberar**.

## Conceptos clave en detalle

**1. Preprint.** Manuscrito científico difundido públicamente antes, o al margen, de una evaluación editorial por pares. *Definición operacional:* tiene versión, fecha y una declaración de estado que un lector puede comprobar. *Contraejemplo:* la versión final maquetada por una revista, subida después a una web personal, no es un preprint aunque esté en un PDF de acceso libre.

**2. Data paper.** Artículo cuyo objeto es describir un conjunto de datos para que otros puedan evaluarlo y reutilizarlo. *Definición operacional:* informa procedencia, proceso de recolección, variables, controles de calidad, condiciones de acceso y usos no recomendados. *Contraejemplo:* un archivo CSV en una carpeta compartida, por muy citado que sea, no es un data paper.

**3. Software paper.** Artículo breve que describe un software de investigación y su utilidad, enlazado a una versión identificable del código. *Definición operacional:* un tercero puede instalar la versión citada y reproducir un ejemplo mínimo. *Contraejemplo:* un enlace a la rama principal de un repositorio apunta a algo que será distinto el mes que viene.

**4. Manifiesto de producción.** Inventario que relaciona todos los objetos de un trabajo. *Definición operacional:* por cada objeto registra tipo, versión, ubicación, licencia, identificador real o «pendiente», estado de revisión y relación con los demás. *Contraejemplo:* una lista de enlaces sin versiones ni relaciones no permite saber qué datos produjeron qué figura.

## Desarrollo

### Un trabajo, varios objetos

La unidad de publicación y la unidad de trabajo no coinciden. Separarlas permite que cada objeto tenga su propio calendario, su propia licencia y su propia forma de fallar.


Dataset, software, resultados, preprint y artículo forman una cadena, y las relaciones entre ellos son la parte que más se pierde. Si dentro de dos años alguien encuentra un error en el dataset v1.2, necesita saber qué resultados quedan afectados.

### Qué garantiza cada estado

Conviene separar cuatro propiedades que suelen llegar mezcladas en la conversación: **estar accesible**, **estar identificado**, **estar preservado** y **estar evaluado**. Un repositorio de código público da accesibilidad, pero no promete permanencia. Un depósito con identificador persistente da identificación y, según la política del servicio, preservación. Antes de describir un objeto, pregúntate qué operación produjo cada propiedad y cuál no se ha realizado todavía. Al describir un objeto, escribe qué propiedades tiene y quién las otorgó.

### Datos: FAIR no significa abiertos

Wilkinson y colaboradores formularon en 2016 los principios FAIR: que los datos sean localizables, accesibles, interoperables y reutilizables. «Accesible» admite acceso controlado: un dataset con información personal puede tener metadatos públicos, identificador y un procedimiento documentado de solicitud, con los registros cerrados. Esta distinción resuelve muchos falsos dilemas entre publicar todo y no publicar nada. Antes de elegir, revisa consentimiento, convenios, normativa de protección de datos aplicable y riesgo de reidentificación; quitar la columna de nombres no anonimiza un texto libre.

### Software: citar una versión

Smith, Katz y Niemeyer, junto al grupo de trabajo de FORCE11, propusieron en 2016 principios de citación de software, entre ellos el crédito, la identificación única, la persistencia, la accesibilidad y la especificidad de versión. En la práctica, el mínimo para un proyecto pequeño es: una etiqueta o release, un archivo de licencia, dependencias fijadas, un ejemplo ejecutable y un depósito de esa versión en un servicio que asigne identificador persistente. Ojo con el código generado con ayuda de IA: antes de licenciarlo, revisa que entiendes qué hace y que no incorpora fragmentos con condiciones incompatibles.

## Ejemplo trabajado paso a paso

Construimos el manifiesto del grupo del caso. Todo es sintético.

1. **Enumerar objetos.** Corpus crudo (4.800 preguntas), corpus liberable, detector, informe de evaluación, manuscrito.
2. **Aplicar permisos.** De los tres colegios, uno no permite redistribuir textos y aportó 1.150 preguntas. Liberables en principio: 4.800 − 1.150 = 3.650, es decir, 76,0 %.
3. **Aplicar revisión de datos personales.** La revisión manual marca 146 de esas 3.650 para retirar. Quedan 3.504, el 73,0 % del corpus original.
4. **Comprobar qué resultados se pueden reproducir.** El 91 % de acierto informado se calculó sobre 4.800. Hay que recalcularlo sobre 3.504 e informar ambas cifras, rotulando cuál puede verificar un tercero.
5. **Asignar tipo, versión y estado.**

| Objeto | Tipo | Versión | Acceso | Identificador | Evaluación | Bloqueo |
|---|---|---|---|---|---|---|
| Corpus crudo | Dataset | 1.0 | Cerrado | No se asigna | Ninguna | Convenio |
| Corpus liberable | Dataset | 1.0 | Público previsto | Pendiente | Revisión interna | Segunda lectura de datos personales |
| Detector | Software | 0.3.1 | Público previsto | Pendiente | Pruebas propias | Licencia |
| Evaluación | Informe técnico | 2 | Público previsto | Pendiente | Ninguna externa | Recalcular sobre 3.504 |
| Manuscrito | Preprint | 1 | Público previsto | Pendiente | No arbitrado | Política del congreso |

6. **Escribir relaciones.** «Detector 0.3.1 evaluado sobre corpus liberable 1.0; resultados en informe 2; manuscrito 1 cita los tres».
7. **Ordenar la salida.** Resolver convenio y datos personales, etiquetar el software, depositar, obtener identificadores reales, insertarlos en el manuscrito y solo entonces difundir.
8. **Decidir sobre las cinco semanas.** Llegan con preprint, software e informe; el data paper queda para después. El calendario recorta productos, no comprobaciones.

## Qué sostiene la evidencia y qué no

**Se sostiene:** que existen principios publicados y ampliamente citados para la gestión de datos (FAIR) y para la citación de software, y que los servicios de depósito permiten asignar identificadores persistentes a objetos que no son artículos.

**Se sostiene con matices:** que compartir datos y código facilita la verificación. La facilita cuando están documentados y son ejecutables; un depósito incompleto puede aparentar apertura sin permitir reproducir nada.

**No se sostiene:** que la existencia de un identificador o de un depósito diga algo sobre la calidad del contenido, ni que un número mayor de productos derivados de un mismo trabajo implique más contribución.

**Queda abierto:** cómo repartir crédito entre quien recolecta datos, quien escribe el software y quien redacta el artículo, sobre todo en evaluaciones de carrera que siguen contando principalmente artículos.

## Ejercicio guiado

Selecciona siete tipos del catálogo y define audiencia, pregunta, estructura, evidencia y destino posible.

## Laboratorio aplicado

Genera manifiesto de un trabajo con manuscrito, datos, código, licencia, README, informe, declaración IA e identificadores reales o pendientes.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Un DOI o preprint convierte automáticamente un informe en artículo arbitrado?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B20C03.md).

## Producto de evaluación

Manifiesto de producción científica.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Indica qué producto describe mejor cada necesidad: (a) una municipalidad quiere saber qué propone un equipo para digitalizar sus bibliotecas; (b) otra investigadora quiere reutilizar una encuesta de 900 respuestas; (c) un equipo quiere comentarios sobre un análisis que todavía puede cambiar.

<details><summary>Solución</summary>

(a) White paper: propuesta dirigida a una decisión, con autoría e intereses declarados. (b) Dataset depositado y, si el trabajo de documentación lo justifica, un data paper; antes hay que comprobar que el consentimiento cubre la reutilización. (c) Working paper, con invitación explícita a comentar y número de versión.

</details>

**Ejercicio 2 (intermedio).** Un README dice: «Los resultados del artículo se obtuvieron con este repositorio». El repositorio tiene 214 commits posteriores a la fecha del artículo, ninguna etiqueta y dependencias sin versión. Escribe el plan mínimo para que la frase vuelva a ser verificable.

<details><summary>Solución</summary>

(1) Localizar el commit con el que se generaron los resultados, por registros o fechas, y comprobarlo reproduciendo al menos una tabla. (2) Etiquetar ese commit. (3) Fijar dependencias en un archivo de bloqueo que funcione con él. (4) Depositar esa versión y obtener un identificador real. (5) Cambiar la frase por «obtenidos con la versión X» e informar lo que no pudo reproducirse. Si no es posible localizar el commit, la respuesta honesta es decirlo; etiquetar la versión actual como si fuera la original sería fabricar procedencia.

</details>

**Ejercicio 3 (avanzado).** Has depositado dataset v1.0, software v1.0 y preprint v1. Descubres que en el 6 % de las filas la etiqueta está invertida. Diseña la secuencia de acciones sobre los tres objetos.

<details><summary>Solución</summary>

(1) Recalcular con las etiquetas corregidas y ver qué conclusiones cambian. (2) Publicar dataset v1.1 con nota de cambios, sin sustituir v1.0. (3) No inventar versión del software si el código no cambió; sí registrar con qué dataset se evalúa. (4) Publicar preprint v2 con tablas nuevas y descripción del error. (5) Actualizar el manifiesto y avisar a quienes reutilizaron los datos y a la edición, si está en evaluación.

</details>

## Errores frecuentes

- **Tratar el PDF como el trabajo completo.** El texto es la parte más visible y a menudo la menos reutilizable. Empieza por el inventario de objetos.
- **Inventar o anticipar identificadores.** Escribir un DOI «que será ese» genera enlaces rotos o falsos. Usa «pendiente» hasta que exista y resuelva.
- **Creer que seudonimizar es anonimizar.** Cambiar nombres por códigos deja intactos los detalles que identifican en texto libre. Revisa registro por registro o mantén el acceso cerrado.
- **Sobrescribir versiones publicadas.** Parece más limpio y rompe la trazabilidad de todos los que citaron la anterior.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Inventario | Solo el manuscrito | Manuscrito, datos, código e informe | Incluye relaciones entre versiones |
| Permisos | Se suponen | Licencia y restricciones por objeto | Plan de acceso controlado con procedimiento |
| Identificadores | Inventados o ausentes | Reales o marcados como pendientes | Comprobados con fecha de resolución |
| Estado de evaluación | Ambiguo | Declarado por objeto | Indica quién evaluó, qué y con qué límites |
| Corrección futura | No prevista | Regla de versionado | Simulacro de corrección con impacto rastreado |

## Fuentes de apoyo

- Wilkinson et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. [doi:10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18) — Principios para datos; lee la formulación de «accesible».
- Smith, Katz, Niemeyer y FORCE11 Software Citation Working Group (2016). *Software citation principles*. PeerJ Computer Science. [doi:10.7717/peerj-cs.86](https://doi.org/10.7717/peerj-cs.86) — Por qué se cita una versión concreta del software.
- Gebru et al. (2021). *Datasheets for datasets*. Communications of the ACM. [doi:10.1145/3458723](https://doi.org/10.1145/3458723) — Preguntas para documentar un dataset; útil para el manifiesto.
- Kratz y Strasser (2014). *Data publication consensus and controversies*. F1000Research. [doi:10.12688/f1000research.3979.3](https://doi.org/10.12688/f1000research.3979.3) — Qué significa publicar datos y qué se discute, incluidos los data papers.
- arXiv. *Endorsement*. [Página oficial](https://info.arxiv.org/help/endorsement.html) — Cuándo se necesita aval para enviar y qué significa ese aval.
- Zenodo. *Reserve a DOI*. [Página oficial](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/) — Cómo se obtiene un DOI para datos, código o documentos antes de publicar el depósito.
- OSF. *Preprint moderation policies*. [Página oficial](https://help.osf.io/article/691-preprint-moderation-policies) — Qué revisa un servidor de preprints antes de hacer público un manuscrito.

## Para seguir

- [B21C01 — Preprint servers y requisitos](../21-ecosistema-mundial-de-publicacion-cientifica/B21C01-preprint-servers-y-requisitos.md): condiciones concretas para difundir el manuscrito.
- [B21C03 — Archivos, buscadores e infraestructura](../21-ecosistema-mundial-de-publicacion-cientifica/B21C03-archivos-buscadores-e-infraestructura.md): dónde se deposita cada objeto y cómo se encuentra.
- [B11C02 — Replicación y artefactos abiertos](../11-publicacion-cientifica/B11C02-replicacion-y-artefactos-abiertos.md): preparación de paquetes reproducibles.
- [B29C02 — Licencias, derechos, privacidad y permisos](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C02-licencias-derechos-privacidad-y-permisos.md): profundiza en los bloqueos del manifiesto.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B20C02 · Papers empíricos, teóricos y de revisión](B20C02-papers-empiricos-teoricos-y-de-revision.md) | [Bloque 20](README.md) · [Índice](../INDEX.md) | [B20C04 · Revisión sistemática paso a paso →](B20C04-revision-sistematica-paso-a-paso.md) |
<!-- /nav -->
