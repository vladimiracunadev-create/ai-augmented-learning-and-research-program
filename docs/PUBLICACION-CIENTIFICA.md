<!-- cabecera:inicio -->
<div align="center">

# 📰 Guía de publicación independiente

**AI-Augmented Learning and Research Program · 41 bloques · 195 clases · 732 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-195-7c5cff?style=flat-square)](../curriculum/INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[📋 Clases](../curriculum/INDEX.md) ·
[🧭 Rutas](RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](README.md) ·
[📚 Fuentes](FUENTES.md) ·
[❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

[← README principal](../README.md) · [Índice de clases](../curriculum/INDEX.md) · [Laboratorio de papers](LABORATORIO-PAPERS.md) · [Estándares de evidencia](ESTANDARES_DE_EVIDENCIA.md)

> **Aviso de vigencia.** Políticas editoriales, tarifas, requisitos de aval, indexación y reglas sobre uso de IA cambian con frecuencia y difieren por disciplina, editorial y jurisdicción. Este documento enseña a preguntar y a comprobar. Revisado en diciembre de 2026; antes de enviar nada, abre la página oficial del canal.

## Índice

- [Publicar explicado desde cero](#publicar-explicado-desde-cero)
- [Diferencias esenciales](#diferencias-esenciales)
- [Ecosistema](#ecosistema)
- [Costos, políticas y requisitos](#costos-políticas-y-requisitos)
- [Paso a paso](#paso-a-paso)
- [Secuencia de decisión antes de elegir un canal](#secuencia-de-decisión-antes-de-elegir-un-canal)
- [La vida de un manuscrito: versiones](#la-vida-de-un-manuscrito-versiones)
- [Qué garantiza cada canal](#qué-garantiza-cada-canal)
- [Primero el aporte, después el canal](#primero-el-aporte-después-el-canal)
- [Qué es la revisión por pares y qué no](#qué-es-la-revisión-por-pares-y-qué-no)
- [Acceso abierto, licencias y dinero](#acceso-abierto-licencias-y-dinero)
- [Evaluar un canal: semáforo](#evaluar-un-canal-semáforo)
- [Autoría, contribuciones y uso de IA](#autoría-contribuciones-y-uso-de-ia)
- [Matices por jurisdicción y disciplina](#matices-por-jurisdicción-y-disciplina)
- [Responder a revisores](#responder-a-revisores)
- [Caso trabajado de principio a fin](#caso-trabajado-de-principio-a-fin)
- [Después de publicar](#después-de-publicar)
- [Errores frecuentes](#errores-frecuentes)
- [Lista de control antes de enviar](#lista-de-control-antes-de-enviar)
- [Dónde seguir en el programa](#dónde-seguir-en-el-programa)
- [Fuentes verificadas](#fuentes-verificadas)

## Publicar explicado desde cero

Tienes un cuaderno con un resultado. Por ejemplo: comparaste dos formas de limpiar direcciones postales en un conjunto de datos abierto y una comete menos errores. Hoy eso lo sabes tú. **Publicar es convertirlo en algo que otra persona puede encontrar, leer, comprobar y citar.** Cada uno de esos cuatro verbos pide una cosa distinta:

| Verbo | Qué hace falta | Quién lo resuelve | Cómo falla |
|---|---|---|---|
| Encontrar | Título preciso, metadatos, identificador estable | Tú y el canal | Está en línea pero nadie llega |
| Leer | Un texto que un extraño entienda sin llamarte | Tú | Solo lo entiende quien ya sabía |
| Comprobar | Datos, código o procedimiento suficiente | Tú, con los permisos que tengas | Hay que creerte |
| Citar | Una versión fija, con autores y fecha | El canal | El enlace cambia o desaparece |

De aquí salen tres ideas que ordenan el resto del documento:

1. **Difundir, archivar y arbitrar son servicios distintos.** Un servidor de preprints difunde, un repositorio archiva, una revista organiza un arbitraje. Algunos canales combinan varios; ninguno da los tres por el solo hecho de tener DOI.
2. **La revisión por pares es un filtro, no un certificado de verdad.** Hay artículos arbitrados equivocados y preprints excelentes.
3. **El envío es la última etapa, no la primera.** La mayor parte de lo que decide si un trabajo resiste (pregunta, diseño, permisos, datos) ocurrió antes de abrir ningún formulario.


## Diferencias esenciales
- Preprint: difusión previa a revisión formal por pares; moderación es distinta del arbitraje.
- Postprint: manuscrito aceptado tras revisión, sujeto a derechos de depósito.
- Versión editorial de registro: publicación final de la revista o actas.
- DOI: identificador persistente, no acreditación ni aval.
- ORCID: identificador de investigador/contribuidor, no grado.
- Tesis: documento sometido a reglas institucionales; un manuscrito autónomo puede tener estructura de tesis sin ser una tesis aprobada.

## Ecosistema

| Recurso | Categoría | Uso | URL |
|---|---|---|---|
| arXiv | Preprints | Física, matemáticas, computación e IA; aval para envíos según política | https://arxiv.org/ |
| bioRxiv | Preprints | Biología | https://www.biorxiv.org/ |
| medRxiv | Preprints | Salud; requisitos propios de ética y elegibilidad | https://www.medrxiv.org/ |
| SSRN | Working papers | Ciencias sociales, derecho, economía y otras | https://www.ssrn.com/ |
| SocArXiv | Preprints | Ciencias sociales, moderación comunitaria | https://osf.io/preprints/socarxiv |
| EdArXiv | Preprints | Educación | https://osf.io/preprints/edarxiv |
| MetaArXiv | Preprints | Metaciencia | https://osf.io/preprints/metaarxiv |
| OSF | Gestión y preprints | Proyectos, protocolos, materiales y comunidades | https://osf.io/ |
| Zenodo | Repositorio | Datos, código y documentos con DOI | https://zenodo.org/ |
| HAL | Archivo abierto | Trabajos multidisciplinares, condiciones de depósito | https://hal.science/ |
| SciELO | Red de revistas | Descubrimiento y acceso a publicaciones | https://scielo.org/ |
| GitHub | Repositorio de código | Versionar código y evidencia, no arbitraje científico | https://github.com/ |
| Google Scholar | Buscador | Localizar literatura | https://scholar.google.com/ |
| Semantic Scholar | Buscador | Descubrir y conectar literatura | https://www.semanticscholar.org/ |
| OpenAlex | Índice de metadatos | Bibliometría y descubrimiento | https://openalex.org/ |
| Crossref | Infraestructura | Metadatos e identificadores | https://www.crossref.org/ |
| ORCID | Identidad | Relacionar aportes a una persona | https://orcid.org/ |
| Zotero | Biblioteca | Gestionar bibliografía | https://www.zotero.org/ |
| DOAJ | Directorio | Explorar revistas de acceso abierto | https://doaj.org/ |

En arXiv consulta https://info.arxiv.org/help/endorsement.html y reglas de envío; no equivale a revisión por pares. OSF dispone de políticas de moderación y restricción de contenido íntegra o mayoritariamente generado por IA (https://help.osf.io/article/691-preprint-moderation-policies). Zenodo explica asignación de DOI en https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/. ORCID no requiere afiliación institucional.

## Costos, políticas y requisitos
Los costos no son un requisito universal ni prueba de calidad. Antes de decidir, verifica:
- Canal correcto, categoría temática, requisitos de afiliación o aval, formato, longitud, archivos, idioma.
- Revisión, moderación, presentación, publicación, cargos APC, exenciones, impuestos y financiación.
- Política de asistencia IA, originalidad, preprints previos, derechos, licencia, versión depositable y datos.
- Comité/editorial real, evaluación transparente, indexación verificable y canales de corrección.
- Autores reales con aprobación y aportes documentados; no pagues por aval o aceptación garantizada.

Registra información en la plantilla de selección de destino. Las tarifas y políticas cambian: no se ofrecen valores vigentes no comprobados. El presupuesto CLI calcula costos a partir de insumos definidos por el usuario.

## Paso a paso
1. Identifica pregunta, antecedentes, diseño y autorización.
2. Registra protocolo, recoge únicamente datos permitidos, ejecuta pruebas, reporta nulos y límites.
3. Redacta según plantilla, contrasta citas y declara asistencia IA.
4. Pide revisión humana, documenta objeciones y corrige.
5. Elige canal oficial y verifica políticas actuales.
6. Prepara artefactos, licencias, metadatos y versión.
7. Autoriza envío tú mismo. El software no sube ni publica.
8. Tras revisión, responde a comentarios, registra versiones y enlaza identificadores reales.

## Secuencia de decisión antes de elegir un canal

```mermaid
flowchart TD
    A[Tengo un resultado] --> B{¿Puedo compartir datos y texto?}
    B -->|No sé| C[Resolver permisos, coautoría y confidencialidad]
    C --> B
    B -->|Sí| D{¿Qué tipo de aporte es?}
    D --> E[Elegir tipo de documento]
    E --> F{¿El canal admite preprint previo?}
    F -->|Comprobar política vigente| G[Verificar revisión, costos, licencia e indexación]
    G --> H{¿Señales de canal depredador?}
    H -->|Sí| I[Descartar]
    H -->|No| J[Revisión humana independiente del manuscrito]
    J --> K[Preparar el envío]
```

Clases por paso: tipo de documento en el [bloque 20](../curriculum/20-tipologia-de-articulos-tesis-y-publicaciones/README.md), canales en el [bloque 21](../curriculum/21-ecosistema-mundial-de-publicacion-cientifica/README.md), canales depredadores en [B21C04](../curriculum/21-ecosistema-mundial-de-publicacion-cientifica/B21C04-revistas-y-congresos-depredadores.md) y envío en [B23C05](../curriculum/23-ingenieria-de-papers-asistida-por-ia/B23C05-preparar-un-envio-editorial.md).

## La vida de un manuscrito: versiones

Un mismo trabajo existe en varios estados, y confundirlos produce citas erróneas y problemas de derechos.

![Línea de cinco versiones de un manuscrito: borrador, preprint, enviado, postprint y versión de registro, con las correcciones o retractaciones posteriores](../assets/diagramas/docs/publicacion-cientifica-versiones.svg)

| Versión | ¿Pasó arbitraje? | ¿Quién suele controlar su difusión? | Cómo citarla | Pregunta antes de compartirla |
|---|---|---|---|---|
| Borrador | No | Los autores | Normalmente no se cita | ¿Están de acuerdo todos los autores? |
| Preprint | No | Los autores, bajo la licencia elegida | Como preprint, con servidor, identificador y versión | ¿La revista a la que pienso enviar admite preprint previo? |
| Manuscrito enviado | En curso | Los autores, con restricciones posibles | Como manuscrito en evaluación, si procede | ¿La evaluación es ciega y me identifico al publicarlo? |
| Postprint (aceptado) | Sí | Depende del acuerdo firmado | Con referencia a la versión de registro | ¿Puedo depositarla y con qué embargo? |
| Versión de registro | Sí | Editorial o sociedad, o los autores bajo licencia abierta | Referencia completa con DOI | ¿Hay correcciones o una retractación asociada? |

Para la penúltima pregunta existe un punto de partida: [Open policy finder](https://openpolicyfinder.jisc.ac.uk/), de Jisc, reúne políticas editoriales de depósito. Confirma siempre contra el contrato o la página de la revista.

## Qué garantiza cada canal

![Comparación de servidor de preprints, repositorio, revista arbitrada y congreso con comité, con lo que entrega cada uno y su límite principal](../assets/diagramas/docs/publicacion-cientifica-canales.svg)

| Pregunta | Sitio personal o blog | Servidor de preprints | Repositorio general | Revista arbitrada | Congreso con comité |
|---|---|---|---|---|---|
| ¿Alguien mira antes de publicar? | No | Moderación básica, según servidor | Controles mínimos o ninguno | Editor y, normalmente, revisores externos | Comité de programa |
| ¿Plazo habitual? | Inmediato | Corto | Inmediato o corto | De semanas a más de un año | Atado al calendario |
| ¿Identificador persistente? | No por defecto | A menudo | A menudo DOI | DOI, por lo general | Depende de las actas |
| ¿Sirve para datos y código? | Mal | Limitado | Sí | Como material suplementario | Según el congreso |
| ¿Puede costar dinero? | Alojamiento | Muchas veces no al autor | Muchas veces no dentro de ciertos límites | Puede haber APC u otros cargos | Inscripción y viaje |
| Error típico | Creer que ya está publicado científicamente | Presentarlo como arbitrado | Confundir DOI con aval | Elegir por prestigio y no por alcance | No averiguar si quedan actas |

## Primero el aporte, después el canal

La pregunta «¿dónde publico?» no tiene respuesta antes de contestar «¿qué tengo?». Usa esta correspondencia:

| Lo que tienes | Tipo de documento razonable | Lo mínimo para que se sostenga | Clase |
|---|---|---|---|
| Un resultado con datos propios | Artículo empírico | Diseño descrito, análisis rehacible, límites | [B20C02](../curriculum/20-tipologia-de-articulos-tesis-y-publicaciones/B20C02-papers-empiricos-teoricos-y-de-revision.md) |
| Una lectura ordenada de un campo | Revisión, sistemática o no | Estrategia de búsqueda y criterios declarados | [B20C04](../curriculum/20-tipologia-de-articulos-tesis-y-publicaciones/B20C04-revision-sistematica-paso-a-paso.md) |
| Varios estudios comparables | Metanálisis | Criterios de inclusión, extracción y heterogeneidad | [B20C05](../curriculum/20-tipologia-de-articulos-tesis-y-publicaciones/B20C05-metanalisis.md) |
| Un plan, todavía sin datos | Protocolo o Registered Report | Hipótesis y análisis fijados antes de mirar resultados | [B20C06](../curriculum/20-tipologia-de-articulos-tesis-y-publicaciones/B20C06-protocolos-y-registered-reports.md) |
| Un conjunto de datos o un programa | Artículo de datos, de software o depósito citable | Documentación, licencia, ejemplo de uso | [B20C03](../curriculum/20-tipologia-de-articulos-tesis-y-publicaciones/B20C03-preprints-informes-datos-y-software.md) |
| Un efecto que no apareció | Informe de resultado nulo o réplica | Potencia o precisión declaradas; no vender ausencia de evidencia como evidencia de ausencia | [B11C05](../curriculum/11-publicacion-cientifica/B11C05-resultados-nulos-y-negativos.md) |

## Qué es la revisión por pares y qué no

En su forma más común, un editor recibe el manuscrito, decide si merece evaluación, invita a personas que conocen el tema, recoge sus informes y decide: rechazar, pedir cambios o aceptar. Hay variantes según quién conoce la identidad de quién (simple ciego, doble ciego, abierta) y según cuándo ocurre (antes o después de hacer público el texto).

```mermaid
sequenceDiagram
    participant A as Autora
    participant E as Editor
    participant R as Revisores
    A->>E: Envía manuscrito y declaraciones
    E-->>A: Rechazo sin revisión (posible)
    E->>R: Invita a evaluar
    R->>E: Informes y recomendación
    E->>A: Decisión con comentarios
    A->>E: Versión revisada y respuesta punto por punto
    E->>R: Nueva ronda, si hace falta
    E->>A: Aceptación o rechazo
```

Lo que razonablemente puedes esperar de ella: detección de problemas visibles en el texto, exigencia de aclaraciones, contraste con literatura conocida por los revisores. Lo que no puedes esperar: que alguien rehaga tus análisis desde los datos, que detecte datos fabricados con habilidad o que garantice que el resultado se replicará. Richard Smith (2006), antiguo editor del BMJ, escribió una crítica extensa de sus defectos —lentitud, costo, inconsistencia, sesgos— que conviene leer precisamente antes de idealizarla.

Una consecuencia práctica: **«está publicado en una revista arbitrada» nunca reemplaza a leer el método**, ni cuando citas ni cuando te citan.

## Acceso abierto, licencias y dinero

Dos preguntas independientes se mezclan a menudo: *quién puede leer* y *quién paga*.

| Modalidad (nombre habitual) | ¿Quién lee gratis? | ¿Quién suele pagar? | Qué verificar |
|---|---|---|---|
| Suscripción | No necesariamente nadie fuera de instituciones suscritas | Bibliotecas, lectores | Derecho a depositar una versión |
| Acceso abierto con APC | Todos | Autor, institución o financiador | Monto, impuestos, exenciones, momento del cobro |
| Acceso abierto sin cargo al autor («diamante») | Todos | Universidades, sociedades, Estados u otros | Continuidad y archivo de la revista |
| Híbrida | Todos, solo ese artículo | APC sobre una revista de suscripción | Si hay un acuerdo institucional que ya lo cubra |
| Depósito por el autor («verde») | Todos, la versión depositada | Normalmente nadie | Versión permitida y embargo |

La **licencia** es otra decisión: determina qué pueden hacer los demás con tu texto, tus figuras o tus datos. Las [licencias Creative Commons](https://creativecommons.org/share-your-work/cclicenses/) son frecuentes para textos; el código suele llevar licencias de software. Algunas concesiones no se pueden retirar después, así que se deciden antes del primer depósito público. Se trabaja en [B29C02](../curriculum/29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C02-licencias-derechos-privacidad-y-permisos.md).

Ejemplo de presupuesto **ficticio**, en unidades monetarias: APC anunciado 1.800; impuesto supuesto de 19 % sobre ese valor: 342; traducción o edición de estilo: 400; depósito de datos: 0. Total: 1.800 + 342 + 400 = **2.542**. Si el canal ofrece una exención del 50 % sobre el APC, el APC baja a 900, el impuesto a 171 y el total a **1.471**. El ejercicio importante es preguntar por escrito qué cargos existen *antes* de enviar.

## Evaluar un canal: semáforo

Grudniewicz y colaboradores (2019) propusieron una definición de consenso de revista depredadora centrada en que se privilegia el interés propio a expensas de la academia, con rasgos como información falsa o engañosa, desviación de buenas prácticas editoriales, falta de transparencia y solicitación agresiva. No hay una prueba única; hay un patrón.

![Semáforo de señales de un canal científico: verdes para seguir evaluando, ámbar para preguntar más y rojas para detenerse](../assets/diagramas/docs/publicacion-cientifica-semaforo-canal.svg)

Procedimiento de veinte minutos:

1. **Escribe tú la dirección.** No llegues desde el enlace de un correo que te invita.
2. **Comprueba la indexación en el índice**, no en el sitio de la revista. Un logo no es un registro.
3. **Elige dos miembros del comité editorial** y búscalos en la página de su institución. ¿Mencionan ese rol?
4. **Lee dos artículos recientes de tu tema.** ¿Los firmarías como vecinos?
5. **Busca la tabla de cargos.** Si no la encuentras antes de enviar, pregunta por escrito.
6. **Pasa la lista de [Think. Check. Submit.](https://thinkchecksubmit.org/)** y guarda tus respuestas con fecha.
7. **Pide una segunda mirada** a una bibliotecaria o a alguien del área.

Se practica en [B21C04](../curriculum/21-ecosistema-mundial-de-publicacion-cientifica/B21C04-revistas-y-congresos-depredadores.md).

## Autoría, contribuciones y uso de IA

La autoría es a la vez crédito y responsabilidad. Las [recomendaciones del ICMJE](https://www.icmje.org/recommendations/), muy usadas en biomedicina y tomadas como referencia fuera de ella, exigen combinar contribución sustantiva, participación en la redacción o revisión crítica, aprobación de la versión final y disposición a responder por el trabajo. De esa última condición se sigue que **una herramienta de IA no puede ser autora**: no puede responder por nada.

Para decir *quién hizo qué* existe la taxonomía [CRediT](https://credit.niso.org/), con 14 roles; su origen y motivación están en Brand y colaboradores (2015). Ejemplo ficticio:

| Persona | Roles CRediT declarados |
|---|---|
| Autora 1 | Conceptualization, Methodology, Writing – original draft |
| Autor 2 | Software, Formal analysis, Visualization |
| Autora 3 | Data curation, Writing – review & editing |

Sobre la IA, una declaración útil dice **herramienta, fecha, tarea, alcance y verificación**. Compara:

- Débil: «Se utilizó inteligencia artificial para mejorar el trabajo».
- Fuerte: «Se usó un modelo de lenguaje (producto y versión indicados en el suplemento, octubre de 2026) para proponer alternativas de redacción en Introducción y Discusión y para generar un primer borrador de la función de limpieza de fechas. Los autores reescribieron el texto, probaron la función con 40 casos construidos a mano y verificaron todas las referencias en su fuente. No se envió al servicio ningún dato personal».

El ejemplo es ficticio; la forma exigida la fija cada canal. Hay una plantilla en [AI-DISCLOSURE.md](../templates/AI-DISCLOSURE.md).

## Matices por jurisdicción y disciplina

- **Datos personales.** Lo que puedes publicar de un conjunto de datos depende de la ley del lugar y del consentimiento obtenido. En la Unión Europea rige el [Reglamento (UE) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj); otros países, Chile incluido, tienen normativa propia. Comprueba la vigente con quien corresponda en tu institución.
- **Investigación con personas.** La [Declaración de Helsinki](https://www.wma.net/policies-post/wma-declaration-of-helsinki/) es referencia para investigación médica; la exigencia concreta de comité de ética la fijan normas nacionales e institucionales, y muchas revistas piden acreditarla.
- **Evaluación de la carrera.** Qué «cuenta» para una beca o un concurso varía por país y agencia. La [declaración DORA](https://sfdora.org/read/) pide no usar el factor de impacto de la revista como sustituto de la calidad de un artículo; que una institución la haya firmado no garantiza que su concurso ya funcione así.
- **Disciplina.** En parte de la computación los congresos son un destino principal; en muchas áreas experimentales lo es la revista; en humanidades el libro puede pesar más. Pregunta a tres personas de tu área antes de importar reglas de otra.
- **Idioma.** Publicar en español puede ser la decisión correcta cuando tu público son docentes, profesionales o responsables de política de la región. SciELO es un punto de partida para revisar opciones.

## Responder a revisores

Recibir veinte objeciones no es un fracaso. El error es contestar con un texto general. Trabaja comentario por comentario.

![Cada comentario de un revisor termina en una de tres respuestas: acepto, acepto en parte o disiento, con lo que debe incluir cada una](../assets/diagramas/docs/publicacion-cientifica-respuesta-revisores.svg)

Tres respuestas modelo, ficticias:

> **R2.3** «La muestra es pequeña para afirmar que el método es superior».
> **Acepto en parte.** De acuerdo en que «superior» excede la evidencia. Cambiamos la frase por «obtuvo menos errores en este conjunto» (p. 7, l. 12) y añadimos el intervalo de la diferencia (tabla 3). No ampliamos la muestra porque no disponemos de permiso para otros datos; lo declaramos como limitación (p. 14, l. 3).

> **R1.1** «Falta describir cómo se trataron las direcciones duplicadas».
> **Acepto.** Era una omisión. Se agregó el procedimiento en Métodos (p. 5, l. 20–31) y el código correspondiente en el depósito, versión 1.1.

> **R3.2** «Deberían usar exactitud en lugar de F1».
> **Disentimos.** En este conjunto la clase con error representa 4 % de los casos, de modo que un clasificador que nunca marca error alcanzaría 96 % de exactitud. Mantenemos F1 y agregamos esa aclaración (p. 6, l. 8).

Fíjate en la estructura común: cita, postura, cambio, ubicación. Hay plantilla en [PEER-RESPONSE.md](../templates/PEER-RESPONSE.md) y clase en [B23C03](../curriculum/23-ingenieria-de-papers-asistida-por-ia/B23C03-revision-editorial-defensa-y-respuesta-a-pares.md).

## Caso trabajado de principio a fin

Caso **ficticio**. Diego, analista sin afiliación universitaria, comparó dos procedimientos para deduplicar registros de un catálogo público de bibliotecas.

1. **Aporte.** Lo que tiene es empírico y acotado: en un catálogo, con 2.000 pares etiquetados, el procedimiento B comete 61 errores y el A, 94. Escribe la afirmación máxima: «en esta muestra, B tuvo una tasa de error de 3,05 % frente a 4,70 % de A». No escribe «B es mejor».
2. **Permisos.** Lee la licencia del catálogo: permite redistribuir con atribución. Comprueba que no contiene datos de lectores.
3. **Etiquetas.** Las hizo él solo. Pide a otra persona que etiquete 200 pares y reporta el acuerdo. Es el punto que un revisor habría atacado primero.
4. **Artefactos.** Deposita código, pares etiquetados e instrucciones en un repositorio que entrega DOI. Antes, pide a un amigo que lo ejecute en otro computador: falla por una ruta absoluta. Lo corrige.
5. **Canal.** Arma tres candidatos con costo, plazo, alcance y política de preprints. Descarta uno por cargos no publicados. Elige una revista del área que admite preprint previo.
6. **Preprint.** Lo publica como preprint declarándolo no arbitrado, y enlaza el depósito.
7. **Envío.** Adjunta declaración de IA, de datos, de conflictos (ninguno) y de financiamiento (propio).
8. **Revisión.** Le piden probar en un segundo catálogo. Lo hace: la ventaja de B se reduce. **Reporta el resultado menos favorable** y reescribe la conclusión.
9. **Después.** Seis semanas tras publicarse, un lector encuentra 3 pares mal etiquetados. Diego publica la versión 1.2 de los datos, recalcula y pide a la revista una corrección.

Lo que hace sólido el caso no es que le haya ido bien: es que en cada paso había algo que otra persona podía comprobar.

## Después de publicar

- **Enlaza** preprint, versión de registro, datos y código entre sí, y añádelos a tu [ORCID](https://orcid.org/) si lo usas. Ver [B22C01](../curriculum/22-identidad-reputacion-y-trayectoria-cientifica/B22C01-orcid-doi-y-afiliacion.md).
- **Atiende** preguntas y réplicas. Una réplica que no confirma tu resultado es parte normal del proceso.
- **Corrige a la vista.** Un error se arregla con versión nueva, fe de erratas o corrección, nunca reemplazando en silencio. Ver [B29C04](../curriculum/29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C04-retractaciones-y-correccion-del-registro.md).
- **Lee tus métricas con cautela.** Descargas y citas miden atención, con sesgos; no miden corrección. Ver [B25C02](../curriculum/25-metricas-bibliometricas-citas-e-indice-h/B25C02-evaluacion-responsable-y-metricas-editoriales.md).

## Errores frecuentes

1. **Elegir el canal antes de definir el aporte.** Se termina inflando el texto para que quepa en la revista deseada.
2. **Publicar el preprint sin leer la política del destino.** La mayoría de los problemas se evita leyendo una página antes.
3. **Confiar en referencias sugeridas por un modelo.** Walters y Wilder (2023) documentaron citas inventadas y citas con errores generadas por ChatGPT. Ninguna referencia entra sin abrirla.
4. **Pegar en un chatbot un manuscrito ajeno que estás arbitrando.** Es material confidencial; la ayuda no justifica la filtración.
5. **Dejar datos y código «disponibles a solicitud»** cuando podían depositarse. En unos años, la dirección de correo ya no existe.
6. **Decidir la autoría al final.** Conviene acordar roles y orden al comienzo y revisarlos si cambia el trabajo.
7. **Enviar simultáneamente el mismo manuscrito a dos revistas** cuando ambas lo prohíben, que es la regla habitual.

## Lista de control antes de enviar

- [ ] Puedo escribir en dos frases qué encontré y qué no estoy afirmando.
- [ ] Todos los autores leyeron y aprobaron esta versión exacta.
- [ ] Abrí cada referencia y cotejé lo que le atribuyo.
- [ ] Otra persona rehízo al menos un resultado con los materiales que entrego.
- [ ] Tengo permiso para publicar datos, figuras y citas extensas.
- [ ] La revisión ética está resuelta o hay una explicación documentada de por qué no aplica.
- [ ] Leí hoy las instrucciones para autores, la política de IA y la de preprints.
- [ ] Conozco todos los cargos posibles, por escrito.
- [ ] Verifiqué la indexación en el propio índice.
- [ ] Decidí la licencia sabiendo qué no podré deshacer.
- [ ] La declaración de IA nombra tarea y verificación.
- [ ] Guardé la versión enviada con su manifiesto o su commit.

Hay una versión rellenable en [VENUE-CHECKLIST.md](../templates/VENUE-CHECKLIST.md).

## Dónde seguir en el programa

| Momento | Clase |
|---|---|
| Aprender a escribir el texto | [B11C01 — Escritura científica](../curriculum/11-publicacion-cientifica/B11C01-escritura-cientifica.md) |
| Ordenar el manuscrito | [B23C01 — Arquitectura del manuscrito e IMRaD](../curriculum/23-ingenieria-de-papers-asistida-por-ia/B23C01-arquitectura-del-manuscrito-e-imrad.md) |
| Figuras y tablas | [B11C04 — Figuras y tablas científicas](../curriculum/11-publicacion-cientifica/B11C04-figuras-y-tablas-cientificas.md) |
| Elegir entre revistas, congresos e índices | [B21C02 — Revistas, editoriales, congresos e índices](../curriculum/21-ecosistema-mundial-de-publicacion-cientifica/B21C02-revistas-editoriales-congresos-e-indices.md) |
| Comparar servidores de preprints | [B21C01 — Preprint servers y requisitos](../curriculum/21-ecosistema-mundial-de-publicacion-cientifica/B21C01-preprint-servers-y-requisitos.md) |
| Preparar el paquete | [B27C03 — Empaquetado y depósito preparado](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C03-empaquetado-y-deposito-preparado.md) |

## Fuentes verificadas

DOI comprobados contra Crossref y páginas por respuesta HTTP en diciembre de 2026. Los enlaces de la tabla original son puntos de partida y pueden cambiar.

- Brand, A., Allen, L., Altman, M., Hlava, M. y Scott, J. (2015). *Beyond authorship: attribution, contribution, collaboration, and credit*. Learned Publishing. [10.1087/20150211](https://doi.org/10.1087/20150211)
- Grudniewicz, A., Moher, D., Cobey, K. D. et al. (2019). *Predatory journals: no definition, no defence*. Nature. [10.1038/d41586-019-03759-y](https://doi.org/10.1038/d41586-019-03759-y)
- Smith, R. (2006). *Peer review: a flawed process at the heart of science and journals*. Journal of the Royal Society of Medicine. [10.1177/014107680609900414](https://doi.org/10.1177/014107680609900414)
- Walters, W. H. y Wilder, E. I. (2023). *Fabrication and errors in the bibliographic citations generated by ChatGPT*. Scientific Reports. [10.1038/s41598-023-41032-5](https://doi.org/10.1038/s41598-023-41032-5)
- Wilkinson, M. D. et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. [10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18) — Para preparar datos encontrables y reutilizables.
- ICMJE. [Recommendations](https://www.icmje.org/recommendations/). Autoría y conducta editorial.
- NISO. [CRediT](https://credit.niso.org/). Roles de contribución.
- Jisc. [Open policy finder](https://openpolicyfinder.jisc.ac.uk/). Políticas de depósito.
- [Think. Check. Submit.](https://thinkchecksubmit.org/) Evaluación de canales.
- [San Francisco Declaration on Research Assessment](https://sfdora.org/read/). Evaluación responsable.

<!-- pie:inicio -->
---

<div align="center">

**Pregunta · intenta · contrasta · defiende · corrige**

**[Inicio](../README.md)** · **[Índice](../curriculum/INDEX.md)** · **[Rutas](RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](GLOSARIO.md)** · **[Fuentes](FUENTES.md)** · **[Roadmap](ROADMAP.md)** ·
**[Cambios](../CHANGELOG.md)** · **[Contribuir](../CONTRIBUTING.md)** · **[Seguridad](../SECURITY.md)** ·
**[Soporte](../SUPPORT.md)** · **[Licencias](../LICENSING_AUDIT.md)**

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 🎓 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
