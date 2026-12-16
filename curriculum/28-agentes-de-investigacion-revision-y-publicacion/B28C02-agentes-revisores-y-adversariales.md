<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B28C01 · Orquestación multiagente y contratos](B28C01-orquestacion-multiagente-y-contratos.md) | [Bloque 28](README.md) · [Índice](../INDEX.md) | [B28C03 · Seguridad y publicación supervisada →](B28C03-seguridad-y-publicacion-supervisada.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B28C02 — Agentes revisores y adversariales

Bloque: Agentes de investigación, revisión y publicación. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Evaluar métodos, estadísticas, fuentes y reproducibilidad. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Crítica adversarial: buscar fallas de manera deliberada; independencia: ausencia de intereses o errores compartidos; severidad: efecto del problema sobre una conclusión.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

El perfil estadístico encuentra que comparar medias sin igual dificultad no prueba aceleración. El verificador registra que la cita existe pero no respalda la afirmación.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Calibración sintética de un agente revisor: 70 por ciento de cobertura global oculta 33 por ciento en errores bloqueantes](../../assets/diagramas/clases/B28C02.svg)

## Caso de apertura

Le pides a un agente adversarial que ataque tu manuscrito antes de enviarlo (caso ficticio). Devuelve 34 objeciones en dos minutos. Entre ellas: «la muestra podría ser mayor», «falta discutir implicaciones culturales», «considerar un enfoque bayesiano» y, en el puesto 27, «el grupo con IA resolvió la versión B de la prueba y el grupo control la versión A». Esta última, si es cierta, invalida la conclusión principal.

Tienes seis horas de trabajo disponibles antes del envío. Responder a las 34 con un párrafo cada una consumiría el tiempo y produciría un manuscrito lleno de matices defensivos, con el problema de la prueba intacto. Ignorar la lista porque la mayoría es ruido te haría perder el hallazgo 27. La decisión difícil es de triaje: cómo convertir una lista de críticas en un orden de acciones, quién comprueba que cada crítica sea cierta y qué haces cuando la corrección correcta es retirar la conclusión.

## Conceptos clave en detalle

**Crítica adversarial.** *Definición:* revisión cuyo objetivo explícito es encontrar razones por las que la conclusión podría ser falsa. *Definición operacional:* cada hallazgo nombra la afirmación atacada y la observación que decidiría si el ataque prospera. *Contraejemplo:* «el texto podría ser más claro» puede ser útil, pero no es adversarial: ninguna conclusión cae.

**Severidad.** *Definición:* efecto que tendría el problema sobre la conclusión si fuera cierto. *Definición operacional:* bloqueante si la conclusión principal no se sostiene; mayor si cambia su alcance o magnitud; menor si no altera lo que se concluye. *Contraejemplo:* una errata llamativa en el título es muy visible y de severidad menor.

**Evidencia del hallazgo.** *Definición:* aquello que permite a un tercero comprobar que el problema existe. *Definición operacional:* cita textual con localizador, recálculo, caso límite ejecutado o fuente abierta. *Contraejemplo:* «la estadística parece incorrecta» es una sospecha, y su estado inicial debe ser `por comprobar`.

**Falso hallazgo.** *Definición:* problema informado que no existe en el trabajo. *Definición operacional:* al seguir su localizador o rehacer el cálculo, la condición alegada no se da. *Contraejemplo:* un problema real que decides no corregir por alcance es un hallazgo aceptado sin acción, no un falso hallazgo.

**Precisión y cobertura de un revisor.** *Definición:* la primera es la proporción de sus hallazgos que son reales; la segunda, la proporción de los problemas existentes que encuentra. *Definición operacional:* se miden sobre un documento con errores sembrados y conocidos de antemano. *Contraejemplo:* contar el número de objeciones no mide ninguna de las dos.

**Aprobación ética.** *Definición:* decisión de un órgano o autoridad competente sobre la admisibilidad de una investigación conforme a normas aplicables. *Definición operacional:* existe un acto identificable, con emisor, fecha y alcance. *Contraejemplo:* la frase «no detecto problemas éticos» escrita por un modelo no tiene emisor competente ni efecto alguno.

