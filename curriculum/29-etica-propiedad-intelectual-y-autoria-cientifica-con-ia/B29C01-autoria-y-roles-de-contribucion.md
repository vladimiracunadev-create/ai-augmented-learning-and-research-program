<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B28C04 · Evaluación de agentes de investigación](../28-agentes-de-investigacion-revision-y-publicacion/B28C04-evaluacion-de-agentes-de-investigacion.md) | [Bloque 29](README.md) · [Índice](../INDEX.md) | [B29C02 · Licencias, derechos, privacidad y permisos →](B29C02-licencias-derechos-privacidad-y-permisos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B29C01 — Autoría y roles de contribución

Bloque: Ética, propiedad intelectual y autoría científica con IA. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Declarar responsabilidades humanas de una investigación. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Autoría: atribución con responsabilidad según reglas editoriales; CRediT: taxonomía de 14 roles de contribución; agradecimiento: reconocimiento sin afirmar autoría.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Una colaboradora puede desarrollar software y validar el método; si cumple criterios editoriales y acepta responsabilidad podrá incluirse en autoría. La IA no es coautora responsable.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Cuatro aportantes del caso ficticio clasificados en autoría, agradecimiento o declaración según roles y criterios](../../assets/diagramas/clases/B29C01.svg)

## Caso de apertura

Un equipo termina un manuscrito (caso ficticio). Ana diseñó el protocolo. Bruno programó el análisis y encontró el defecto que invalidaba la primera versión. Carla dirige el grupo, consiguió el dinero y no ha leído el texto. Diego etiquetó 6.000 celdas y no sabe que hay manuscrito. Un asistente de IA redactó un borrador de la discusión.

Carla pide firmar, Bruno no aparece porque «programar es soporte» y alguien propone poner al modelo como coautor «para ser transparentes». Debes decirle a una persona con poder que conseguir fondos no basta, reconocer a otra sin poder y declarar la IA sin atribuirle responsabilidad.

## Conceptos clave en detalle

**Autoría.** Atribución pública de una obra junto con la obligación de responder por ella. *Definición operacional:* una persona figura como autora si cumple los criterios escritos del canal de publicación; muchas revistas biomédicas siguen los de ICMJE, que combinan contribución sustantiva, participación en la redacción o revisión crítica, aprobación de la versión final y disposición a responder por el trabajo (comprueba el texto vigente del canal). *Contraejemplo:* Carla, si solo aportó financiamiento y no leyó el manuscrito, no los cumple aunque dirija el grupo.

**Rol de contribución.** Descripción de qué tarea realizó cada persona. *Definición operacional:* un par (persona, rol CRediT) respaldado por una evidencia localizable: un commit, un protocolo fechado, un acta, un archivo. *Contraejemplo:* «todos hicieron de todo» no es una declaración de roles, porque no permite saber a quién preguntar cuando aparece un error en la figura 3.

**Agradecimiento.** Reconocimiento de un aporte que no alcanza para autoría o cuyo autor no asume responsabilidad por el conjunto. *Definición operacional:* mención nominal, con el aporte descrito y con consentimiento de la persona mencionada. *Contraejemplo:* agradecer a Bruno por «apoyo técnico» después de que diseñara y validara el análisis central es degradar una autoría posible a cortesía.

**Declaración de asistencia de IA.** Registro de qué hizo una herramienta generativa y qué comprobó una persona. *Definición operacional:* herramienta, versión o fecha, tarea, material de entrada, verificación realizada y responsable humano. *Contraejemplo:* «se usó IA para mejorar el texto» es insuficiente si la herramienta propuso un análisis que terminó en los resultados.

## Desarrollo

### Dos preguntas distintas: qué hiciste y por qué respondes

CRediT contesta la primera. Sus 14 roles son: conceptualización, curación de datos, análisis formal, adquisición de financiamiento, investigación, metodología, administración del proyecto, recursos, software, supervisión, validación, visualización, redacción del borrador original y redacción (revisión y edición). Los criterios de autoría contestan la segunda. Cruzar ambas preguntas produce cuatro casos:

| | Cumple criterios de autoría | No los cumple |
|---|---|---|
| **Tiene roles documentados** | Autoría con roles (Ana, Bruno) | Agradecimiento con roles (quizá Diego) |
| **No tiene roles documentados** | Contradicción: falta evidencia o sobra el nombre | Fuera de la página |

«Adquisición de financiamiento» es un rol CRediT legítimo. Por eso Carla puede aparecer con un rol y, aun así, no ser autora. Quien lee la taxonomía como una lista de méritos suficientes comete exactamente el error que la prueba de autonomía de esta clase te pide razonar.

### El procedimiento: acordar antes, revisar después

