<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B22C01 · ORCID, DOI y afiliación](B22C01-orcid-doi-y-afiliacion.md) | [Bloque 22](README.md) · [Índice](../INDEX.md) | [B22C03 · Ciencia como trayectoria acumulativa →](B22C03-ciencia-como-trayectoria-acumulativa.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B22C02 — Portafolio, contribuciones y trayectoria

Bloque: Identidad, reputación y trayectoria científica. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Documentar resultados rastreables y evolución. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Portafolio: conjunto organizado de evidencias; contribución: trabajo atribuible a la persona; versión: estado determinado de un artefacto.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un repositorio con seis mil commits no prueba por sí solo originalidad. Una release con hipótesis, benchmark, fuentes, pruebas y revisión describe mejor un aporte.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Escalera de seis niveles de evidencia de una contribución, de declaración a réplica independiente](../../assets/diagramas/clases/B22C02.svg)

## Caso de apertura

Dos personas postulan a la misma beca de investigación aplicada (caso ficticio). Valentina entrega un enlace a su perfil: 31 repositorios, 6.200 commits en dos años y un gráfico de actividad casi sin huecos. Andrés entrega tres páginas: un benchmark de 180 casos que construyó, un error que encontró en una biblioteca de evaluación con el parche aceptado y un informe donde refuta su propia hipótesis inicial.

Integras el comité y tienes doce minutos por postulación. El perfil de Valentina podría esconder un trabajo excelente que no supo mostrar, o miles de commits generados por un agente. Las tres páginas de Andrés podrían estar infladas. Tienes que decidir qué abres primero, qué le preguntas a cada uno y qué afirmación sobre su contribución estarías dispuesto a firmar en el acta.

## Conceptos clave en detalle

**1. Portafolio.** Selección organizada de evidencias con un argumento sobre qué demuestran. *Definición operacional:* cada pieza tiene afirmación, artefacto, versión y límite. *Contraejemplo:* el listado cronológico de todo lo que alguien hizo.

**2. Contribución.** Parte de un trabajo atribuible a una persona. *Definición operacional:* se puede completar «hice X, se comprueba en Y, sin esto faltaría Z». *Contraejemplo:* «participé en el proyecto».

**3. Actividad.** Volumen observable de acciones. *Definición operacional:* commits, archivos, horas, mensajes en un periodo. *Contraejemplo:* la corrección de una línea que invalida un resultado publicado es poca actividad y puede ser mucho aporte.

**4. Trazabilidad.** Posibilidad de ir de la afirmación a la evidencia y de vuelta. *Definición operacional:* un tercero llega en pocos minutos al artefacto exacto que la sostiene. *Contraejemplo:* una captura de pantalla de un resultado sin código ni fecha.

**5. Rol de contribución.** Tipo de trabajo realizado dentro de un producto colectivo. *Definición operacional:* se describe con un vocabulario compartido, como los 14 roles de CRediT, y se acompaña de qué se hizo en concreto. *Contraejemplo:* el orden de firma, que se interpreta de forma distinta según la disciplina.

## Desarrollo

### Una escala de evidencia

No toda prueba de un aporte vale igual. Una escalera útil, de menor a mayor exigencia:

| Nivel | Evidencia | Pregunta que deja abierta |
|---|---|---|
| 0 | Declaración propia | ¿Ocurrió? |
| 1 | Artefacto existente | ¿Lo hizo esta persona? |
| 2 | Historial atribuible | ¿Funciona? |
| 3 | Verificación ejecutable | ¿Importa fuera de su entorno? |
| 4 | Revisión o uso por terceros | ¿Se mantiene con otros datos y en el tiempo? |
| 5 | Réplica independiente | ¿Hasta dónde generaliza? |

La escalera es un instrumento de esta clase, no un estándar. Sirve para ubicar cada pieza y para saber cuál es el siguiente paso barato.

### Roles en trabajo colectivo

CRediT nació para hacer visible lo que la lista de autores oculta (Allen et al., 2014; Brand et al., 2015). Al usarlo en un portafolio, combina rol y hecho: no basta «Software», conviene «Software: implementé el muestreador estratificado (PR enlazado); el modelo base es de otra persona». Tener un rol descrito no decide por sí solo si corresponde autoría; esa es otra conversación, con sus propios criterios.

### Trabajo asistido por IA

