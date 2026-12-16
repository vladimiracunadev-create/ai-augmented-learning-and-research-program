<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B23C04 · Título, resumen y palabras clave](B23C04-titulo-resumen-y-palabras-clave.md) | [Bloque 23](README.md) · [Índice](../INDEX.md) | [B24C01 · Credenciales, microcredenciales y evidencia →](../24-reconocimiento-academico-basado-en-contribuciones/B24C01-credenciales-microcredenciales-y-evidencia.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B23C05 — Preparar un envío editorial

Bloque: Ingeniería de papers asistida por IA. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Armar carta, declaraciones y paquete de envío. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Un envío editorial es más que un manuscrito: incluye una carta a quien edita, declaraciones sobre autoría, intereses, financiamiento, ética, datos y uso de herramientas, y un conjunto de archivos que debe ser coherente entre sí. Las declaraciones son afirmaciones de hechos por las que responden personas.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar.

![Flujo del paquete de envío: del manuscrito congelado a las declaraciones con responsable, los controles cruzados y la autorización humana final](../../assets/diagramas/clases/B23C05.svg)

## Caso de apertura

Son las once de la noche y el portal de la revista cierra a medianoche para un número especial. El caso es ficticio. El manuscrito está listo y el sistema pide: carta de presentación, contribuciones por autor, conflictos de interés, financiamiento, aprobación ética, disponibilidad de datos, uso de IA generativa y confirmación de que todos los autores aprobaron esta versión.

Un coautor lleva cinco días sin contestar. Otro mencionó hace un mes que hace consultoría para la empresa cuyo producto se evalúa. Los datos están en un disco del laboratorio y nadie ha pedido permiso para publicarlos. El asistente de IA ofrece redactar todas las declaraciones en treinta segundos, y produce, entre otras, esta frase: «Los autores declaran no tener conflictos de interés. El estudio fue aprobado por el comité de ética institucional». La primera afirmación probablemente es falsa y la segunda no le consta a nadie. Se puede enviar ahora y arreglar después, o perder el número especial. La clase trata de construir el paquete de modo que esa disyuntiva no se presente a las once de la noche.

## Conceptos clave en detalle

**Carta de presentación.** Texto breve dirigido a quien edita que explica qué se envía y por qué corresponde a ese destino. *Definición operacional:* en menos de una página responde cuál es la pregunta, cuál es el hallazgo con su alcance, por qué interesa a esa audiencia y qué circunstancias debe conocer el editor. *Contraejemplo:* tres párrafos de elogio a la revista y ninguno sobre envíos relacionados o preprint existente.

**Declaración.** Afirmación formal sobre un hecho del proceso, hecha por los autores. *Definición operacional:* cada una tiene una persona que puede confirmarla y un documento o registro que la respalda. *Contraejemplo:* una frase estándar copiada de otro artículo.

**Conflicto de interés.** Relación o interés que podría influir, o parecer razonablemente que influye, en el trabajo. *Definición operacional:* se pregunta a cada autor por separado, con periodo y categorías, y se registra la respuesta. *Contraejemplo:* decidir por un coautor que su consultoría «no es relevante» y omitirla.

**Contribución por autor.** Descripción de qué hizo cada persona. La taxonomía CRediT ofrece 14 roles normalizados. *Definición operacional:* cada rol asignado fue confirmado por la persona a la que se atribuye. *Contraejemplo:* repartir roles para que la lista se vea equilibrada. Un rol de CRediT describe trabajo y no decide por sí solo quién cumple los criterios de autoría.

**Disponibilidad de datos.** Declaración de dónde están los datos y el código, bajo qué condiciones se acceden y por qué no, cuando no. *Definición operacional:* un tercero puede seguir la frase y llegar al recurso o a un procedimiento de solicitud. *Contraejemplo:* «disponibles bajo solicitud razonable» cuando nadie tiene autorización para entregarlos.

**Paquete congelado.** Conjunto exacto de archivos que se envía, identificado y sin cambios posteriores. *Definición operacional:* existe un manifiesto con nombres y sumas de verificación. *Contraejemplo:* una carpeta de trabajo de la que se suben archivos sueltos según los pide el portal.

## Desarrollo

### Qué suele pedir un destino y quién responde

Los requisitos concretos varían por revista y cambian con el tiempo; la tabla sirve para planificar, y la lista definitiva se toma de las instrucciones para autores vigentes. Las Recomendaciones del ICMJE son una referencia muy usada en revistas biomédicas para autoría, conflictos y conducta editorial; otras áreas tienen normas propias.

| Pieza | Quién puede afirmarla | Respaldo | Tiempo de obtención |
|---|---|---|---|
| Aprobación de la versión final | Cada autor | Respuesta escrita | Días |
| Contribuciones | Cada autor, sobre sí mismo | Matriz confirmada | Días |
| Conflictos | Cada autor | Formulario individual | Días |
| Financiamiento | Responsable del proyecto | Convenio o resolución | Horas a días |
| Aprobación ética o exención | Investigador responsable | Documento del comité | Semanas o meses, y debe ser previa cuando se requiere |
| Disponibilidad de datos | Quien custodia los datos | Licencia, autorización, depósito | Semanas |
| Uso de IA | Quien la usó | Registro de uso | Horas, si se registró; difícil si no |

La última columna contiene la lección operativa: varias piezas tienen plazos de semanas. Un envío se empieza a preparar cuando se empieza el estudio.

### El flujo en cinco etapas

```mermaid
flowchart TD
    A[1. Elegir destino y leer instrucciones vigentes] --> B[2. Recolectar declaraciones por persona]
    B --> C[3. Congelar manuscrito y archivos]
    C --> D[4. Controles cruzados]
    D --> E{Alguna pieza sin respaldo?}
    E -->|Si| F[No se envia: resolver o cambiar plazo]
    E -->|No| G[5. Autorizacion humana y envio]
    G --> H[Guardar manifiesto, acuse y version]
```

Elegir el destino incluye comprobar que sea legítimo. Grudniewicz et al. (2019) proponen una definición de revista depredadora construida por consenso; ante dudas sobre editor, tarifas o revisión, el envío se detiene hasta verificarlas. El [bloque 21](../21-ecosistema-mundial-de-publicacion-cientifica/) trata el ecosistema con más detalle.

### Controles cruzados

Muchos rechazos administrativos y bastantes correcciones posteriores nacen de incoherencias entre piezas que por separado parecían bien. Antes de enviar conviene comprobar al menos esto: que la lista y el orden de autores coincidan en manuscrito, portal y matriz de contribuciones; que toda fuente de financiamiento citada en agradecimientos esté en la declaración; que la relación mencionada en conflictos no contradiga una frase de «sin rol del financiador»; que la versión anonimizada no conserve nombres en metadatos, rutas o agradecimientos cuando la revisión es doble ciego; que los enlaces de datos abran sin tu sesión iniciada; y que la existencia de un preprint esté declarada donde el destino lo pide.

### El papel de la IA y el de la persona

Un asistente puede convertir notas confirmadas en prosa, comparar el paquete contra la lista de requisitos, detectar incoherencias de nombres y proponer una carta más breve. No puede ser la fuente de ningún hecho declarado. Una regla práctica: toda declaración se redacta a partir de una respuesta registrada de una persona, y si esa respuesta no existe, el campo queda como `PENDIENTE` y bloquea el envío. Las políticas editoriales sobre declarar el uso de IA y sobre subir manuscritos a servicios externos difieren; se comprueban en el destino. El acto de enviar, que compromete a todos los autores, lo ejecuta o lo autoriza expresamente una persona.

## Ejemplo trabajado paso a paso

Envío ficticio con tres autoras, A, B y C, a una revista hipotética cuyas instrucciones piden siete piezas.

1. **Extrae los requisitos.** Manuscrito anonimizado, página de título, carta, CRediT, conflictos, ética, disponibilidad de datos. Se anota la URL de las instrucciones y la fecha de consulta.
2. **Abre la matriz de estado.** Siete filas, con columnas pieza, responsable, respaldo y estado.
3. **Recolecta por persona.** A y B devuelven su formulario de conflictos; C declara consultoría para el proveedor evaluado durante el año anterior. Conflictos: 3 de 3 respuestas, una con interés declarado.
4. **Busca el respaldo de ética.** El estudio usa registros administrativos. Existe una carta del comité que concede exención, con número y fecha. La declaración dirá «exención» y no «aprobación».
5. **Resuelve datos.** No hay autorización para publicar los registros. La declaración será: datos no disponibles públicamente por restricción del titular; código y un conjunto sintético depositados. Se prueba el enlace en una ventana sin sesión.
6. **Cuenta el estado.** 6 de 7 piezas listas. Falta que C confirme sus roles CRediT. **No se envía.** C responde al día siguiente: 7 de 7.
7. **Congela y genera manifiesto.** El repositorio incluye un comando para ello: `python3 run.py paper-manifest carpeta-envio` escribe `manifest.json` con sumas SHA-256, y `python3 run.py paper-verify carpeta-envio` comprueba después que nada cambió.
8. **Ejecuta controles cruzados.** Se encuentra el apellido de B en las propiedades del PDF anonimizado. Se corrige, se conserva el manifiesto anterior aparte y se genera uno nuevo.
9. **Redacta la carta.** «Enviamos un análisis de registros administrativos sobre tiempos de espera en tres servicios (diseño observacional). El hallazgo principal es descriptivo y se limita a esos servicios. Informamos que una autora fue consultora del proveedor evaluado durante el año anterior, que existe un preprint y que el manuscrito no está en evaluación en otra revista». Cada frase tiene respaldo en la matriz.
10. **Autoriza y archiva.** Las tres autoras aprueban por escrito la versión identificada; una envía y guarda el acuse.

## Qué sostiene la evidencia y qué no

Que autoría, conflictos, ética y disponibilidad de datos deban declararse es materia de recomendaciones profesionales ampliamente adoptadas, como las del ICMJE, y de políticas de revistas concretas. La existencia y los problemas de revistas depredadoras están documentados (Grudniewicz et al., 2019).

No hay evidencia en esta clase de que un formato de carta aumente la probabilidad de aceptación, y conviene desconfiar de quien lo prometa. Un paquete completo tampoco prueba integridad: todas las casillas pueden estar llenas con afirmaciones falsas. El procedimiento reduce omisiones y deja responsables identificables. Nada de lo anterior es asesoría legal ni sustituye a un comité de ética.

## Ejercicio guiado

Elige una revista real de tu área, abre sus instrucciones para autores y construye la matriz de requisitos con URL y fecha de consulta. No envíes nada: el ejercicio termina en la matriz. Completa [VENUE-CHECKLIST.md](../../templates/VENUE-CHECKLIST.md) y marca qué piezas tardarían más de una semana en tu situación.

## Laboratorio aplicado

Arma un paquete de práctica con un manuscrito sintético: carta, matriz CRediT ficticia, declaraciones y manifiesto. Introduce a propósito tres incoherencias, pásalo a otra persona y comprueba cuántas detecta con tu lista de controles cruzados.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: Faltan dos horas para el cierre, el manuscrito usa entrevistas y no encuentras ningún documento del comité de ética, aunque el primer autor «cree que se pidió». ¿Qué escribes en la declaración de ética y qué haces con el envío?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B23C05.md).

