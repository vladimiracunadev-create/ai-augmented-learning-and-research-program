<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B08C04 · Calibración entre evaluadores](../08-evaluacion/B08C04-calibracion-entre-evaluadores.md) | [Bloque 09](README.md) · [Índice](../INDEX.md) | [B09C02 · Retención y reconstrucción →](B09C02-retencion-y-reconstruccion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B09C01 — Auditoría de dependencia

Bloque: Independencia cognitiva · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Medir diferencias con y sin IA.

## Concepto y glosario
La brecha asistido-autónomo es una diferencia de puntajes; tareas desiguales confunden su interpretación.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Calcula la brecha del dataset e identifica diferencias por modalidad; controla dificultad y práctica.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Diseño contrabalanceado de cuatro sesiones con puntajes asistidos y autónomos y una brecha media de 16 puntos](../../assets/diagramas/clases/B09C01.svg)

## Caso de apertura

Una analista lleva seis meses escribiendo consultas SQL con un asistente y su productividad es excelente. Le ofrecen un puesto que incluye atender incidentes de madrugada en un entorno sin acceso a herramientas externas. Antes de aceptar quiere saber algo que sus entregas no le pueden decir: cuánto de ese desempeño se va con ella cuando se apaga el asistente.

Hace una prueba casera. Resuelve con IA un ejercicio de unir dos tablas y obtiene 95; al día siguiente resuelve sin IA uno de funciones de ventana y obtiene 55. Cuarenta puntos de brecha. Está por concluir que se ha vuelto dependiente. Pero cambió dos cosas a la vez: quitó la ayuda y subió la dificultad. La decisión difícil es diseñar una comparación que pueda contestar su pregunta, porque sobre el resultado va a decidir un cambio de trabajo.

> 💡 **Ejemplo breve.** 88 asistido y 72 autónomo implican 16 puntos de brecha, no 16% de pérdida relativa.

## Conceptos clave en detalle

**Desempeño asistido.** Resultado de la persona y la herramienta actuando como sistema. *Definición operacional:* puntaje en una tarea con ayuda permitida, registrando qué ayuda se usó. *Contraejemplo:* anotar «con IA» sin distinguir entre pedir la sintaxis de una función y pedir la solución completa; son condiciones distintas.

**Desempeño autónomo.** Resultado de la persona sin la ayuda cuya dependencia se audita. *Definición operacional:* puntaje en una tarea comparable, con recursos permitidos declarados de antemano. *Contraejemplo:* prohibir también la documentación oficial que un profesional consulta a diario; eso mide memoria, que puede no ser la capacidad de interés.

**Brecha asistido-autónomo.** Diferencia entre ambos puntajes. *Definición operacional:* puntaje asistido menos puntaje autónomo, en puntos de la misma escala, sobre tareas de dificultad equivalente. *Contraejemplo:* restar la nota de un ejercicio fácil con IA y la de uno difícil sin ella; la resta existe y no es interpretable.

**Formas paralelas.** Versiones distintas de una tarea que exigen lo mismo. *Definición operacional:* mismos pasos, mismos conceptos y dificultad comprobada, con contenido superficial diferente. *Contraejemplo:* repetir el mismo ejercicio; la segunda vez se mide también el recuerdo de la solución.

**Contrabalanceo.** Alternar qué forma se hace con ayuda y en qué orden. *Definición operacional:* cada forma aparece en ambas condiciones y cada condición ocupa ambas posiciones, idealmente asignadas por sorteo. *Contraejemplo:* hacer siempre primero la sesión asistida; la sesión autónoma hereda la práctica.

## Desarrollo

### Una diferencia tiene varios dueños

Cuando observas asistido menos autónomo, la cifra puede contener: el aporte de la herramienta en el momento, la diferencia de dificultad entre tareas, el efecto de práctica por el orden, la fatiga, la diferencia de tiempo disponible y el azar de una sola medición. Auditar consiste en quitarle dueños a la cifra.

| Amenaza | Cómo se manifiesta | Control barato |
|---|---|---|
| Dificultad distinta | La brecha cambia de tamaño al cambiar de ejercicio | Formas paralelas, probadas antes |
| Orden | La segunda sesión sale mejor | Contrabalanceo |
| Tiempo desigual | Con IA se alcanza a revisar | Mismo límite de tiempo, o registrar el tiempo |
| Corrección blanda | Se perdona más al trabajo propio | Rúbrica previa y corrección a ciegas |
| Azar | Una sesión excepcional | Tres o más pares de sesiones |

### Puntos y porcentajes

