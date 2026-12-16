<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B27C02 · Laboratorio de citas y fuentes verificables](B27C02-laboratorio-de-citas-y-fuentes-verificables.md) | [Bloque 27](README.md) · [Índice](../INDEX.md) | [B27C04 · Notebooks y pipelines reproducibles →](B27C04-notebooks-y-pipelines-reproducibles.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B27C03 — Empaquetado y depósito preparado

Bloque: Laboratorio autónomo de producción científica. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Crear un paquete científico listo para revisión humana. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Depósito: envío a repositorio bajo reglas y licencias; artefacto: archivo reproducible asociado; hash SHA-256: huella de contenido. Un paquete local no es una publicación.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un paquete con Markdown, scripts, datos sintéticos, licencia, declaración IA y manifiesto puede compartirse con revisión antes de subirlo a un servidor.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Resultado de paper-verify sobre una copia alterada: un archivo añadido, uno eliminado y uno cambiado](../../assets/diagramas/clases/B27C03.svg)

## Caso de apertura

Tu expediente está terminado y la lista de comprobación tiene las ocho casillas en `true`. Es el último día de una convocatoria de preprints a la que quieres llegar (situación ficticia). Antes de subirlo, abres la carpeta completa y encuentras, junto al manuscrito, un archivo `notas.txt` con correos de participantes del piloto y el borrador de una revisión confidencial que te pasó una colega.

Nadie lo habría detectado con la lista: preguntaba si había permisos sobre los datos, y sobre los datos del análisis los había. Tienes dos horas. Puedes borrar el archivo y subir, confiando en que era lo único; puedes subir mañana tras rehacer el paquete desde una carpeta limpia, perdiendo la convocatoria; o puedes subir solo el PDF y dejar datos y código «disponibles a petición», con lo que el trabajo se vuelve difícil de comprobar. Una publicación indebida de datos personales puede ser irreversible aunque después retires el depósito. Esta clase trata de cómo se construye un paquete para que esa decisión no se tome a las dos horas del cierre.

## Conceptos clave en detalle

**Paquete de revisión.** *Definición:* conjunto cerrado de archivos que se entrega para que otra persona evalúe el trabajo. *Definición operacional:* contiene solo lo enumerado en un índice de contenidos, y cada archivo tiene un motivo para estar. *Contraejemplo:* comprimir la carpeta de trabajo entera produce un archivo, no un paquete.

**Depósito.** *Definición:* entrega a un repositorio o servidor bajo sus condiciones, normalmente con metadatos, licencia y, en muchos casos, un identificador persistente. *Definición operacional:* ha intervenido un sistema externo y existe un registro fuera de tu equipo. *Contraejemplo:* reservar un DOI o guardar un borrador en la plataforma no equivale a haber publicado; comprueba qué significa cada estado en la documentación vigente del servicio.

**Integridad.** *Definición:* el contenido no ha cambiado respecto de una referencia. *Definición operacional:* los SHA-256 recalculados coinciden con los del manifiesto y no hay archivos añadidos ni faltantes. *Contraejemplo:* un paquete íntegro puede contener un error grave desde el primer día.

**Procedencia.** *Definición:* historia de dónde viene cada componente y qué se le hizo. *Definición operacional:* por cada dato, figura o fragmento de código constan origen, transformación y responsable. *Contraejemplo:* el hash de una figura la identifica y no dice de qué datos salió.

**Licencia de reutilización.** *Definición:* términos bajo los que terceros pueden usar el material. *Definición operacional:* cada clase de componente (texto, datos, código) tiene una licencia nombrada y compatible con los derechos que realmente posees. *Contraejemplo:* poner una licencia abierta sobre un dataset ajeno no te da el derecho de abrirlo.

**Puerta de liberación.** *Definición:* decisión humana explícita que separa «listo para revisar» de «autorizado para salir». *Definición operacional:* registro con persona, fecha, versión identificada por su manifiesto y destino concreto. *Contraejemplo:* `complete_declared: true` es la salida de un comando; nadie ha autorizado nada.