## Producto de evaluación

Paquete de envío de práctica: matriz de requisitos, carta, declaraciones con responsable y respaldo, manifiesto y registro de controles cruzados.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Indica quién puede afirmar cada frase: (a) «Todos los autores aprobaron la versión final»; (b) «El código está disponible en el repositorio enlazado»; (c) «La autora 2 no tiene conflictos de interés».

<details><summary>Solución</summary>

(a) Quien tenga la confirmación escrita de cada autor; la frase depende de esas respuestas. (b) Quien haya abierto el enlace sin sesión iniciada y comprobado el contenido. (c) La autora 2. Otra persona puede transcribir su declaración, pero no originarla.

</details>

**Intermedio.** Revisa este paquete ficticio y encuentra las incoherencias: agradecimientos dice «gracias a la Fundación Norte por su apoyo económico»; financiamiento dice «sin financiamiento externo»; el portal lista cuatro autores y el PDF cinco; la revisión es doble ciego y el enlace al código incluye el usuario personal de la primera autora.

<details><summary>Solución</summary>

Tres problemas. Uno: contradicción entre agradecimientos y financiamiento; se consulta el convenio y se corrige la pieza errónea. Dos: discrepancia de autoría; no se resuelve editando el número que parece sobrar, se pregunta al equipo quién cumple los criterios y se documenta. Tres: el enlace rompe el anonimato; se usa el mecanismo de acceso anónimo que admita el destino. El segundo es el más grave porque puede ocultar autoría omitida u honoraria.