## Desarrollo

### Cuatro lentes, cuatro pruebas

Un revisor genérico produce críticas genéricas. Rinde más dar a cada pasada una lente y una prueba asociada.

| Lente | Pregunta de ataque | Prueba que la decide | Ejemplo de hallazgo bloqueante |
|---|---|---|---|
| Método | ¿Qué otra cosa difería entre los grupos? | Leer el procedimiento de asignación y aplicación | Versiones distintas de la prueba |
| Estadística | ¿Sobrevive el resultado al recálculo? | Rehacer la cifra desde los datos | La media informada incluye filas duplicadas |
| Fuentes | ¿Dice la fuente lo que se le atribuye? | Abrirla en el localizador | El apoyo central midió otra variable |
| Reproducibilidad | ¿Puedo obtenerlo yo? | Ejecutar en carpeta limpia | Falta el archivo de entrada del análisis |

Los perfiles `methodology-reviewer`, `statistics-reviewer`, `citation-auditor` y `reproducibility-reviewer` de `agents/` sirven como punto de partida para cada lente, en uso manual.

### De la lista al orden de trabajo

El orden de atención sale de dos preguntas: qué severidad tendría el hallazgo y cuánto cuesta comprobarlo.

```mermaid
flowchart TD
    A[Hallazgo] --> B{¿Tiene localizador o prueba posible?}
    B -->|No| C[Devolver: reformular o descartar]
    B -->|Sí| D[Comprobar que sea cierto]
    D -->|No se da| E[falso: registrar y cerrar]
    D -->|Se da| F{¿Cae la conclusión principal?}
    F -->|Sí| G[bloqueante: corregir o retirar la conclusión]
    F -->|Cambia alcance o magnitud| H[mayor: corregir antes de entregar]
    F -->|No| I[menor: corregir si cabe]
```

Observa que la severidad definitiva se asigna después de comprobar. Ordenar antes por la gravedad que anuncia el propio revisor premia la redacción alarmante.

### Comparaciones que no comparan

El ejemplo razonado de la clase es un patrón frecuente. Una diferencia de medias entre dos condiciones solo informa sobre la condición si lo demás es comparable: dificultad de la tarea, tiempo disponible, conocimiento previo, quién corrigió. Si el grupo asistido resolvió ítems más fáciles, la diferencia puede ser enteramente de la prueba. La corrección rara vez es estadística a posteriori: con la versión de prueba perfectamente alineada con el grupo, ningún ajuste separa ambos efectos. Hay que recoger datos con versiones cruzadas o retirar la afirmación.

### Calibrar al revisor antes de fiarte

Antes de usar un agente revisor sobre trabajo real, dale un documento en el que sembraste errores conocidos, de distinta severidad, y mide precisión y cobertura. Liang et al. (2024) compararon comentarios generados por un modelo de lenguaje con los de revisores humanos sobre artículos científicos y discuten tanto su utilidad como sus limitaciones, entre ellas la tendencia hacia observaciones poco específicas. Tu propia calibración sigue siendo necesaria: el rendimiento en tu área, con tus documentos y tu versión del modelo, es lo que importa.

### Responder sin ocultar

Para cada hallazgo cierto hay cuatro respuestas honestas: corregir, acotar la conclusión, retirarla o mantenerla explicando por qué el problema no la afecta, con evidencia. Hay respuestas deshonestas que se parecen a ellas: mover el análisis desfavorable a un apéndice sin mencionarlo, cambiar la variable principal después de la crítica sin decirlo o excluir los casos que generan el problema. La regla operativa es que el registro de revisión conserve el estado anterior, la acción y el resultado nuevo, aunque sea peor.

## Ejemplo trabajado paso a paso

Calibración **sintética** de un agente revisor.