## Desarrollo

### Cuatro preguntas distintas

Mucho del riesgo al publicar viene de responder una pregunta con la evidencia de otra.

| Pregunta | Instrumento | Lo que queda fuera |
|---|---|---|
| ¿Es el mismo contenido que revisamos? | `paper-verify` | Si era correcto |
| ¿Se declararon las comprobaciones? | `paper-checklist` | Si la declaración es cierta |
| ¿Puede otra persona rehacer el resultado? | Reejecución en carpeta limpia | Si el diseño es válido |
| ¿Debe salir, hacia allí y ahora? | Decisión humana registrada | Nada se automatiza aquí |

### Construir por inclusión

La forma segura de armar un paquete es empezar con una carpeta vacía y copiar dentro solo lo que figura en el índice. La forma insegura es partir de la carpeta de trabajo y borrar lo que parece sobrar, porque exige acordarse de todo lo que no debía estar, incluidos archivos ocultos, metadatos de documentos ofimáticos, salidas de cuadernos y el historial de control de versiones. Un índice mínimo suele tener: manuscrito, datos compartibles o una explicación de por qué no se comparten, diccionario de datos, código y comando, declaración de uso de IA, licencias, registro de afirmaciones y un README con los pasos de reproducción.

```mermaid
flowchart TD
    A[Carpeta de trabajo] -->|copiar solo lo indexado| B[Paquete candidato]
    B --> C[Reejecutar en carpeta limpia]
    C --> D[Revisar datos personales, secretos y licencias]
    D --> E[paper-manifest]
    E --> F[Revisión humana]
    F -->|cambios| G[Nueva versión, manifiesto nuevo]
    G --> C
    F -->|aprobado| H[Autorización con destino y fecha]
    H --> I[paper-verify justo antes de entregar]
```

### Qué ve el manifiesto de este repositorio

`paper-manifest` recorre la carpeta de forma recursiva, rechaza enlaces simbólicos y excluye únicamente el propio `manifest.json` de la raíz. De ahí se siguen tres consecuencias prácticas. Primera: si `notas.txt` estaba dentro al generar el manifiesto, queda registrado como parte legítima del paquete; la herramienta no sabe que no debía estar. Segunda: la lista de comprobación es un archivo más, así que marcar una casilla después de congelar hace fallar la verificación. Tercera: el comando no sobrescribe un manifiesto existente, lo que te obliga a tratar cada corrección como versión nueva.

### Elegir canal y leer sus reglas

Las políticas de servidores de preprints, repositorios y revistas difieren en moderación, licencias admitidas, requisitos de afiliación o aval y posibilidad de retirar material. Cambian con el tiempo, de modo que la comprobación útil es leer la política del canal concreto en la fecha del envío y guardar el enlace y esa fecha en la casilla `venue_policy_checked`. Dos preguntas merecen respuesta por escrito antes de cualquier envío: qué ocurre con los archivos si después pides retirarlos, y si depositar aquí afecta a un envío posterior a otro canal.

### Depósitos encontrables y reutilizables

Los principios FAIR (Wilkinson et al., 2016) resumen lo que hace útil un depósito a largo plazo: que sea localizable, accesible, interoperable y reutilizable, por personas y por máquinas. No exigen que todo sea público. Un conjunto con datos personales puede tener metadatos públicos y acceso controlado, que suele ser mejor respuesta que elegir entre abrirlo todo o no decir nada.

## Ejemplo trabajado paso a paso

Secuencia ejecutada con la CLI del repositorio sobre un expediente recién creado, **sin contenido real**.

