<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B12C02 · Traducción entre disciplinas](B12C02-traduccion-entre-disciplinas.md) | [Bloque 12](README.md) · [Índice](../INDEX.md) | [B12C04 · Síntesis de evidencia entre disciplinas →](B12C04-sintesis-de-evidencia-entre-disciplinas.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B12C03 — Proyecto con equipos mixtos

Bloque: Investigación interdisciplinaria · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Coordinar saberes y responsabilidades.

## Concepto y glosario
La colaboración interdisciplinaria requiere lenguaje común, protocolos compartidos y revisión por expertos de cada campo.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Un equipo de cuatro personas va a evaluar un sistema de alerta temprana de abandono en una universidad (caso ficticio): una pedagoga, un ingeniero, una estadística y una especialista en ética y protección de datos. En la tercera reunión el ingeniero propone incluir como predictor la comuna de residencia, porque sube notablemente la capacidad predictiva.

La estadística está de acuerdo: excluirla empeora el modelo. La pedagoga se opone: una alerta basada en dónde vive alguien no le dice al tutor qué hacer y puede rebajar sus expectativas sobre ese estudiante. La especialista en ética se opone por otra razón: la variable puede actuar como sustituto del nivel socioeconómico y producir un trato desigual, con posibles implicancias legales que hay que revisar.

El coordinador propone votar. Sería tres contra uno, o dos contra dos, según cómo se formule. La decisión difícil es que ninguna votación resuelve esto, porque las cuatro personas no están contestando la misma pregunta. Hay una pregunta empírica (¿mejora la predicción?), una de uso (¿permite actuar?), una normativa (¿es aceptable?) y una legal (¿está permitido?). Un equipo mixto funciona cuando puede separar esas preguntas, asignar cada una a quien tiene competencia y decidir de antemano quién cierra qué.

> 💡 **Ejemplo breve.** Un estudio educativo con software requiere conocimientos de pedagogía, datos, ingeniería y ética.

![Falsas alertas por grupo con y sin la variable comuna, y las cuatro preguntas que separa el equipo](../../assets/diagramas/clases/B12C03.svg)

## Conceptos clave en detalle

**Equipo multidisciplinario e interdisciplinario.** Definición: en el primero cada disciplina aporta una parte; en el segundo, los aportes modifican mutuamente preguntas y métodos. Definición operacional: puedes señalar una decisión de una disciplina que cambió por un argumento de otra. Contraejemplo: cuatro capítulos firmados por cuatro especialistas y pegados al final.

**Derecho de decisión.** Definición: atribución acordada de quién cierra cada tipo de cuestión. Definición operacional: para cada decisión prevista hay una persona responsable, personas a consultar y un mecanismo de escalamiento. Contraejemplo: «decidimos todo por consenso», que en la práctica entrega las decisiones a quien tiene más tiempo o más rango.

**Condición de veto.** Definición: requisito cuya violación detiene el avance aunque el resto esté de acuerdo. Definición operacional: está escrita antes del conflicto, con quién puede invocarla y con qué fundamento. Contraejemplo: descubrir en el mes diez que hacía falta aprobación ética.

**Glosario operativo.** Definición: registro de términos que el equipo usa con un sentido acordado. Definición operacional: cada entrada incluye un caso que cuenta y un caso que no. Contraejemplo: acordar que «éxito» es «mejora de resultados».

**Revisión cruzada.** Definición: examen del entregable de una disciplina por alguien de otra. Definición operacional: quien revisa responde preguntas concretas (qué no entendí, qué supone esto sobre mi área) dentro de un plazo. Contraejemplo: enviar el documento «por si alguien quiere comentar».

**Contribución atribuible.** Definición: parte del trabajo asociada públicamente a quien la hizo. Definición operacional: se registra por roles, por ejemplo con la taxonomía CRediT, y se revisa durante el proyecto. Contraejemplo: negociar la autoría la semana del envío.

## Desarrollo

### Separar los tipos de desacuerdo

Antes de resolver un conflicto conviene clasificarlo, porque cada tipo se resuelve con un recurso distinto.

| Tipo | Ejemplo | Se resuelve con | No se resuelve con |
|---|---|---|---|
| Empírico | ¿Mejora la predicción? | Datos y análisis acordado | Jerarquía |
| Semántico | ¿Qué es «abandono»? | Definición operacional | Más datos |
| De valores | ¿Qué error es peor? | Deliberación con afectados y responsables | Un modelo mejor |
| De competencia | ¿Quién decide el umbral? | La matriz de decisión | Insistencia |
| De recursos | ¿Quién etiqueta 2.000 casos? | Replanificación | Buena voluntad |

### La matriz de decisión

Una forma extendida es la matriz RACI: para cada decisión, quién la ejecuta (R), quién responde por ella (A, una sola persona), a quién se consulta (C) y a quién se informa (I). Es una herramienta de gestión, sencilla y discutible; su valor está en la conversación que obliga a tener. La regla crítica es que haya exactamente una A por fila.

### El costo de coordinar

El número de parejas que pueden necesitar entenderse crece con el tamaño del equipo: n personas tienen n(n − 1)/2 pares. Cuatro personas tienen 6; ocho tienen 28. Añadir una disciplina «por completitud» no es gratis. Una alternativa es un núcleo pequeño con consultores que entran en decisiones definidas.

### Ciclo de trabajo

```mermaid
flowchart TD
    A[Acuerdo inicial: pregunta, glosario, matriz, vetos] --> B[Trabajo por disciplina]
    B --> C[Revisión cruzada con plazo]
    C --> D{¿Hay desacuerdo?}
    D -->|no| E[Integrar y registrar]
    D -->|sí| F[Clasificar el tipo]
    F --> G[Aplicar el recurso adecuado o escalar]
    G --> E
    E --> H[Revisar roles y contribuciones]
    H --> B
```

### Confianza, poder y registro

Bennett y Gadlin, a partir de trabajo con equipos científicos, destacan la construcción de confianza, una visión compartida, el manejo del conflicto y los acuerdos explícitos sobre reconocimiento. Hay además asimetrías que la matriz no elimina: una estudiante con derecho formal a objetar puede no atreverse frente a quien dirige su tesis. Ayudan medidas concretas: recoger posiciones por escrito antes de discutir, que hable primero quien tiene menos rango y registrar los disensos en el acta aunque se decida en contra.

Si el equipo usa IA, se acuerda qué datos pueden entrar en qué herramientas y quién verifica sus salidas. Un modelo puede resumir posiciones; no ocupa un rol con responsabilidad ni puede figurar como quien responde por una decisión.

## Ejemplo trabajado paso a paso

Caso **ficticio**, continuación del conflicto sobre la comuna.

1. **Separar preguntas.** Empírica, de uso, normativa y legal, cada una escrita en una línea.
2. **Fijar el análisis empírico antes de correrlo.** Se compararán modelos con y sin la variable, incluyendo la tasa de falsas alertas por grupo socioeconómico.
3. **Resultados sintéticos.** Entre 1.000 estudiantes que no abandonaron, 500 por grupo. Con la variable, reciben alerta falsa 100 del grupo de menores ingresos (20 %) y 40 del otro (8 %). Sin la variable: 70 (14 %) y 55 (11 %).
4. **Cálculo.** La brecha pasa de 12 puntos con la variable a 3 sin ella. El total de falsas alertas pasa de 140 a 125.
5. **Matriz.**

| Decisión | Pedagoga | Ingeniero | Estadística | Ética y datos | Dirección docente |
|---|---|---|---|---|---|
| Método de evaluación | C | C | R | C | A |
| Qué acción sigue a una alerta | R | I | C | C | A |
| Uso de variables sensibles o sustitutas | C | C | C | R, con veto escalable | A |
| Puesta en producción | C | R | C | C | A |

6. **Resolución.** La dirección docente, responsable de la fila, excluye la variable con base en la brecha observada y la falta de acción pedagógica asociada. La revisión legal queda abierta con fecha.
7. **Registro del disenso.** La estadística deja escrito que la sensibilidad global del modelo puede bajar y pide medirla tras un semestre. Ese disenso se convierte en un punto de seguimiento.
8. **Contribuciones.** Se anota quién diseñó el análisis por grupos, quién curó los datos y quién redactó, usando roles CRediT, antes de que exista presión por la autoría.

## Qué sostiene la evidencia y qué no

**Sostiene por experiencia sistematizada** que acuerdos tempranos sobre roles, conflicto y reconocimiento son componentes relevantes del trabajo científico en equipo (Bennett y Gadlin, 2012). No es una estimación experimental de su efecto.

**Sostiene** que existen vocabularios compartidos para describir contribuciones más allá del orden de autoría; CRediT es uno de ellos (Brand et al., 2015).

**No sostiene** que los equipos interdisciplinarios produzcan siempre mejor ciencia. Tienen costos de coordinación y pueden diluir la responsabilidad.

**No sostiene** que una matriz RACI resuelva desacuerdos de valores. Dice quién decide, no qué es justo, y los afectados pueden no estar en la matriz.

## Laboratorio guiado
Define entregables por disciplina, glosario común y revisión cruzada con conflictos explícitos.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Explica una decisión desde dos perspectivas sin confundirlas.

## Producto evaluable
Plan de colaboración y matriz de roles.

## Verificación
- ¿El producto cumple el objetivo «coordinar saberes y responsabilidades»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica cada desacuerdo como empírico, semántico, de valores, de competencia o de recursos: (a) «Para mí un usuario activo entra una vez por semana»; (b) «Prefiero perder casos antes que etiquetar mal a un estudiante»; (c) «No me corresponde a mí aprobar el cuestionario»; (d) «Dudo que la transcripción automática funcione con estas grabaciones».

<details><summary>Solución</summary>

(a) Semántico: se resuelve acordando la definición. (b) De valores: trata del costo relativo de dos errores. (c) De competencia: remite a la matriz de decisión. (d) Empírico: se resuelve probando con una muestra de grabaciones y un criterio de error aceptable.

</details>

**Ejercicio 2 (intermedio).** Un equipo de 5 personas quiere crecer a 9 incorporando cuatro consultores. Calcula los pares de coordinación antes y después. Propón una estructura alternativa en que cada consultor se relacione solo con una persona enlace y cuenta los pares.

<details><summary>Solución</summary>

Antes: 5 × 4 / 2 = 10 pares. Con 9 integrantes plenos: 9 × 8 / 2 = 36. Con núcleo de 5 y cada consultor conectado solo a un enlace: 10 + 4 = 14 pares. El ahorro tiene un costo: los enlaces se vuelven puntos únicos de fallo y filtran información, así que conviene que las objeciones de veto de un consultor lleguen por escrito a todo el núcleo.

</details>

**Ejercicio 3 (avanzado).** Redacta una cláusula de no más de 100 palabras para un acuerdo de equipo que regule el caso «el análisis principal contradice la hipótesis de la persona que dirige el proyecto».

<details><summary>Solución</summary>

Ejemplo: «El análisis principal se fija por escrito antes de acceder a los resultados. Su resultado se informa con independencia de su dirección. Cualquier integrante puede proponer análisis adicionales, que se rotularán como posteriores y se reportarán junto al principal. La dirección no puede sustituir ni retirar el análisis principal. Si hay desacuerdo sobre la interpretación, quien disiente puede incluir su posición en el informe o retirar su firma sin perder el reconocimiento de su contribución». Protege el resultado, el disenso y el crédito.

</details>

## Errores frecuentes

1. **Votar preguntas empíricas.** La mayoría no cambia lo que dicen los datos.
2. **Resolver con datos preguntas de valores.** Se pide «otro análisis» para evitar la conversación sobre qué error se prefiere cometer.
3. **Invitar a ética al final.** Cuando ya está construido, su único instrumento disponible es frenar. Si participa en el diseño, puede cambiarlo.
4. **Dos responsables para una decisión.** En cuanto discrepan, no hay responsable.
5. **Consenso aparente.** El silencio de quien tiene menos poder se registra como acuerdo. Se corrige recogiendo posiciones por escrito antes de discutir.
6. **Dejar la autoría para el final.** El momento de menor conflicto para acordar el crédito es antes de saber cuánto valdrá.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Entregables | Tareas genéricas | Entregable por disciplina | Dependencias y plazos de revisión cruzada |
| Glosario | Ausente | Términos definidos | Cada término con caso incluido y excluido |
| Decisiones | «Por consenso» | Matriz con un responsable por fila | Vetos y escalamiento escritos |
| Conflictos | Ocultos | Registrados | Clasificados por tipo y con disensos en acta |
| Crédito e IA | Sin acordar | Roles de contribución | Revisión periódica y reglas de uso de IA y datos |

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Fuentes de apoyo

- Bennett, L. M. y Gadlin, H. (2012). *Collaboration and Team Science: From Theory to Practice*. Journal of Investigative Medicine. [DOI](https://doi.org/10.2310/JIM.0b013e318250871d) — Sostiene la importancia de confianza, manejo del conflicto y reconocimiento; lee las secciones sobre acuerdos y conflicto.
- Brand, A., Allen, L., Altman, M., Hlava, M. y Scott, J. (2015). *Beyond authorship: attribution, contribution, collaboration, and credit*. Learned Publishing. [DOI](https://doi.org/10.1087/20150211) — Sostiene la atribución por roles (CRediT); lee la presentación de la taxonomía.

## Para seguir

- [B12C02 — Traducción entre disciplinas](B12C02-traduccion-entre-disciplinas.md): falsos amigos y objetos de frontera para construir el glosario.
- [B12C04 — Síntesis de evidencia entre disciplinas](B12C04-sintesis-de-evidencia-entre-disciplinas.md): el paso de coordinar personas a integrar sus hallazgos.
- [B10C03 — Programa posdoctoral orientativo](../10-trayectorias-avanzadas/B10C03-programa-posdoctoral-orientativo.md): dependencias e hitos para planificar el trabajo del equipo.
- [Solución orientativa de esta clase](../../solutions/B12C03.md). Ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B12C02 · Traducción entre disciplinas](B12C02-traduccion-entre-disciplinas.md) | [Bloque 12](README.md) · [Índice](../INDEX.md) | [B12C04 · Síntesis de evidencia entre disciplinas →](B12C04-sintesis-de-evidencia-entre-disciplinas.md) |
<!-- /nav -->