Cuando un agente produce buena parte del código o del texto, el historial deja de ser un buen indicio de autoría intelectual. Lo que sigue siendo atribuible y comprobable son las decisiones: qué pregunta se eligió, qué se rechazó, qué prueba se diseñó, qué error se detectó. Conviene que la ficha tenga un campo fijo, «asistencia utilizada y qué verifiqué yo», y que la persona pueda defender la pieza oralmente sin la herramienta.

### Seleccionar es parte del trabajo

Un portafolio de tres piezas fuertes comunica más que uno de treinta, pero la selección introduce su propio sesgo: se muestran los éxitos. Dos antídotos: incluir al menos un resultado negativo o una corrección propia, y declarar el universo del que se seleccionó («tres de once experimentos; los otros ocho están listados en el anexo»).

## Ejemplo trabajado paso a paso

Convertimos un proyecto de Andrés en ficha. Cifras **sintéticas**.

1. **Afirmación inicial.** «Mi evaluador detecta alucinaciones en resúmenes con 94 % de exactitud».
2. **Localizar el dato.** 169 aciertos en 180 casos: 169/180 = 93,9 %. La cifra es correcta.
3. **Buscar la línea base.** En el conjunto, 153 de 180 resúmenes no tienen alucinación. Responder siempre «sin alucinación» da 153/180 = 85,0 %.
4. **Mirar lo que importa.** De los 27 casos con alucinación, el evaluador detecta 19: sensibilidad 19/27 = 70,4 %. Deja pasar 8.
5. **Reescribir la afirmación.** «Sobre 180 casos que etiqueté, el evaluador detecta 19 de 27 alucinaciones (70 %), con 93,9 % de exactitud global frente a 85 % de una línea base trivial».
6. **Vincular evidencia.** Dataset v1.0, script con etiqueta `v0.4`, orden de ejecución y salida guardada. Nivel 3 de la escalera.
7. **Declarar rol y ayuda.** Conceptualización, curación de datos y validación propias; un asistente escribió parte del código de informes, revisado línea a línea.
8. **Declarar límite y siguiente paso.** Etiquetado por una sola persona; para subir a nivel 4, un segundo anotador sobre 50 casos.

La ficha resultante es menos impresionante que la frase inicial y mucho más difícil de desmontar.

## Qué sostiene la evidencia y qué no

**Se sostiene:** que existen taxonomías y políticas editoriales orientadas a transparentar contribuciones (McNutt et al., 2018) y que el orden de autoría por sí solo informa mal sobre quién hizo qué.

**Se sostiene con matices:** que documentar contribuciones mejora la evaluación de personas. Aporta información; su efecto depende de que quien evalúa la lea y de que sea veraz.

**No se sostiene:** que exista una conversión fiable desde métricas de actividad a calidad u originalidad.

**Queda abierto:** cómo atribuir y valorar contribuciones cuando personas y agentes iteran juntos sobre el mismo artefacto durante meses.

## Ejercicio guiado

Convierte un proyecto propio en ficha de investigación: antecedentes, método, resultados, código, licencia, limitaciones y estado de revisión.

## Laboratorio aplicado

Prioriza evidencias por calidad y trazabilidad. Describe tres contribuciones que podrías demostrar, no solo declarar.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Qué pesa más en este sistema: número de archivos o evidencia de aporte?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B22C02.md).

## Producto de evaluación

Tres fichas de portafolio con referencias verificadas.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Ubica en la escalera de 0 a 5: (a) «soy experta en evaluación de modelos»; (b) un notebook en un repositorio propio que nadie más ha ejecutado, sin historial; (c) un parche revisado y aceptado por quienes mantienen una biblioteca.

<details><summary>Solución</summary>

(a) Nivel 0: declaración. (b) Nivel 1: el artefacto existe, pero faltan atribución verificable y prueba de funcionamiento. (c) Nivel 4: hubo revisión por terceros. No implica nivel 5, porque aceptar un parche no es replicar un hallazgo.

</details>

**Ejercicio 2 (intermedio).** Un clasificador de plagio informa 96 % de exactitud sobre 500 textos, de los que 20 son plagio; detecta 5 de esos 20 y no marca ningún texto legítimo. Reescribe la línea de resultados para una ficha.

<details><summary>Solución</summary>