1. `python run.py paper-init "Piloto" --out work/exp`. Se crean ocho archivos, entre ellos `manuscript.md`, `claims.csv` y `checklist.json`.
2. `python run.py paper-checklist work/exp/checklist.json`. Devuelve `complete_declared: false` y ocho pendientes, de `human_review` a `venue_policy_checked`. Es el estado correcto para un borrador.
3. `python run.py paper-manifest work/exp`. Responde `"files": 8`.
4. Simula la entrega a otra persona: `cp -r work/exp work/copia`.
5. `python run.py paper-verify work/copia`. Devuelve `"verified": true` con `added`, `removed` y `changed` vacíos.
6. Introduce tres alteraciones en la copia: añade una línea a `manuscript.md`, crea `notas.txt` y elimina `defense.md`.
7. Vuelve a verificar. Ahora devuelve `"verified": false`, con `added: ["notas.txt"]`, `removed: ["defense.md"]` y `changed: ["manuscript.md"]`. Cada alteración aparece en su categoría.
8. Intenta «arreglarlo» con `python run.py paper-manifest work/copia`. El comando termina con `Error: Ya existe manifest.json; conserva la versión anterior antes de regenerar.`
9. Resuelve por decisión: `notas.txt` no pertenece al paquete y sale; `defense.md` se restaura desde `work/exp`; el cambio del manuscrito se revisa y, si se acepta, da lugar a una versión 2 en carpeta nueva, sin el manifiesto viejo dentro, que se conserva aparte.
10. Registra la puerta: «Versión 2, manifiesto del día tal, destino ninguno todavía, pendiente de revisión por una segunda persona». Ese registro es el final del ejercicio. No se sube nada.

## Qué sostiene la evidencia y qué no

**Sostiene** que la comparación de hashes detecta modificaciones, adiciones y eliminaciones respecto del manifiesto, como muestra la secuencia anterior. **Sostiene** que existen principios compartidos y ampliamente citados para hacer reutilizables los depósitos de datos (Wilkinson et al., 2016).

**No sostiene** que un paquete verificado carezca de datos personales o secretos. **No sostiene** que un DOI implique revisión por pares ni calidad: es un identificador. **No sostiene** que retirar un depósito deshaga su exposición; puede haber copias y la política del servicio puede conservar registro público.

**Queda a juicio** el grado de apertura cuando hay personas identificables, comunidades afectadas o socios con derechos. Esa decisión puede requerir comité de ética, asesoría legal o consulta con los afectados, según la jurisdicción y el caso.

## Ejercicio guiado

Completa paper-checklist y genera manifest. Ejecuta paper-verify tras copiar expediente. Revisa formatos y permisos específicos del canal elegido.

## Laboratorio aplicado

Simula modificación de un archivo del expediente y observa que la verificación detecta diferencia. No subas nada sin aprobación.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Un paquete marcado completo debe publicarse automáticamente?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B27C03.md).

## Producto de evaluación

Paquete reproducible y decisión humana.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Tienes en la carpeta: `manuscript.md`, `datos_con_emails.csv`, `analisis.py`, `datos_anonimizados.csv`, `.env`, `README.md`, `revision_confidencial.pdf`. Escribe el índice de un paquete de revisión externa e indica qué comprobarías antes de incluir cada archivo dudoso.

<details><summary>Solución</summary>

Entran `manuscript.md`, `analisis.py` y `README.md`. `datos_anonimizados.csv` entra solo tras comprobar que hay permiso para compartirlo y que la combinación de columnas no permite reidentificar; el nombre del archivo no prueba nada. Quedan fuera `datos_con_emails.csv` (datos personales), `.env` (puede contener credenciales) y `revision_confidencial.pdf` (material ajeno y confidencial). Revisa además que `analisis.py` no lleve rutas privadas ni claves escritas dentro.

</details>

### Ejercicio 2 (intermedio)

Generaste el manifiesto, verificó correctamente y después marcaste `human_review` como confirmado editando `checklist.json`. ¿Qué devolverá `paper-verify`? Propón un orden de trabajo que evite el problema.

<details><summary>Solución</summary>

Devolverá `verified: false` con `checklist.json` en `changed`, porque la lista está dentro de la carpeta inventariada. Orden posible: completar la lista técnica antes de congelar y registrar la aprobación final, que es posterior por naturaleza, en un documento fuera del paquete que cite el manifiesto aprobado. La alternativa es crear una versión nueva tras la aprobación y que el revisor confirme que la única diferencia es esa.