</details>

**Avanzado.** Diseña la línea de tiempo inversa para enviar el 30 de junio un estudio con entrevistas a trabajadores, cuatro coautores de dos instituciones y depósito de datos anonimizados. Indica qué hito no puede recuperarse si se omite.

<details><summary>Solución</summary>

Hacia atrás: 30 de junio, envío; 23 al 29, controles cruzados y aprobación escrita de la versión congelada; hasta el 22, declaraciones individuales y matriz CRediT; mayo, anonimización, evaluación del riesgo de reidentificación y autorización de depósito; marzo y abril, análisis y redacción; antes de la primera entrevista, revisión ética, consentimiento que contemple el depósito de datos y acuerdo entre instituciones. El hito irrecuperable es el último mencionado: una aprobación previa no se obtiene retroactivamente por conveniencia, y un consentimiento que no contempló compartir datos puede impedir el depósito. Los plazos son ilustrativos.

</details>

## Errores frecuentes

- **Redactar declaraciones con una plantilla.** La plantilla produce la frase tranquilizadora, que puede ser falsa en este caso.
- **Dejar la recolección de firmas y respuestas para el último día.** Depende de otras personas y es la parte menos comprimible.
- **Confundir exención ética con aprobación.** Son actos distintos y la declaración debe nombrar el que ocurrió.
- **Prometer datos que no se pueden entregar.** Crea una obligación incumplible y engaña al lector.
- **Seguir editando después de congelar.** La versión aprobada por los coautores deja de ser la enviada.
- **Enviar en paralelo a dos revistas para ganar tiempo.** La mayoría de las políticas editoriales prohíbe el envío simultáneo del mismo trabajo; compruébalo antes de asumir lo contrario.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Requisitos | De memoria | Tomados de las instrucciones | Con URL, fecha de consulta y plazos por pieza |
| Declaraciones | Frases estándar | Basadas en respuestas reales | Cada una con responsable y respaldo |
| Coherencia | No se revisa | Controles cruzados | Controles probados con errores sembrados |
| Trazabilidad | Archivos sueltos | Versión congelada | Manifiesto verificable y acuse archivado |
| Criterio de parada | Envía igual | Bloquea ante pendientes | Propone alternativa de plazo o destino |