Los conflictos de autoría son baratos al inicio y caros al final, porque al final ya hay expectativas, plazos y relaciones de poder. Un procedimiento mínimo tiene cuatro momentos: (1) al abrir el proyecto, un acuerdo escrito que diga qué criterio se usará y cómo se resolverán cambios; (2) durante el trabajo, un registro de contribuciones con evidencia; (3) antes del envío, una revisión de la lista contra el registro y contra la política del canal; (4) después, un camino para corregir omisiones mediante fe de erratas o el mecanismo que el canal prevea.

### Dónde entra la IA

Un sistema generativo no puede aprobar una versión en nombre propio, declarar conflictos ni responder a una acusación. Como la autoría une crédito y responsabilidad, falla la segunda mitad. A las personas les quedan dos obligaciones: declarar el uso según la política vigente del canal y verificar lo producido.

## Ejemplo trabajado paso a paso

Se resuelve el caso de apertura. Todos los datos son ficticios; los criterios aplicados son los cuatro de tipo ICMJE mencionados arriba.

1. **Inventario de aportes con evidencia.** Ana: protocolo fechado y manual de etiquetado. Bruno: 214 commits y el informe del defecto. Carla: resolución de financiamiento. Diego: 6.000 etiquetas con bitácora. Asistente: historial de sesiones exportado.
2. **Traducción a roles.** Ana: conceptualización, metodología, redacción. Bruno: software, análisis formal, validación. Carla: adquisición de financiamiento. Diego: investigación y curación de datos. La herramienta no recibe roles: va a la declaración de uso.
3. **Prueba de criterios.** Ana cumple los cuatro. Bruno cumple el primero; no se le ha dado el manuscrito, de modo que se le invita a revisarlo, aprobarlo y aceptar responder. Carla falla contribución intelectual al manuscrito, revisión y, por ahora, aprobación. Diego ejecutó un manual ajeno: con lo conocido, no alcanza contribución sustantiva de diseño o interpretación.
4. **Consulta.** Bruno acepta y corrige dos párrafos del método. Diego acepta ser agradecido por su nombre. Carla es informada por escrito del criterio.
5. **Lista y roles.** Autores: Ana, Bruno. Agradecimientos: Diego (etiquetado y curación de 6.000 celdas); financiamiento declarado en su sección, con la responsable de la adquisición.
6. **Declaración de IA.** «Se usó un asistente generativo (versión y fechas en el anexo) para un primer borrador de la discusión y para proponer dos análisis de robustez. Bruno implementó y verificó ambos análisis; Ana reescribió la discusión y comprobó cada referencia. Los autores responden por el contenido».
7. **Prueba de cierre.** Para cada resultado principal se pregunta: ¿quién contesta si está mal? Tablas 1 a 3: Bruno. Pregunta y conclusiones: Ana. Ninguna celda queda con la respuesta «la herramienta».

## Qué sostiene la evidencia y qué no

**Sostiene** que declarar contribuciones por rol es viable y que CRediT se diseñó para complementar una lista de firmas que informa poco sobre el trabajo de cada persona (Brand et al., 2015).

**No sostiene** que esas declaraciones sean veraces por existir, que la suma de roles mida el valor de una persona ni que haya un umbral universal de autoría. Tampoco permite inferir desde un texto terminado qué parte produjo una IA.

## Ejercicio guiado

Completa declaración de CRediT y registro de asistencia. Verifica política de IA y autoría del canal elegido.

## Laboratorio aplicado

Explica diferencias entre conceptualización, metodología, software, análisis, curación, validación y redacción. Pide consentimiento antes de atribuir a personas.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿CRediT determina automáticamente quién debe ser autor?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B29C01.md).

## Producto de evaluación

Declaración de contribuciones y uso IA.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Asigna el rol o roles CRediT más adecuados: (a) una persona escribe el diccionario de variables y elimina registros duplicados dejando bitácora; (b) otra vuelve a ejecutar el análisis en un computador limpio para comprobar que salen las mismas tablas; (c) otra produce las cuatro figuras del artículo.

<details><summary>Solución</summary>

(a) Curación de datos. (b) Validación: su objeto es comprobar la reproducibilidad de resultados; no es análisis formal si no decidió ni aplicó el modelo por primera vez. (c) Visualización. Ninguna de las tres asignaciones decide por sí sola si la persona es autora: falta aplicar los criterios del canal.

</details>

**Ejercicio 2 (intermedio).** Un preprint ficticio incluye esta frase: «Los autores agradecen a L. M. por su ayuda con la estadística». Al revisar el repositorio, descubres que L. M. eligió el modelo, escribió el 90 % del código de análisis y redactó la sección de resultados. Escribe qué comprobarías y en qué orden, antes de proponer un cambio.