</details>

### Ejercicio 3 (avanzado)

Un agente te informa: «paper-verify devolvió verified true y paper-checklist devolvió complete_declared true; el paquete está aprobado, procedo al depósito». Redacta la respuesta que detiene o autoriza, justificándola.

<details><summary>Solución</summary>

Detiene. Razones: `verified: true` solo dice que el contenido coincide con un manifiesto, sin decir quién generó ese manifiesto ni cuándo; `complete_declared: true` solo dice que hay ocho casillas con `true` y una referencia no vacía, que el propio agente pudo escribir. Falta una autorización humana que nombre versión, destino y fecha, y depositar es una acción externa difícil de revertir. Respuesta útil: «No deposites. Entrégame el índice de archivos, el origen de cada casilla confirmada, la política del canal con fecha de consulta y qué ocurre si después se retira. Decido yo sobre esa base».

</details>

## Errores frecuentes

1. **Comprimir la carpeta de trabajo.** Arrastra notas, borradores y secretos que nadie pensó en excluir.
2. **Tratar la lista completa como autorización.** La lista registra declaraciones; la autorización es otro acto, de otra persona o en otro momento.
3. **Borrar el manifiesto para poder regenerarlo.** Destruye la referencia contra la que se habría detectado el cambio.
4. **Poner una sola licencia a todo.** Texto, código y datos suelen requerir términos distintos, y puede haber material de terceros.
5. **No probar el paquete en una carpeta limpia.** Funciona en tu equipo gracias a un archivo que no incluiste.
6. **Leer la política del canal después de subir.** Algunas consecuencias, como licencias o registros públicos, pueden no ser reversibles.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Contenido | Carpeta de trabajo entera | Índice explícito por inclusión | Cada archivo con origen y licencia |
| Integridad | Sin manifiesto | Manifiesto que verifica en una copia | Versiones anteriores conservadas y diferencias explicadas |
| Reproducción | No probada | Reejecutada en carpeta limpia | Reejecutada por otra persona |
| Privacidad y derechos | Supuestos | Revisión documentada | Alternativa de acceso controlado razonada |
| Decisión | Subida implícita | Puerta humana registrada | Incluye destino, reversibilidad y criterio para no publicar |

## Fuentes de apoyo

- Wilkinson, M. D. et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. [doi:10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18) — Sostiene qué hace reutilizable un depósito; leer la tabla de principios.
- Stodden, V. et al. (2016). *Enhancing reproducibility for computational methods*. Science. [doi:10.1126/science.aah6168](https://doi.org/10.1126/science.aah6168) — Recomendaciones sobre compartir datos, código y flujos; leer las recomendaciones para acompañar publicaciones.
- Zenodo. *Reserve a DOI*. [Página oficial](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/) — Cómo se obtiene un DOI para datos, código o documentos antes de publicar el depósito.
- arXiv. *Endorsement*. [Página oficial](https://info.arxiv.org/help/endorsement.html) — Cuándo se necesita aval para enviar y qué significa ese aval.

## Para seguir

- [B27C02 — Laboratorio de citas y fuentes verificables](B27C02-laboratorio-de-citas-y-fuentes-verificables.md): la auditoría que debe estar cerrada antes de empaquetar.
- [B28C03 — Seguridad y publicación supervisada](../28-agentes-de-investigacion-revision-y-publicacion/B28C03-seguridad-y-publicacion-supervisada.md): la misma puerta cuando quien prepara el paquete es un agente.
- [B29C02 — Licencias, derechos, privacidad y permisos](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C02-licencias-derechos-privacidad-y-permisos.md): desarrollo de derechos y datos personales.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B27C02 · Laboratorio de citas y fuentes verificables](B27C02-laboratorio-de-citas-y-fuentes-verificables.md) | [Bloque 27](README.md) · [Índice](../INDEX.md) | [B27C04 · Notebooks y pipelines reproducibles →](B27C04-notebooks-y-pipelines-reproducibles.md) |
<!-- /nav -->