## Fuentes de apoyo

- International Committee of Medical Journal Editors. *Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals*. [Sitio oficial](https://www.icmje.org/recommendations/) — Referencia para autoría, conflictos de interés y proceso de envío; lee las secciones de roles de autores y de envío, y comprueba la versión vigente.
- NISO. *CRediT: Contributor Role Taxonomy*. [Sitio oficial](https://credit.niso.org/) — Definición de los roles de contribución usados en la matriz.
- Brand, A., Allen, L., Altman, M., Hlava, M., y Scott, J. (2015). *Beyond authorship: attribution, contribution, collaboration, and credit*. Learned Publishing. [DOI](https://doi.org/10.1087/20150211) — Explica por qué declarar contribuciones además de autoría.
- Grudniewicz, A., et al. (2019). *Predatory journals: no definition, no defence*. Nature. [DOI](https://doi.org/10.1038/d41586-019-03759-y) — Sostiene el control de legitimidad del destino antes de enviar.

## Para seguir

- [B23C03 — Revisión editorial, defensa y respuesta a pares](B23C03-revision-editorial-defensa-y-respuesta-a-pares.md): qué ocurre después del envío.
- [B23C04 — Título, resumen y palabras clave](B23C04-titulo-resumen-y-palabras-clave.md): las piezas que verá primero quien edita.
- [B22C01 — ORCID, DOI y afiliación](../22-identidad-reputacion-y-trayectoria-cientifica/B22C01-orcid-doi-y-afiliacion.md): identificadores que pide el portal.
- [Solución orientativa de esta clase](../../solutions/B23C05.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B23C04 · Título, resumen y palabras clave](B23C04-titulo-resumen-y-palabras-clave.md) | [Bloque 23](README.md) · [Índice](../INDEX.md) | [B24C01 · Credenciales, microcredenciales y evidencia →](../24-reconocimiento-academico-basado-en-contribuciones/B24C01-credenciales-microcredenciales-y-evidencia.md) |
<!-- /nav -->
