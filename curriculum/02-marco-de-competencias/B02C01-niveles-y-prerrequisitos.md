<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B01C05 · Carga cognitiva y atención](../01-fundamentos-y-cognicion/B01C05-carga-cognitiva-y-atencion.md) | [Bloque 02](README.md) · [Índice](../INDEX.md) | [B02C02 · Reconocimiento de experiencia previa →](B02C02-reconocimiento-de-experiencia-previa.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B02C01 — Niveles y prerrequisitos

Bloque: Marco de competencias · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Traducir un objetivo a competencias observables.

## Concepto y glosario
Una competencia integra conocimiento, habilidades y juicio; un prerrequisito es aquello que debe dominarse antes de una tarea.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura
Una ONG (caso ficticio) contrata un curso interno con un objetivo de una línea: «que el personal de programas sepa usar datos para decidir». Quien lo diseña tiene seis semanas y doce personas. La primera versión del temario empieza por tableros de visualización, porque es lo que la dirección pidió ver.

En la semana tres, la mitad del grupo produce gráficos impecables que comparan el promedio de beneficiarios de dos sedes, una con 14 registros y otra con 900, y recomienda cerrar la primera. Nadie había comprobado si distinguían una diferencia real de una fluctuación por tamaño de muestra. El temario asumió ese prerrequisito sin escribirlo.

La decisión difícil: detener el curso dos semanas para enseñar variabilidad, con el costo político de «retroceder», o seguir y entregar a tiempo personas capaces de producir conclusiones erróneas con mejor presentación. Con un grafo de prerrequisitos y una prueba de dominio por nodo, la discusión habría ocurrido antes de la semana uno y con otros términos: qué se puede prometer en seis semanas a partir de lo que el grupo ya sabe.

> 💡 **Ejemplo breve.** Para analizar series temporales primero se comprende variabilidad y sesgo de selección.

![Grafo de prerrequisitos con cinco competencias y sus dependencias](../../assets/diagramas/clases/B02C01.svg)

## Conceptos clave en detalle

**Competencia observable.** Capacidad descrita mediante una conducta que un tercero puede presenciar y calificar. *Definición operacional:* tiene verbo de acción, objeto, condiciones y criterio («dadas dos sedes con sus registros, decide si la diferencia de promedios permite recomendar un cierre y justifica con tamaño y dispersión»). *Contraejemplo:* «tiene pensamiento estadístico» nombra un rasgo inferido; no dice qué mirar.

**Prerrequisito estricto.** Competencia sin la cual la tarea posterior no puede ejecutarse correctamente. *Definición operacional:* puedes construir un caso en que alguien sin A falla en B por una razón atribuible a la falta de A. *Contraejemplo:* saber usar atajos de teclado acelera el trabajo con hojas de cálculo, pero su ausencia no hace fallar la tarea.

**Dependencia de conveniencia.** Orden preferido por motivos didácticos, sin necesidad lógica. *Definición operacional:* existe al menos una secuencia alternativa razonable que invierte los dos nodos. *Contraejemplo:* comprender qué es un denominador antes de calcular una tasa no es conveniencia; es estricto.

**Grafo dirigido acíclico.** Nodos unidos por flechas de «se necesita antes de», sin ningún camino que regrese a su origen. *Definición operacional:* admite al menos un orden lineal en que todo nodo aparece después de sus prerrequisitos. *Contraejemplo:* «para leer artículos hay que saber estadística y para aprender estadística hay que leer artículos» es un ciclo y no admite ese orden.

**Prueba de dominio.** Tarea breve cuyo resultado decide si un nodo puede darse por cumplido. *Definición operacional:* tiene material nuevo, condiciones de ayuda declaradas y un umbral fijado antes de aplicarla. *Contraejemplo:* haber asistido a la sesión sobre el tema no es prueba de dominio.

**Nivel.** Grado de autonomía y complejidad con que se ejerce una misma competencia. *Definición operacional:* cambia al menos uno de estos parámetros: ayuda permitida, ambigüedad del problema o responsabilidad por el resultado. *Contraejemplo:* resolver veinte ejercicios idénticos en lugar de diez aumenta el volumen, no el nivel.

## Desarrollo

### Del deseo a la conducta
El método es descender con dos preguntas. Ante un objetivo vago, pregunta «¿qué le verías hacer a alguien que ya lo logró?» hasta obtener tareas. Ante cada tarea, pregunta «¿en qué fallaría alguien que intenta esto mañana?» para descubrir prerrequisitos. La segunda pregunta es más productiva que «¿qué hay que saber?», que tiende a devolver índices de manuales.

Robert Gagné formuló la idea de jerarquías de aprendizaje, en las que se analiza qué habilidades subordinadas requiere una habilidad terminal. John Biggs, con el alineamiento constructivo, añade la otra mitad: lo que se evalúa debe ser lo mismo que se declaró como resultado y lo mismo que se practicó.

### Cómo se audita un grafo
Cada flecha es una hipótesis empírica sobre el aprendizaje y puede estar mal. Tres comprobaciones bastan para empezar.

| Comprobación | Pregunta | Si falla |
|---|---|---|
| Ciclos | ¿Existe un orden en que todo pueda enseñarse? | Partir un nodo en dos niveles |
| Flechas sobrantes | ¿Alguien sin A resuelve B correctamente? | Degradar la flecha a conveniencia o borrarla |
| Flechas faltantes | ¿Alguien con todos los prerrequisitos declarados falla en B? | Buscar qué supuso el diseñador sin escribirlo |

### Romper ciclos
Los ciclos casi siempre esconden dos niveles bajo un mismo nombre. «Leer artículos» y «estadística» dependen mutuamente mientras cada uno sea un solo nodo. Separados, el ciclo desaparece: *leer resúmenes* precede a *estadística descriptiva*, que precede a *leer secciones de resultados*. Con muchos nodos, la detección se automatiza mediante ordenamiento topológico, un problema clásico de algoritmos (Kahn, 1962): se retira repetidamente un nodo sin prerrequisitos pendientes y, si en algún momento no queda ninguno retirable, hay un ciclo.

### Límites
Un grafo es un modelo de planificación. Las personas aprenden en espiral, vuelven sobre nodos cerrados y a veces entienden un prerrequisito gracias a la tarea que lo exigía. Además, el grafo refleja a quien lo dibuja: una experta suele omitir pasos que tiene automatizados. Por eso se valida con desempeño de principiantes reales y se versiona con fecha.

## Ejemplo trabajado paso a paso
Objetivo del caso: recomendar o no el cierre de una sede con datos. Todo el material es **ficticio**.

1. **Tarea terminal (E).** Dados los registros de dos sedes, redactar en 30 minutos una recomendación que indique qué se puede concluir y qué no.
2. **Errores previsibles.** Comparar totales en vez de tasas; ignorar el tamaño de muestra; confundir diferencia con causa.
3. **Nodos.** A: calcular una tasa con el denominador correcto. B: describir dispersión. C: razonar sobre tamaño de muestra. D: distinguir asociación de causa.
4. **Flechas.** A→B, B→C, A→D, C→E, D→E.
5. **Orden topológico.** Sin prerrequisitos: A. Retirado A quedan libres B y D. Retirado B queda libre C. Retirados C y D queda libre E. Un orden válido: A, B, D, C, E.
6. **Control de ciclos.** Los cinco nodos se retiraron: no hay ciclo. Si alguien añadiera E→A («se aprende a calcular tasas haciendo recomendaciones»), ningún nodo quedaría libre al comenzar.
7. **Tres pruebas de dominio.** Para A: cinco tasas con denominadores distractores, umbral 5/5. Para C: cuatro pares de sedes, decidir en cuáles la diferencia podría deberse al azar y explicar, umbral 3/4. Para E: un caso nuevo completo, calificado por dos personas con la misma rúbrica.
8. **Uso en la decisión.** Se aplica A y C antes del curso. Supón que aprueban A 11 de 12 personas y C solo 4 de 12. El cuello de botella es la rama B→C para 8 personas, dos tercios del grupo: el temario empieza ahí para ellas y la promesa de «tableros en seis semanas» se renegocia.

## Laboratorio guiado
Construye un grafo de prerrequisitos para una competencia de tu área.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Justifica dos dependencias y detecta un ciclo inválido.

## Producto evaluable
Grafo y tres pruebas de dominio.

## Verificación
- ¿El producto cumple el objetivo «traducir un objetivo a competencias observables»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Qué sostiene la evidencia y qué no
**Se sostiene** que el conocimiento previo pertinente condiciona fuertemente lo que se puede aprender después, y que hacer coincidir resultados declarados, actividades y evaluación es una práctica de diseño bien argumentada.

**Es menos firme** cualquier jerarquía concreta. Que B parezca requerir A según una experta no establece que lo requiera; las flechas se validan observando a personas intentar B sin A.

**No se sostiene** que exista una secuencia óptima universal, ni que superar las pruebas de dominio de esta clase acredite algo fuera del contexto en que se aplicaron. Los marcos oficiales de cualificaciones tienen sus propios procedimientos, que cambian por país y fecha y deben consultarse en su fuente vigente.

## Ejercicios graduados

**1. Básico.** Convierte en competencia observable: «dominar el control de versiones».

<details><summary>Solución</summary>

Una versión: «dado un repositorio desconocido con un error introducido en los últimos veinte cambios, localiza en 20 minutos, sin ayuda externa, el cambio responsable y lo revierte sin perder los posteriores». Contiene verbo, objeto, condiciones y criterio. «Conoce los comandos de Git» no serviría: se puede recitar sin poder hacer.
</details>

**2. Intermedio.** Nodos: P (formular una pregunta), Q (buscar fuentes), R (evaluar fuentes), S (escribir una revisión). Flechas propuestas: P→Q, Q→R, R→S, S→P. Detecta el problema y repáralo.

<details><summary>Solución</summary>

P→Q→R→S→P es un ciclo: ningún nodo está libre al comenzar. La flecha S→P expresa algo verdadero (revisar la literatura mejora la pregunta), pero sobre otra versión de la pregunta. Reparación: partir P en P1 (pregunta provisional) y P2 (pregunta refinada): P1→Q→R→S→P2. El grafo queda acíclico y conserva la idea original.
</details>

**3. Avanzado.** Aplicaste tu grafo a 20 personas (datos ficticios). De las 8 que no dominaban A, 6 resolvieron bien B. De las 12 que sí dominaban A, 5 fallaron en B. ¿Qué concluyes sobre la flecha A→B?

<details><summary>Solución</summary>

Que 6 de 8 (75 %) resuelvan B sin A contradice que A sea prerrequisito estricto; incluso lo hicieron en proporción mayor que quienes sí tenían A (7 de 12, 58,3 %). Con grupos tan pequeños no se infiere que A perjudique. Dos cursos de acción: revisar la prueba de A (quizá mide otra cosa) o degradar la flecha a conveniencia. Y examinar los 5 fallos con A: si comparten una carencia, hay una flecha faltante desde otro nodo.
</details>

## Errores frecuentes
- **Usar verbos inobservables.** «Comprender» o «valorar» no dicen qué evidencia recoger.
- **Copiar el índice de un libro como grafo.** El orden de exposición de un autor no es una relación de necesidad.
- **Declarar todo prerrequisito.** Produce rutas interminables y excluye a personas que podrían empezar hoy.
- **Fijar el umbral después de ver los resultados.** El umbral termina acomodándose a quien se quería aprobar.
- **Resolver un ciclo borrando una flecha cualquiera.** Suele indicar dos niveles fundidos; borrar oculta el problema.
- **No volver a validar.** Cambian las herramientas y el público, y con ellos los prerrequisitos.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Formulación | Rasgos o temas | Conductas con condiciones y criterio | Incluye ayuda permitida y nivel |
| Dependencias | Sin justificar | Cada flecha tiene un caso de fallo | Distingue estrictas de conveniencia |
| Ciclos | No revisados | Detectados y reparados | Reparados por separación de niveles, con explicación |
| Pruebas de dominio | Preguntas de recuerdo | Tres tareas con umbral previo | Probadas con una persona real y ajustadas |

## Fuentes de apoyo
- Gagné, R. M. (1968). *Presidential address of division 15: Learning hierarchies*. Educational Psychologist, 6(1), 1–9. [DOI](https://doi.org/10.1080/00461526809528968) — Origen de la idea de habilidades subordinadas; lee la exposición de qué es una jerarquía antes de dibujar tu grafo.
- Biggs, J. (1996). *Enhancing teaching through constructive alignment*. Higher Education, 32, 347–364. [DOI](https://doi.org/10.1007/BF00138871) — Sostiene la coherencia entre resultado, actividad y prueba de dominio.
- Kahn, A. B. (1962). *Topological sorting of large networks*. Communications of the ACM, 5(11), 558–562. [DOI](https://doi.org/10.1145/368996.369025) — Base algorítmica del orden topológico y la detección de ciclos; lectura opcional.

## Para seguir
- [B02C02 — Reconocimiento de experiencia previa](B02C02-reconocimiento-de-experiencia-previa.md): cómo ubicar a una persona concreta sobre el grafo.
- [B02C03 — Evidencia y niveles avanzados](B02C03-evidencia-y-niveles-avanzados.md): qué cambia cuando el nodo terminal es un aporte original.
- [B08C01 — Rúbricas y anclajes](../08-evaluacion/B08C01-rubricas-y-anclajes.md): cómo calificar las pruebas de dominio.
- [Solución orientativa de la prueba de autonomía](../../solutions/B02C01.md). Ábrela solo después de tu intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B01C05 · Carga cognitiva y atención](../01-fundamentos-y-cognicion/B01C05-carga-cognitiva-y-atencion.md) | [Bloque 02](README.md) · [Índice](../INDEX.md) | [B02C02 · Reconocimiento de experiencia previa →](B02C02-reconocimiento-de-experiencia-previa.md) |
<!-- /nav -->