1. Prepara un manuscrito de prueba y siembra 10 errores conocidos: 3 bloqueantes, 4 mayores y 3 menores. Anótalos antes de ejecutar nada.
2. Pide la revisión. El agente devuelve 16 hallazgos.
3. Comprueba uno a uno contra el documento. Resultado supuesto: 7 corresponden a errores sembrados distintos, 1 es un problema real que no habías sembrado, 8 son falsos o no comprobables.
4. Calcula la precisión: 8 hallazgos reales de 16, es decir 50 %.
5. Calcula la cobertura sobre los sembrados: 7 de 10, 70 %. El problema no sembrado no entra en este denominador.
6. Desagrega por severidad. Supón que encontró 1 de 3 bloqueantes, 3 de 4 mayores y 3 de 3 menores (1 + 3 + 3 = 7). La cobertura en bloqueantes es 33,3 %.
7. Interpreta: el 70 % global sonaba aceptable y ocultaba que se le escaparon dos de los tres errores que habrían invalidado el trabajo. Para decidir si confiar, la fila relevante es la de bloqueantes.
8. Estima el costo: a 10 minutos por hallazgo, comprobar los 16 cuesta 160 minutos, de los cuales 80 se fueron en los 8 que no eran nada.
9. Decide el uso: admitir a este agente como generador de candidatos, mantener revisión humana completa de método para bloqueantes y repetir la calibración si cambia el modelo o el prompt.

## Qué sostiene la evidencia y qué no

**Sostiene** que los modelos de lenguaje pueden producir comentarios de revisión que se solapan en parte con los de revisores humanos y que algunas personas autoras los encuentran útiles (Liang et al., 2024). **Sostiene** que la calibración con errores sembrados permite estimar precisión y cobertura para un uso concreto.

**No sostiene** que la ausencia de hallazgos indique ausencia de problemas. **No sostiene** que un solapamiento con comentarios humanos equivalga a detectar los errores que importan, ni que un modelo pueda otorgar una aprobación ética: eso corresponde a la autoridad competente según la normativa aplicable.

**Queda abierto** cómo afecta a largo plazo usar revisores automáticos a la habilidad crítica de quien escribe. Si siempre recibes la lista hecha, puede que dejes de construirla; por eso la prueba de autonomía de esta clase se hace sin IA.

## Ejercicio guiado

Completa matriz de hallazgos con severidad, evidencia, acción y estado. Ejecuta prueba de caso límite y contraste de fuentes.

## Laboratorio aplicado

Prioriza dos fallos bloqueantes y una mejora menor, redacta respuesta sin ocultar los datos.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Un revisor IA puede dar una aprobación ética válida?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B28C02.md).

## Producto de evaluación

Registro de revisión y correcciones.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Asigna severidad, suponiendo que los cuatro hallazgos son ciertos y que la conclusión principal es «la intervención mejora la retención a 30 días»: (a) la figura 2 no tiene unidades en el eje; (b) la medición a 30 días solo se hizo en el grupo de intervención; (c) la muestra proviene de un único curso; (d) la bibliografía tiene dos entradas duplicadas.

<details><summary>Solución</summary>

(a) Menor, salvo que la falta de unidades impida leer el resultado principal. (b) Bloqueante: sin medición en el grupo de comparación no hay mejora relativa que afirmar. (c) Mayor: la conclusión puede mantenerse acotada a ese curso. (d) Menor. El criterio es qué le ocurre a la frase «la intervención mejora la retención a 30 días», no cuánto molesta el defecto.

</details>

### Ejercicio 2 (intermedio)

Un revisor B, sobre el mismo manuscrito sintético con 10 errores sembrados, devuelve 6 hallazgos: los 3 bloqueantes, 1 mayor y 2 falsos. Calcula precisión, cobertura global y cobertura en bloqueantes, y compáralo con el agente del ejemplo para decidir cuál usarías antes de un envío.

<details><summary>Solución</summary>

Precisión: 4/6, 66,7 %. Cobertura global: 4/10, 40 %. Cobertura en bloqueantes: 3/3, 100 %. El agente del ejemplo tenía 50 %, 70 % y 33,3 %. Para un control previo al envío, B es preferible pese a su menor cobertura global, porque encontró lo que habría invalidado el trabajo y cuesta menos comprobarlo. Para pulir un manuscrito ya sólido podría preferirse el otro. Con tres errores bloqueantes, ambas estimaciones son muy inestables: conviene repetir con más casos.

</details>

### Ejercicio 3 (avanzado)

