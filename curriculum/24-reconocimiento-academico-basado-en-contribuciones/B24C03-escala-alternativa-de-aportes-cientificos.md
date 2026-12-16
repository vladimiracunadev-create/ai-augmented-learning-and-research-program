<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B24C02 · Evaluación por resultados y defensas](B24C02-evaluacion-por-resultados-y-defensas.md) | [Bloque 24](README.md) · [Índice](../INDEX.md) | [B25C01 · Citas, índice h y métricas básicas →](../25-metricas-bibliometricas-citas-e-indice-h/B25C01-citas-indice-h-y-metricas-basicas.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B24C03 — Escala alternativa de aportes científicos

Bloque: Reconocimiento académico basado en contribuciones. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Proponer niveles internos de madurez sin crear títulos ficticios. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Madurez de contribución: etapa orientativa del tipo y alcance de aporte; paradigma: marco compartido de explicación y métodos. Transformar un paradigma no es un rango que se autoconcede.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un nuevo método puede mejorar un benchmark, pero la transformación de una disciplina exige adopción, crítica, evidencia y tiempo; no es un badge.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Diez niveles de contribución agrupados en cuatro tramos según quién puede asignarlos](../../assets/diagramas/clases/B24C03.svg)

## Caso de apertura

Una comunidad de práctica en epidemiología computacional quiere dejar de describir a sus miembros como «junior» y «senior». Alguien propone una escala de diez niveles de contribución y la publica en la wiki. A la semana, un miembro actualiza su firma: «Investigador nivel 10, cambio de paradigma», citando un preprint propio que propone abandonar los modelos compartimentales. El preprint tiene argumentos interesantes, ningún contraste con datos y cero respuestas externas.

El moderador tiene un problema de diseño antes que un problema disciplinario. La escala decía qué había en cada nivel, pero no decía quién lo asigna, con qué evidencia, sobre qué objeto ni cómo se baja. Si borra la firma, parece censura de una idea. Si la deja, la escala pasa a ser una fábrica de títulos autoconcedidos. Esta clase trata de cómo construir una escala interna que sirva para orientar trabajo sin convertirse en un sistema de rangos.

## Conceptos clave en detalle

**Contribución.** Cambio identificable que un trabajo introduce en lo que una comunidad sabe o puede hacer. *Definición operacional:* se completa la frase «antes de este trabajo no se podía X o no se sabía Y; ahora sí, como muestra Z». *Contraejemplo:* «diez años de dedicación al tema», que describe esfuerzo.

**Nivel de madurez.** Etapa orientativa asignada a una contribución según su tipo y la evidencia acumulada. *Definición operacional:* se asigna a un par contribución-fecha, por alguien distinto del autor, con criterios escritos. *Contraejemplo:* «soy nivel 7», donde el nivel se predica de la persona y para siempre.

**Alcance.** Conjunto de contextos en los que la contribución ha mostrado valer. *Definición operacional:* se enumeran poblaciones, datos, sistemas o problemas donde se probó. *Contraejemplo:* presentar como método general uno evaluado en un único conjunto de datos.

**Adopción.** Uso de la contribución por personas sin vínculo con quien la produjo. *Definición operacional:* existen trabajos o sistemas de terceros que dependen de ella, verificables. *Contraejemplo:* estrellas en un repositorio o menciones en redes, que miden atención.

**Paradigma.** En el sentido que hizo célebre Kuhn, un marco compartido por una comunidad que fija problemas legítimos, métodos y ejemplos de solución. *Definición operacional:* su cambio se reconoce, en general retrospectivamente, en lo que la comunidad enseña, financia y considera una pregunta abierta. *Contraejemplo:* un artículo cuyo título anuncia un nuevo paradigma.

**Regla de regresión.** Procedimiento para bajar o retirar un nivel asignado. *Definición operacional:* enumera qué hechos lo disparan y quién decide. *Contraejemplo:* una escala de solo ascenso, donde un resultado que no se replicó conserva su nivel indefinidamente.

