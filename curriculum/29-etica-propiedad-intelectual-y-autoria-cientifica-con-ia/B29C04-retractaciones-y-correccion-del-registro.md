<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B29C03 · Fraude científico, conflicto y corrección](B29C03-fraude-cientifico-conflicto-y-correccion.md) | [Bloque 29](README.md) · [Índice](../INDEX.md) | [B30C01 · Aprendizaje aumentado y polimatía responsable →](../30-nuevos-paradigmas-de-formacion-e-investigacion/B30C01-aprendizaje-aumentado-y-polimatia-responsable.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B29C04 — Retractaciones y corrección del registro

Bloque: Ética, propiedad intelectual y autoría científica con IA. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Actuar cuando un resultado publicado está mal. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Registro científico: conjunto de versiones, avisos y vínculos mediante los que un lector conoce qué se afirmó y qué se sigue sosteniendo; corrección: cambio público de una parte del trabajo cuyas conclusiones centrales subsisten; retractación: aviso público de que los hallazgos ya no deben usarse como confiables.

## Ejemplo razonado

Una autora descubre que una tabla tiene intercambiados los encabezados de dos columnas, mientras el texto y el análisis usan los valores correctos: corresponde una corrección. Si, en cambio, el intercambio ocurrió en el código y el efecto principal cambia de signo, el remedio proporcional es retractar, aunque nadie haya actuado de mala fe.

![Árbol de decisión para elegir entre nueva versión, corrección, expresión de preocupación o retractación según el efecto sobre las conclusiones](../../assets/diagramas/clases/B29C04.svg)

## Caso de apertura

Hace dieciséis meses publicaste un artículo que recomienda la estrategia A para detectar código duplicado (caso ficticio), y otro grupo montó su herramienta sobre esa recomendación. Hoy una estudiante te escribe: no puede reproducir la tabla 2. Tiene razón: una unión de tablas emparejó mal 120 de 800 archivos y, corregida, A pasa del primer lugar al tercero.

Un coautor propone subir el arreglo «sin hacer ruido». El otro teme que una retractación arruine su postulación a un posdoctorado. La revista tarda meses en responder. No hubo fraude y sigue siendo grave: debes decidir qué pedir, qué decir mientras tanto y a quién avisar.

## Conceptos clave en detalle

**Nueva versión.** Sustitución trazable de un documento en un canal que admite versiones, como muchos servidores de preprints. *Definición operacional:* la versión anterior sigue accesible, la nueva tiene identificador o número propio y una nota dice qué cambió. *Contraejemplo:* reemplazar el PDF de tu sitio web con el mismo nombre de archivo no es versionar; es borrar.

**Corrección o fe de erratas.** Aviso vinculado al trabajo original que enmienda un error acotado. *Definición operacional:* después de aplicar el cambio, un lector razonable sostendría las mismas conclusiones principales. *Contraejemplo:* «corregir» el resumen para que diga lo contrario que antes excede lo que una fe de erratas puede hacer honestamente.

**Expresión de preocupación.** Aviso editorial de que existen dudas serias todavía no resueltas. *Definición operacional:* hay indicios suficientes para que el lector deba saberlo hoy y la investigación que permitiría corregir o retractar no ha concluido. *Contraejemplo:* usarla de forma indefinida cuando los propios autores ya demostraron el error posterga una decisión que ya puede tomarse.

**Retractación.** Aviso de que el trabajo no debe usarse como evidencia de sus hallazgos. *Definición operacional:* el artículo permanece localizable, marcado como retractado y enlazado a un aviso con las razones. *Contraejemplo:* hacer desaparecer la página deja las citas existentes apuntando a la nada e impide saber qué se retiró. Retractación tampoco es sinónimo de fraude.

## Desarrollo

### Elegir el remedio por su efecto sobre las conclusiones

La pregunta organizadora es qué debería creer un lector después de conocer el error. Las categorías y procedimientos concretos varían entre editoriales; la guía de COPE es una referencia habitual, y siempre manda, junto con ella, la política vigente del canal.

| Situación | Remedio proporcional | Quién lo emite |
|---|---|---|
| Errata sin efecto en resultados | Corrección, o nueva versión en preprints | Canal, a solicitud |
| Error en una tabla secundaria | Corrección con valores nuevos | Canal |
| Dudas serias, causa desconocida | Expresión de preocupación | Editor |
| Error que invalida la conclusión principal | Retractación, a veces seguida de un trabajo nuevo | Canal, con o sin acuerdo de autores |
| Sospecha de conducta indebida | Derivación a integridad; el aviso dependerá del resultado | Institución y editor |

### Dos relojes distintos

El reloj editorial puede tardar meses; el reloj del daño corre desde hoy. Mientras se tramita, los autores suelen poder avisar en el repositorio que controlan, escribir en privado a quienes dependen del resultado y suspender presentaciones que lo usen, comprobando antes qué permite su acuerdo con el canal.

### El aviso no se propaga solo

Quedan copias en repositorios, gestores de referencias y corpus que consultan herramientas de IA. Schneider et al. (2020) estudiaron un ensayo retractado por falsificación que siguió recibiendo citas años después. Como autor, verifica que el aviso quede enlazado desde el DOI, los datos y el código (Crossmark existe para mostrar actualizaciones). Como lector, comprueba el estado de cada fuente central y no supongas que un asistente sabe que fue retractada.

## Ejemplo trabajado paso a paso

Se resuelve el caso de apertura con **cifras ficticias**.

1. **Preservar.** Etiquetar el commit con el que se produjo el artículo y guardar los archivos originales sin modificar.
2. **Delimitar el error.** 120 de 800 archivos mal emparejados: 120 / 800 = **15 %** del corpus.
3. **Recalcular.** Aciertos publicados para las estrategias A, B y C: 704, 672 y 648 de 800, es decir, **88 %, 84 % y 81 %**. Con la unión corregida: 616, 680 y 656, es decir, **77 %, 85 % y 82 %**.
4. **Comparar conclusiones, no solo cifras.** Antes: A > B > C. Después: B > C > A. A pierde 11 puntos y pasa de primera a última. La afirmación del título, que recomienda A, es falsa.
5. **Comprobar de forma independiente.** El coautor que no escribió la corrección la reejecuta desde los archivos crudos y obtiene los mismos seis porcentajes.
6. **Elegir el remedio.** Cae la conclusión principal y la causa está identificada: corresponde solicitar la retractación. Una fe de erratas dejaría en pie un título falso; una expresión de preocupación fingiría una duda que ya no existe.
7. **Actuar hoy.** Carta al editor con el recálculo, aviso fechado en el repositorio, correo privado al grupo usuario y agradecimiento a la estudiante.
8. **Redactar el aviso propuesto.** «Los autores solicitan retractar este artículo. Un error de unión asignó identificadores incorrectos a 120 de 800 archivos. Corregido, la estrategia A obtiene 77 % de aciertos (publicado: 88 %) y deja de ser la mejor; la recomendación no se sostiene. Lo detectó una lectora al intentar reproducir la tabla 2. Materiales: [depósito]».
9. **Prevenir.** Añadir una prueba que falle si la unión deja identificadores sin pareja y revisar otros trabajos que usen el mismo script.

## Qué sostiene la evidencia y qué no

**Sostiene** que las retractaciones tienen causas heterogéneas, incluido el error honesto (Wager y Williams, 2011), y que las citas a trabajos retractados pueden persistir años (Schneider et al., 2020).

**No sostiene** que un aumento de retractaciones mida un aumento del fraude, porque también cambian la detección y las políticas (Steen, Casadevall y Fang, 2013), ni que exista un plazo o procedimiento idéntico en todas las editoriales.

## Ejercicio guiado

Inserta a propósito un error en un informe propio o ficticio. Delimita, recalcula, elige remedio y redacta el aviso en menos de 120 palabras. Pregúntale a otra persona qué tabla podría seguir usando; si no puede contestar, reescribe.

## Laboratorio aplicado

Abre la página del DOI de tres referencias centrales de un texto tuyo y busca avisos de corrección o retractación. «No encontré avisos» no equivale a «es correcta».

Registra insumos, acciones, fecha, versión, resultados, fuentes y la contribución humana. Si no cuentas con datos reales permitidos, usa un caso sintético. No publiques avisos reales sobre trabajos ajenos como parte del ejercicio.

## Autonomía y transferencia

Sin IA, responde: ¿Basta con subir el código corregido al repositorio si el artículo publicado sigue afirmando lo contrario?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. La solución se enlaza en «Para seguir»; ábrela solo después del intento.

## Producto de evaluación

Expediente de corrección: delimitación del error, recálculo, elección razonada del remedio, aviso redactado y lista de personas o repositorios a notificar.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Elige el remedio proporcional: (a) el apellido de una coautora está mal escrito; (b) un preprint propio cita una versión equivocada de una librería, sin efecto en resultados; (c) un editor recibe imágenes aparentemente duplicadas y la institución acaba de abrir una investigación.

<details><summary>Solución</summary>

(a) Corrección por el mecanismo del canal. (b) Nueva versión con nota de cambio. (c) Puede corresponder una expresión de preocupación mientras se investiga; retractar ya supondría una conclusión que todavía no existe y callar dejaría al lector sin una información relevante. La decisión es editorial.

</details>

**Ejercicio 2 (intermedio).** Un estudio ficticio reporta 180 aciertos de 240 casos y concluye que supera un umbral de 72 %. Había 40 casos duplicados, todos aciertos. Calcula la tasa corregida y propón el remedio.

<details><summary>Solución</summary>

Publicada: 180 / 240 = 75 %. Sin duplicados: 140 / 200 = 70 %. El cambio cruza el umbral e invierte la conclusión principal: cambiar solo el porcentaje sería insuficiente y corresponde solicitar retractación o su equivalente. Si la conclusión hubiera sido «acierta en la mayoría de los casos», bastaría probablemente una corrección.

</details>

**Ejercicio 3 (avanzado).** Publicaste una revisión de literatura y uno de sus doce estudios incluidos fue retractado después. ¿Cómo decides entre corrección, retractación o ninguna acción formal?

<details><summary>Solución</summary>

Lee el aviso para saber qué cae, localiza las afirmaciones que dependen de ese estudio y repite la síntesis sin él, con el mismo método. Si nada cambia, informa al canal y valora documentar la exclusión; si cambia una conclusión secundaria, solicita corrección; si cae la central, solicita retractación. «Es solo uno de doce» no es un argumento: un estudio puede aportar casi todo el peso.

</details>

## Errores frecuentes

- **Arreglar en silencio.** Parece eficiente porque el código queda bien; deja el artículo afirmando algo falso y a sus lectores sin modo de saberlo.
- **Elegir el remedio por lo que cuesta a los autores.** El criterio es qué debe creer el lector; el costo se atiende con acompañamiento, no con un aviso más débil.
- **Escribir un aviso sin sujeto ni alcance.** «Se detectaron inconsistencias» obliga a cada lector a investigar de nuevo.
- **Dar por verificada una cita porque existe.** Una fuente puede existir, tener DOI y estar retractada; el estado se comprueba aparte.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Delimitación | «Había un error» | Causa, registros afectados y desde cuándo | Incluye qué partes no están afectadas y cómo se sabe |
| Recálculo | Ausente | Cifras antes y después | Reejecución independiente |
| Proporcionalidad | Remedio por intuición | Remedio ligado a la conclusión que cambia | Argumenta por qué descarta los otros remedios |
| Aviso | Vago o defensivo | Qué, por qué, alcance y evidencia | Un tercero decide con él qué puede seguir usando |
| Propagación | No se considera | Lista de avisos y vínculos a actualizar | Añade un control para que el error no se repita |

## Fuentes de apoyo

- Barbour, V., Kleinert, S., Wager, E. y Yentis, S. (2009). *Guidelines for retracting articles*. Committee on Publication Ethics. [DOI](https://doi.org/10.24318/cope.2019.1.4) — Referencia para la tabla de remedios; la guía ha tenido revisiones, así que comprueba la versión vigente.
- Wager, E. y Williams, P. (2011). *Why and how do journals retract articles? An analysis of Medline retractions 1988–2008*. Journal of Medical Ethics. [DOI](https://doi.org/10.1136/jme.2010.040964) — Sostiene que las causas y la forma de retractar son heterogéneas; lee la clasificación de motivos.
- Schneider, J., Ye, D., Hill, A. M. y Whitehorn, A. S. (2020). *Continued post-retraction citation of a fraudulent clinical trial report, 11 years after it was retracted for falsifying data*. Scientometrics. [DOI](https://doi.org/10.1007/s11192-020-03631-1) — Sostiene la sección sobre propagación; lee cómo se analiza el contexto de las citas.
- Steen, R. G., Casadevall, A. y Fang, F. C. (2013). *Why Has the Number of Scientific Retractions Increased?* PLoS ONE. [DOI](https://doi.org/10.1371/journal.pone.0068397) — Apoya la cautela al interpretar tendencias; lee la discusión sobre detección.
- Crossref (página vigente). *Crossmark*. Crossref. [Página oficial](https://www.crossref.org/services/crossmark/) — Describe el servicio para mostrar actualizaciones de un contenido publicado; útil para el laboratorio.

## Para seguir

- [B29C03 — Fraude científico, conflicto y corrección](B29C03-fraude-cientifico-conflicto-y-correccion.md): qué hacer antes, cuando hay una anomalía y todavía no se sabe la causa.
- [B29C01 — Autoría y roles de contribución](B29C01-autoria-y-roles-de-contribucion.md): quién debe responder y firmar el aviso.
- [B27C02 — Laboratorio de citas y fuentes verificables](../27-laboratorio-autonomo-de-produccion-cientifica/B27C02-laboratorio-de-citas-y-fuentes-verificables.md): dónde integrar el control de estado de las fuentes.
- [Solución orientativa de B29C04](../../solutions/B29C04.md): ábrela solo después de tu intento de la prueba de autonomía.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B29C03 · Fraude científico, conflicto y corrección](B29C03-fraude-cientifico-conflicto-y-correccion.md) | [Bloque 29](README.md) · [Índice](../INDEX.md) | [B30C01 · Aprendizaje aumentado y polimatía responsable →](../30-nuevos-paradigmas-de-formacion-e-investigacion/B30C01-aprendizaje-aumentado-y-polimatia-responsable.md) |
<!-- /nav -->