Redacta la entrada de registro para este hallazgo confirmado (caso ficticio): el grupo con IA hizo la prueba B, más fácil, y el control la A. Faltan cuatro días para el envío y no puedes recoger datos nuevos. Incluye severidad, evidencia, acción, estado y texto que sustituye a la conclusión.

<details><summary>Solución</summary>

Severidad: bloqueante. Evidencia: sección de procedimiento donde consta la asignación de versiones, más los índices de dificultad de ambas pruebas si existen. Acción: retirar la afirmación de efecto; no intentar un ajuste estadístico, porque versión y grupo coinciden por completo. Estado: conclusión retirada, diseño cruzado propuesto. Texto sustituto: «Observamos puntuaciones mayores en el grupo asistido, pero ese grupo resolvió una versión distinta de la prueba. Con este diseño no es posible separar el efecto de la asistencia del de la dificultad». Si sin esa afirmación no queda contribución, la decisión correcta es no enviar en esta fecha o reconvertir el trabajo en un informe metodológico.

</details>

## Errores frecuentes

1. **Responder en el orden en que llegan las críticas.** El hallazgo decisivo puede estar en el puesto 27.
2. **Aceptar hallazgos sin comprobarlos.** Un revisor automático puede atribuirte un error inexistente, y «corregirlo» introduce uno real.
3. **Medir al revisor por volumen.** Muchas objeciones aumentan el costo de triaje sin garantizar cobertura.
4. **Resolver un bloqueante con un párrafo de limitaciones.** Si la conclusión no se sostiene, admitirlo en una nota y mantenerla en el resumen no la arregla.
5. **Borrar el rastro tras corregir.** Sin estado anterior y acción, nadie puede saber qué cambió por la revisión.
6. **Pedir al agente un visto bueno ético.** Produce una frase tranquilizadora sin autoridad detrás.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Hallazgos | Impresiones generales | Afirmación atacada y localizador | Incluye la prueba que lo refutaría |
| Comprobación | Se aceptan tal cual | Cada uno verificado antes de actuar | Registra falsos hallazgos y su frecuencia |
| Severidad | Por tono o visibilidad | Por efecto sobre la conclusión | Distingue bloqueante, mayor y menor con justificación |
| Respuesta | Defensiva u omisiva | Corrige, acota o retira | Conserva resultado anterior y nuevo |
| Calibración | Confianza por defecto | Precisión y cobertura medidas | Desagregadas por severidad |

## Fuentes de apoyo

- Liang, W. et al. (2024). *Can Large Language Models Provide Useful Feedback on Research Papers? A Large-Scale Empirical Analysis*. NEJM AI. [doi:10.1056/AIoa2400196](https://doi.org/10.1056/AIoa2400196) — Evidencia sobre utilidad y límites de la revisión generada; leer resultados de solapamiento y limitaciones.
- Schroter, S., Black, N., Evans, S., Godlee, F., Osorio, L. y Smith, R. (2008). *What errors do peer reviewers detect, and does training improve their ability to detect them?*. Journal of the Royal Society of Medicine. [doi:10.1258/jrsm.2008.080062](https://doi.org/10.1258/jrsm.2008.080062) — Precedente de calibración con errores sembrados en revisores humanos; leer el diseño.

## Para seguir

- [B28C01 — Orquestación multiagente y contratos](B28C01-orquestacion-multiagente-y-contratos.md): por qué añadir más revisores iguales no resuelve la cobertura.
- [B28C03 — Seguridad y publicación supervisada](B28C03-seguridad-y-publicacion-supervisada.md): qué permisos no debe tener nunca un revisor.
- [B29C03 — Fraude científico, conflicto y corrección](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C03-fraude-cientifico-conflicto-y-correccion.md): cuando el hallazgo deja de ser un error y hay que escalarlo.

## Lecturas y fuentes de partida

- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.
- [UNESCO, Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B28C01 · Orquestación multiagente y contratos](B28C01-orquestacion-multiagente-y-contratos.md) | [Bloque 28](README.md) · [Índice](../INDEX.md) | [B28C03 · Seguridad y publicación supervisada →](B28C03-seguridad-y-publicacion-supervisada.md) |
<!-- /nav -->