## Desarrollo

### Diez niveles, cuatro tramos

Los diez niveles del ejercicio se entienden mejor agrupados por la clase de evidencia que exigen. Dentro de un tramo, la diferencia es de tipo de trabajo; entre tramos, cambia quién puede certificar.

| Tramo | Niveles | Evidencia mínima | Quién puede asignarlo |
|---|---|---|---|
| Uso competente | dominio, aplicación, especialización | Desempeño observado en tareas | Un evaluador interno competente |
| Producción | integración, investigación, método | Trabajo reproducible con revisión | Revisor independiente del autor |
| Alcance ampliado | interdisciplinariedad, teoría | Contraste en más de un contexto y crítica externa respondida | Revisores de cada campo implicado |
| Efecto en el campo | línea, cambio de paradigma | Adopción sostenida por terceros | Nadie por anticipado: se describe retrospectivamente |

El último tramo es deliberadamente inasignable. Una escala puede contener la categoría para hablar de ella y prohibirse a sí misma otorgarla.

### La escala no es una escalera

El orden sugiere que hay que pasar por el 6 para llegar al 8. No es así: una demostración teórica puede no requerir método nuevo, y una carrera valiosa puede desarrollarse entera en aplicación. Para evitar esa lectura, la unidad evaluada es la contribución y la misma persona puede tener, en la misma fecha, un trabajo en integración y otro en teoría con evidencia débil. La taxonomía CRediT (Brand et al., 2015) ayuda en un problema vecino: describir qué hizo cada persona en un trabajo colectivo, sin ordenar esos roles por valor.

### Máquina de estados con regresión

```mermaid
stateDiagram-v2
    [*] --> Propuesta: autor describe la contribucion
    Propuesta --> EnRevision: evidencia adjunta
    EnRevision --> Asignada: revisor independiente
    EnRevision --> Propuesta: evidencia insuficiente
    Asignada --> Impugnada: objecion fundada o replicacion fallida
    Impugnada --> Asignada: objecion respondida
    Impugnada --> Retirada: objecion confirmada
    Asignada --> Revisable: vence la vigencia
    Revisable --> EnRevision: se reevalua
```

Tres propiedades importan: el autor solo puede llevar su trabajo hasta `EnRevision`, toda asignación puede impugnarse y toda asignación caduca.

### Por qué no usar indicadores de disrupción o de citas

Existe la tentación de automatizar los niveles altos con bibliometría. Park, Leahey y Funk (2023) usan un índice basado en patrones de citación para estudiar el carácter disruptivo de artículos y patentes en grandes agregados; es un instrumento para preguntas sobre poblaciones de trabajos, sometido a debate metodológico, y no un certificador de aportes individuales. Además, Wang, Veugelers y Stephan (2017) documentan que los trabajos altamente novedosos pueden tardar más en acumular reconocimiento medido por citas, de modo que un corte temprano penalizaría justo lo que la escala querría detectar.

## Ejemplo trabajado paso a paso

Contribución ficticia: un procedimiento para corregir retrasos de notificación en series semanales de casos de dengue.

1. **Formula la contribución.** «Antes, el equipo estimaba la semana en curso con el dato crudo; ahora dispone de una corrección cuya evaluación está en el informe R-14».
2. **Lista la evidencia.** Código público, evaluación retrospectiva en 3 provincias y 104 semanas por provincia: 312 predicciones provincia-semana.
3. **Resume el resultado.** El error absoluto medio baja de 42 a 31 casos. Reducción: 11/42 ≈ 26 %. En una de las tres provincias el error sube.
4. **Propón un nivel.** El autor propone «método» (nivel 6). Estado: `Propuesta`.
5. **Aplica los criterios del tramo.** Producción exige trabajo reproducible con revisión. Una revisora sin relación con el proyecto ejecuta el código y reproduce la tabla. Se cumple.
6. **Registra la objeción.** La revisora señala que los parámetros se eligieron mirando las mismas 104 semanas. Estado: vuelve a `Propuesta` hasta evaluar en semanas no usadas.
7. **Resuelve la objeción.** Con ajuste en las primeras 78 semanas y evaluación en las últimas 26, la reducción es del 14 %. La mejora persiste y es menor.
8. **Asigna con límites.** «Nivel método, asignado por revisión independiente. Alcance: dengue, 3 provincias, evaluación retrospectiva. Sin evidencia de uso por terceros. Vigencia: 24 meses. Se retira si una evaluación prospectiva no muestra mejora».