<details><summary>Solución</summary>

Primero, hablar con L. M. en privado: puede haber un acuerdo o una razón para no figurar que desconoces. Segundo, verificar la evidencia (historial, borradores) sin difundirla. Tercero, leer el criterio de autoría acordado y el del canal. Cuarto, comprobar si se le ofreció revisar y aprobar la versión. Quinto, si califica y quiere figurar, preparar una nueva versión del preprint con nota de cambio en la autoría y con el consentimiento de todos los autores; si hay desacuerdo, llevarlo a la instancia prevista. No corresponde editar la lista unilateralmente ni acusar en público antes de oír a las partes.

</details>

**Ejercicio 3 (avanzado).** Diseña en cinco líneas una regla de autoría para un software científico abierto con 40 contribuyentes, que no use el número de commits como umbral ni congele la lista del primer artículo.

<details><summary>Solución</summary>

(1) Cada artículo cubre una ventana desde la versión mayor anterior. (2) Los commits sirven para descubrir candidatos, nunca para decidir. (3) Es autora quien aportó sustancia en la ventana, revisa, aprueba y acepta responder. (4) El resto figura, con consentimiento, como contribuyente del software. (5) La lista se publica en borrador, con plazo de objeción ante personas sin interés directo.

</details>

## Errores frecuentes

- **Tratar CRediT como criterio de autoría.** La taxonomía describe tareas, incluida la obtención de fondos; derivar firmas de ella convierte en autor a quien no responde por el trabajo.
- **Usar esfuerzo medible como sustituto de contribución.** Horas y commits se cuentan fácil, por eso tientan; no capturan quién tomó la decisión que hizo válido el resultado.
- **Nombrar sin consentimiento.** Incluso un agradecimiento puede sugerir que la persona respalda las conclusiones o revelar su participación en un tema sensible.
- **Poner a la IA como coautora para ser transparente.** Confunde declarar un medio con asignar responsabilidad. La transparencia se logra en la declaración de uso.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Separación entre rol y autoría | Deduce firmas desde CRediT | Aplica criterios del canal aparte de los roles | Resuelve un caso límite y documenta el desacuerdo |
| Evidencia de contribuciones | Roles de memoria | Cada rol con una evidencia localizable | Otra persona reconstruye la matriz desde los registros |
| Consentimiento | No se consultó | Consulta registrada a cada persona nombrada | Incluye vía de objeción y de corrección posterior |
| Declaración de IA | Ausente o genérica | Herramienta, tarea y verificación humana | Vincula cada salida usada con su comprobación |

## Fuentes de apoyo

- Brand, A., Allen, L., Altman, M., Hlava, M. y Scott, J. (2015). *Beyond authorship: attribution, contribution, collaboration, and credit*. Learned Publishing. [DOI](https://doi.org/10.1087/20150211) — Explica para qué se creó CRediT; lee la presentación de la taxonomía antes del ejemplo trabajado.
- Allen, L., Scott, J., Brand, A., Hlava, M. y Altman, M. (2014). *Publishing: Credit where credit is due*. Nature. [DOI](https://doi.org/10.1038/508312a) — Texto breve sobre por qué la lista de firmas no basta para describir contribuciones; apoya la separación entre rol y autoría.
- ICMJE (página vigente; comprueba la fecha). *Defining the Role of Authors and Contributors*. International Committee of Medical Journal Editors. [Página oficial](https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html) — Criterios de autoría y tratamiento de herramientas de IA; lee ambos apartados y contrástalos con la política de tu canal.

## Para seguir

- [B14C01 — Integridad, autoría y datos](../14-etica-seguridad-y-gobernanza/B14C01-integridad-autoria-y-datos.md).
- [B29C03 — Fraude científico, conflicto y corrección](B29C03-fraude-cientifico-conflicto-y-correccion.md).
- Plantillas de trabajo: [roles de contribución](../../templates/CONTRIBUTOR-ROLES.md) y [declaración de uso de IA](../../templates/AI-DISCLOSURE.md).

## Lecturas y fuentes de partida

- [NISO, Contributor Role Taxonomy](https://credit.niso.org/). Consulta la sección aplicable y registra su vigencia.
- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B28C04 · Evaluación de agentes de investigación](../28-agentes-de-investigacion-revision-y-publicacion/B28C04-evaluacion-de-agentes-de-investigacion.md) | [Bloque 29](README.md) · [Índice](../INDEX.md) | [B29C02 · Licencias, derechos, privacidad y permisos →](B29C02-licencias-derechos-privacidad-y-permisos.md) |
<!-- /nav -->