La brecha se expresa en puntos. Si la quieres relativa, debes decir respecto de qué: dividir por el puntaje asistido y dividir por el autónomo dan porcentajes distintos para los mismos datos. Informa siempre ambos puntajes originales; una brecha de 10 entre 95 y 85 y otra entre 45 y 35 describen situaciones muy diferentes.

### Una brecha grande no es siempre un problema

La lectura depende de si la capacidad tiene que ser tuya. Para formatear referencias bibliográficas, una brecha enorme puede ser perfectamente aceptable. Para detectar que una consulta borra filas de producción, no. Conviene clasificar cada habilidad auditada en tres grupos: **delegable** (basta saber pedir y comprobar), **verificable** (no necesito producirla sola, pero sí detectar cuándo está mal) y **propia** (debo poder hacerla sin ayuda). El plan de mejora se concentra en las brechas de la tercera columna y en las habilidades de la segunda cuya verificación falla.

También existe el error inverso: brecha cero porque no sabes aprovechar la herramienta, o porque ambos puntajes son bajos. La brecha no mide competencia.

### Separar brecha y aprendizaje

Hay una tercera medición que la resta no contiene: cuánto mejoraste respecto de tu punto de partida sin ayuda. El comando `report` de este repositorio calcula ambas cosas sobre el CSV sintético: `gap` es asistido menos autónomo y `gain` es autónomo menos pretest. Dos personas pueden tener la misma brecha y ganancias opuestas.

## Ejemplo trabajado paso a paso

Auditoría ficticia de la analista, rehecha con cuatro formas paralelas (A, B, C, D) de dificultad comprobada, 30 minutos cada una y la misma rúbrica.

1. **Plan, escrito antes.** Semana 1: A con IA, luego B sin IA. Semana 2: C sin IA, luego D con IA. El orden de condiciones se invierte.
2. **Resultados con IA.** A = 92, D = 88. Media: 90.
3. **Resultados sin IA.** B = 71, C = 77. Media: 74.
4. **Brecha.** 90 − 74 = 16 puntos.
5. **Mirar por pares.** Semana 1: 92 − 71 = 21. Semana 2: 88 − 77 = 11. La brecha promedio es 16, pero oscila 10 puntos entre semanas; con dos pares no conviene dar el 16 como una cifra precisa.
6. **Expresión relativa, si se pide.** 16/90 ≈ 17,8% del puntaje asistido; 16/74 ≈ 21,6% sobre el autónomo. Se informa en puntos para evitar la ambigüedad.
7. **Mirar los errores.** En B y C perdió puntos casi siempre en lo mismo: no comprobó cuántas filas debía devolver la consulta antes de darla por buena.
8. **Plan de mejora.** Habilidad propia: estimar el número de filas esperado antes de ejecutar. Cuatro semanas, dos sesiones sin IA por semana, y nueva auditoría con formas no usadas.

La conclusión útil no fue «soy 16 puntos dependiente». Fue haber localizado una comprobación que había dejado de hacer ella.

## Qué sostiene la evidencia y qué no

Que el desempeño durante la práctica puede ser un mal indicador del aprendizaje está ampliamente documentado en psicología del aprendizaje; Soderstrom y Bjork (2015) revisan esa distinción. En el caso específico de IA generativa, Bastani et al. (2025) realizaron un experimento de campo en matemáticas de enseñanza secundaria en el que el acceso a un asistente sin salvaguardas mejoró el desempeño durante la práctica y perjudicó el desempeño posterior sin él, mientras que una versión diseñada para dar pistas mitigó ese daño.

Ese resultado corresponde a una población, una materia, unas herramientas y un diseño. No autoriza a afirmar que todo uso de IA deteriore toda habilidad, ni a estimar el efecto en profesionales adultos. Una autoauditoría con pocas sesiones tampoco es evidencia causal sobre la IA: es un diagnóstico personal. Y las diferencias entre modalidades en el CSV del laboratorio fueron inventadas; no apoyan ninguna conclusión empírica.

## Ejercicios graduados

**Básico.** Una persona obtiene 60 con IA y 48 sin ella. Expresa la brecha en puntos y en porcentaje respecto de cada base.

<details><summary>Solución</summary>

12 puntos. Respecto del puntaje asistido, 12/60 = 20%. Respecto del autónomo, 12/48 = 25%. Decir «brecha del 12%» es un error: confunde puntos con porcentaje. Además, sin saber si las tareas eran equivalentes, ninguna de las tres cifras se atribuye todavía a la ayuda.

</details>

**Intermedio.** Persona X: pretest 40, asistido 90, autónomo 75. Persona Y: pretest 78, asistido 90, autónomo 75. Calcula brecha y ganancia autónoma de ambas y redacta qué le dirías a cada una.

<details><summary>Solución</summary>