El producto no es el número 6. Es la última línea completa, de la que el número es la parte menos informativa.

## Qué sostiene la evidencia y qué no

Hay bases sólidas para algunas piezas: que describir roles de contribución es factible y útil (Brand et al., 2015), que las métricas de citación tempranas pueden subestimar trabajos novedosos (Wang et al., 2017) y que la noción de paradigma tiene una larga discusión en filosofía e historia de la ciencia a partir de Kuhn, incluida la crítica a la polisemia del término.

No hay evidencia de que estos diez niveles formen una dimensión real, de que estén bien ordenados ni de que distintos campos puedan usar los mismos cortes. La escala es una herramienta interna de conversación. No equivale a grados, categorías de carrera científica ni acreditaciones de ninguna institución, y presentarla como tal sería engañoso.

## Ejercicio guiado

Desarrolla una escala en diez niveles: dominio, aplicación, especialización, integración, investigación, método, interdisciplinariedad, teoría, línea, cambio de paradigma.

## Laboratorio aplicado

Para cada tramo define evidencias, objeciones, revisor, límites y decisiones de avance. Usa casos ficticios para calibración.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Una propuesta teórica demuestra por sí misma un cambio de paradigma?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B24C03.md).

## Producto de evaluación

Escala interna, criterios y límites.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Reescribe estas tres afirmaciones para que el nivel se predique de una contribución con fecha: (a) «Ana es nivel investigación»; (b) «Somos un laboratorio de nivel método»; (c) «Luis alcanzó interdisciplinariedad».

<details><summary>Solución</summary>

(a) «El estudio de Ana sobre adherencia, versión de marzo, fue asignado a investigación». (b) «El protocolo de muestreo v2 del laboratorio fue asignado a método en la revisión de este año». (c) «El trabajo conjunto de Luis sobre ruido urbano y sueño fue asignado a interdisciplinariedad, con revisión de acústica y de medicina». En los tres casos aparece un objeto que se puede abrir y que podría dejar de merecer el nivel.

</details>

**Intermedio.** Una biblioteca de código propia tiene 4.000 descargas mensuales (dato ficticio) y su autor pide nivel «línea». Escribe qué falta y qué nivel podría sostenerse hoy.

<details><summary>Solución</summary>

Las descargas incluyen integraciones automáticas, pruebas y curiosidad; no prueban adopción en el sentido de la clase. Faltan trabajos de terceros que dependan de ella, independencia de esos terceros y persistencia en el tiempo. «Línea» pertenece al tramo que se describe retrospectivamente. Hoy podría proponerse «método», condicionado a reproducción y revisión independiente, con la adopción registrada como pendiente.

</details>

**Avanzado.** Diseña tres casos ficticios de calibración para el borde entre «investigación» y «método», incluyendo uno en el que dos revisores razonables discreparían. Indica qué regla añadirías a la escala después de discutirlo.

<details><summary>Solución</summary>

Caso 1, claramente investigación: se aplica regresión logística estándar a una pregunta nueva sobre abandono escolar. Caso 2, claramente método: se propone un estimador para encuestas con no respuesta, se compara con dos alternativas en datos simulados y reales y terceros pueden aplicarlo. Caso 3, fronterizo: se combina de forma ingeniosa dos técnicas conocidas para resolver un solo problema local, con código ligado a esos datos. Un revisor ve método nuevo; otro, investigación bien hecha. Regla que resuelve: para asignar «método», alguien distinto del autor debe aplicarlo a un problema diferente usando solo la documentación. El caso 3 queda en investigación hasta que eso ocurra.