Aciertos: 5 + 480 = 485, es decir, 97 %. El 96 % declarado no coincide con los conteos y hay que aclararlo antes de publicar nada. Además, decir siempre «no plagio» daría 480/500 = 96 %. Línea posible: «detecta 5 de 20 casos de plagio (25 %) sin falsos positivos en 480 textos legítimos; la exactitud global (97 %) apenas supera la línea base trivial (96 %)».

</details>

**Ejercicio 3 (avanzado).** Diseña una entrevista de diez minutos que permita distinguir a quien dirigió intelectualmente un proyecto asistido por agentes de quien solo lo lanzó. Cuatro preguntas, con la señal que buscas en cada una.

<details><summary>Solución</summary>

(1) «¿Qué propuso la herramienta y rechazaste?»: se busca un caso concreto con razón técnica. (2) «¿Qué resultado te haría retirar tu conclusión?»: se busca una condición de refutación. (3) «Abre esta función y dime qué pasa si la entrada llega vacía»: se busca comprensión operativa del artefacto. (4) «¿Qué parte no verificaste?»: se busca conocimiento de los propios límites. Ninguna respuesta aislada es concluyente y el formato debe admitir adaptaciones de accesibilidad e idioma.

</details>

## Errores frecuentes

- **Mostrar actividad en lugar de afirmaciones.** El lector tiene que inferir el aporte, y suele inferir mal.
- **Informar exactitud sin línea base.** Con clases desbalanceadas, una cifra alta puede no significar nada.
- **Escribir «hicimos» donde se evalúa a una persona.** Separa el rol propio y da crédito explícito al ajeno.
- **Ocultar la asistencia de IA.** Si se descubre después, contamina la credibilidad de todas las piezas.
- **Enlazar a la rama principal.** El artefacto cambia; enlaza a una versión fija.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Afirmación | Genérica | Específica y medible | Incluye línea base y límite |
| Atribución | «Participé» | Rol y hecho concreto | Crédito explícito a terceros y herramientas |
| Trazabilidad | Sin enlaces | Artefacto y versión | Un tercero reproduce en minutos |
| Selección | Todo o solo éxitos | Tres piezas justificadas | Incluye resultado negativo y universo |
| Evolución | Foto fija | Versiones fechadas | Muestra una corrección propia |

## Fuentes de apoyo

- Allen, Scott, Brand, Hlava y Altman (2014). *Publishing: Credit where credit is due*. Nature. [doi:10.1038/508312a](https://doi.org/10.1038/508312a) — Motivación de una taxonomía de contribuciones.
- Brand, Allen, Altman, Hlava y Scott (2015). *Beyond authorship: attribution, contribution, collaboration, and credit*. Learned Publishing. [doi:10.1087/20150211](https://doi.org/10.1087/20150211) — Desarrollo de CRediT; lee la descripción de roles.
- McNutt et al. (2018). *Transparency in authors' contributions and responsibilities to promote integrity in scientific publication*. PNAS. [doi:10.1073/pnas.1715374115](https://doi.org/10.1073/pnas.1715374115) — Relación entre roles, autoría y responsabilidad.
- NISO. *CRediT: Contributor Role Taxonomy*. [Página oficial](https://credit.niso.org/) — Los 14 roles y sus definiciones vigentes.

## Para seguir

- [B22C03 — Ciencia como trayectoria acumulativa](B22C03-ciencia-como-trayectoria-acumulativa.md): cómo encadenar contribuciones en el tiempo.
- [B24C03 — Escala alternativa de aportes científicos](../24-reconocimiento-academico-basado-en-contribuciones/B24C03-escala-alternativa-de-aportes-cientificos.md): otra forma de graduar aportes.
- [B29C01 — Autoría y roles de contribución](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C01-autoria-y-roles-de-contribucion.md): cuándo un rol implica autoría.

## Lecturas y fuentes de partida

- [NISO, Contributor Role Taxonomy](https://credit.niso.org/). Consulta la sección aplicable y registra su vigencia.
- [ORCID, What is an ORCID iD?](https://support.orcid.org/hc/en-us/articles/360006897334-What-is-an-ORCID-iD-and-how-do-I-use-it). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B22C01 · ORCID, DOI y afiliación](B22C01-orcid-doi-y-afiliacion.md) | [Bloque 22](README.md) · [Índice](../INDEX.md) | [B22C03 · Ciencia como trayectoria acumulativa →](B22C03-ciencia-como-trayectoria-acumulativa.md) |
<!-- /nav -->