Ambas tienen brecha 15. X ganó 75 − 40 = 35 puntos de desempeño autónomo; Y, 75 − 78 = −3. A X: hay indicios de aprendizaje propio considerable; conviene seguir y trabajar lo que falta. A Y: con asistencia rinde alto, pero sin ella no está mejor que al inicio; hay que revisar cómo está estudiando y comprobar con otra medición, porque −3 puede ser ruido. La brecha sola las habría hecho parecer iguales.

</details>

**Avanzado.** Diseña una auditoría de dos semanas para la habilidad «resumir fielmente un artículo científico», con un solo evaluador que eres tú. Resuelve el problema de calificarte a ti.

<details><summary>Solución</summary>

Cuatro artículos de extensión y área similares. Sorteo de cuáles se resumen con IA, contrabalanceando orden por semana, con 40 minutos cada uno. Antes de empezar, para cada artículo se fija una lista de ocho elementos que un resumen fiel debe contener, extraída del texto, y una penalización por cada afirmación que el artículo no sostiene. Los cuatro resúmenes se guardan sin encabezado, con un código, y se corrigen juntos una semana después, en orden aleatorio. Sigue habiendo una debilidad: puedes reconocer tu estilo o el del modelo. Se mitiga pidiendo a otra persona que corrija dos, y se declara como limitación.

</details>

## Errores frecuentes

1. **Comparar tareas distintas.** La diferencia de dificultad se disfraza de dependencia.
2. **Hacer siempre primero la condición asistida.** La sesión autónoma se beneficia de haber visto el problema resuelto y la brecha se subestima.
3. **Confundir puntos con porcentajes.** Cambia la magnitud comunicada y puede cambiar la decisión.
4. **Concluir desde un par de sesiones.** La variación entre días puede ser del tamaño de la brecha.
5. **Tratar toda brecha como déficit.** Algunas habilidades son legítimamente delegables; la auditoría debe decir cuáles no.
6. **Pedirle a la IA que califique ambas condiciones.** Añade un evaluador que puede preferir textos parecidos a los suyos, justo en la comparación que se quiere hacer.

## Prueba de autonomía
Resuelve un problema comparable sin acceso a IA.

## Producto evaluable
Registro de ayuda, puntuaciones y plan de mejora.

## Verificación
- ¿El producto cumple el objetivo «medir diferencias con y sin ia»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Comparabilidad | Tareas distintas sin comentario | Formas paralelas y mismo tiempo | Dificultad comprobada y orden contrabalanceado |
| Registro de ayuda | «Usé IA» | Tipo de ayuda por sesión | Permite a otra persona repetir la condición |
| Cálculo | Puntos y porcentajes mezclados | Brecha en puntos con puntajes originales | Incluye variación entre pares y ganancia |
| Interpretación | «Soy dependiente» | Conclusión acotada a la tarea | Distingue habilidades delegables, verificables y propias |
| Plan de mejora | Genérico | Una habilidad y una práctica | Incluye fecha y criterio de nueva auditoría |

## Fuentes de apoyo

- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö. y Mariman, R. (2025). *Generative AI without guardrails can harm learning: evidence from high school mathematics*. Proceedings of the National Academy of Sciences. [https://doi.org/10.1073/pnas.2422633122](https://doi.org/10.1073/pnas.2422633122) — Experimento que compara desempeño con asistente y después sin él; lee diseño y alcance.
- Soderstrom, N. C. y Bjork, R. A. (2015). *Learning versus performance*. Perspectives on Psychological Science. [https://doi.org/10.1177/1745691615569000](https://doi.org/10.1177/1745691615569000) — Revisión de la distinción entre desempeño durante la práctica y aprendizaje.

## Para seguir

- [B09C02 — Retención y reconstrucción](B09C02-retencion-y-reconstruccion.md): la misma pregunta, ahora con tiempo de por medio.
- [B03C02 — Tutoría socrática y andamiaje](../03-metodologias-de-aprendizaje/B03C02-tutoria-socratica-y-andamiaje.md): formas de ayuda que dejan el razonamiento en manos de quien aprende.
- [B13C02 — Diseño comparativo de intervención](../13-analitica-de-aprendizaje/B13C02-diseno-comparativo-de-intervencion.md): cuando la pregunta deja de ser personal y pasa a ser sobre un grupo.
- [Solución orientativa de esta clase](../../solutions/B09C01.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B08C04 · Calibración entre evaluadores](../08-evaluacion/B08C04-calibracion-entre-evaluadores.md) | [Bloque 09](README.md) · [Índice](../INDEX.md) | [B09C02 · Retención y reconstrucción →](B09C02-retencion-y-reconstruccion.md) |
<!-- /nav -->