</details>

## Errores frecuentes

- **Asignar el nivel a la persona.** Convierte una herramienta de evaluación en un rango social que nadie quiere perder.
- **Permitir la autoasignación.** El autor es quien más información tiene y quien más incentivo tiene para leerla con generosidad.
- **Confundir ambición con alcance.** Lo que un trabajo pretende explicar no dice nada sobre dónde se ha probado.
- **Usar atención como prueba de adopción.** Menciones, estrellas y descargas se mueven por razones ajenas a la validez.
- **Omitir la regresión y la caducidad.** La escala acumula asignaciones obsoletas y pierde todo valor informativo.
- **Presentar la escala fuera del grupo como credencial.** Ante un empleador o una universidad, «nivel 8» sugiere un reconocimiento que no existe.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Unidad evaluada | La persona | La contribución | Contribución, versión y fecha |
| Evidencia por tramo | Adjetivos | Requisitos verificables | Con caso de calibración en cada borde |
| Autoridad | Autoasignación | Revisor independiente | Con conflictos de interés declarados |
| Reversibilidad | Solo ascenso | Impugnación posible | Impugnación, caducidad y retiro documentados |
| Límites | Sugiere títulos | Se declara interna | Explica qué inferencias prohíbe |

## Fuentes de apoyo

- Kuhn, T. S. (1996). *The Structure of Scientific Revolutions*. University of Chicago Press. [DOI](https://doi.org/10.7208/chicago/9780226458106.001.0001) — Fuente de la noción de paradigma; lee los capítulos sobre ciencia normal y el posfacio.
- Brand, A., Allen, L., Altman, M., Hlava, M., y Scott, J. (2015). *Beyond authorship: attribution, contribution, collaboration, and credit*. Learned Publishing. [DOI](https://doi.org/10.1087/20150211) — Sostiene describir roles de contribución sin convertirlos en rangos.
- Wang, J., Veugelers, R., y Stephan, P. (2017). *Bias against novelty in science: A cautionary tale for users of bibliometric indicators*. Research Policy. [DOI](https://doi.org/10.1016/j.respol.2017.06.006) — Sostiene la cautela con cortes tempranos por citas en trabajos novedosos; lee resultados sobre rezago.
- Park, M., Leahey, E., y Funk, R. J. (2023). *Papers and patents are becoming less disruptive over time*. Nature. [DOI](https://doi.org/10.1038/s41586-022-05543-x) — Ejemplo de índice de disrupción usado sobre grandes agregados; lee métodos antes de aplicarlo a casos individuales.

## Para seguir

- [B24C02 — Evaluación por resultados y defensas](B24C02-evaluacion-por-resultados-y-defensas.md): compuertas, calibración y actas.
- [B25C02 — Evaluación responsable y métricas editoriales](../25-metricas-bibliometricas-citas-e-indice-h/B25C02-evaluacion-responsable-y-metricas-editoriales.md): por qué los indicadores no asignan niveles.
- [B26C03 — Escenarios de evolución del doctorado](../26-metaciencia-y-transformacion-del-sistema-academico/B26C03-escenarios-de-evolucion-del-doctorado.md): la discusión institucional de fondo.
- [Solución orientativa de esta clase](../../solutions/B24C03.md): ábrela solo después de tu intento.

## Lecturas y fuentes de partida

- [European Higher Education Area, Qualification Frameworks](https://ehea.info/bologna-policy/qualification-frameworks/). Consulta la sección aplicable y registra su vigencia.
- [San Francisco Declaration on Research Assessment](https://sfdora.org/read/). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B24C02 · Evaluación por resultados y defensas](B24C02-evaluacion-por-resultados-y-defensas.md) | [Bloque 24](README.md) · [Índice](../INDEX.md) | [B25C01 · Citas, índice h y métricas básicas →](../25-metricas-bibliometricas-citas-e-indice-h/B25C01-citas-indice-h-y-metricas-basicas.md) |
<!-- /nav -->
