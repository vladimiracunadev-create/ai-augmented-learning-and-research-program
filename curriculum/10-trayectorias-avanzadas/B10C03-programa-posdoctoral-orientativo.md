<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B10C02 · Contribución de investigación doctoral](B10C02-contribucion-de-investigacion-doctoral.md) | [Bloque 10](README.md) · [Índice](../INDEX.md) | [B11C01 · Escritura científica →](../11-publicacion-cientifica/B11C01-escritura-cientifica.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B10C03 — Programa posdoctoral orientativo

Bloque: Trayectorias avanzadas · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Construir una línea acumulativa.

## Concepto y glosario
Una línea de investigación conecta proyectos y preguntas sucesivas; un posdoctorado real es una posición o formación, no un nivel otorgado aquí.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso introductorio
Una serie de estudios explora primero precisión, luego eficiencia y luego generalización.

![Comparación entre un programa en cadena y uno en abanico, con probabilidad de éxito y ruta crítica](../../assets/diagramas/clases/B10C03.svg)

## Caso de apertura

Terminaste un estudio razonable: un sistema que sugiere pistas graduadas mejora la resolución de problemas de estadística en un curso universitario. Te ofrecen dos años de financiación parcial (escenario ficticio) y debes proponer qué hacer con ellos.

Tienes tres impulsos. El primero es repetir el estudio en química, física y economía: tres artículos relativamente seguros. El segundo es preguntar por qué funcionan las pistas, lo que exige un diseño de laboratorio más lento y puede terminar en «no lo sabemos». El tercero es construir una plataforma abierta con todo lo aprendido, visible y citable, que puede absorber los dos años en mantenimiento.

La decisión difícil es de arquitectura. Tres artículos pueden no sumar ninguna comprensión si cada uno responde la misma pregunta con otro material. Una cadena muy ambiciosa puede quedarse sin ningún resultado si el primer eslabón falla. Diseñar una línea acumulativa consiste en elegir qué depende de qué, qué se aprende incluso cuando un proyecto sale mal y en qué fecha abandonarás una rama.

## Conceptos clave en detalle

**Línea de investigación.** Definición: secuencia de preguntas en la que las respuestas anteriores cambian cómo se formulan las siguientes. Definición operacional: para cada proyecto puedes escribir qué diseñarías distinto si el anterior hubiera dado el resultado opuesto. Contraejemplo: cinco estudios con la misma herramienta en cinco cursos, planificados todos de antemano e indiferentes a los resultados, son una serie.

**Dependencia.** Definición: relación por la que un proyecto necesita un producto o resultado de otro. Definición operacional: se distingue entre dependencia de artefacto (necesito el instrumento) y dependencia de resultado (necesito que el efecto exista). Contraejemplo: ir después en el calendario no implica depender.

**Hito de decisión.** Definición: punto fechado en el que se elige continuar, reformular o detener. Definición operacional: tiene evidencia requerida, umbral y acción asociada a cada resultado. Contraejemplo: «mes 12: informe de avance» es un hito administrativo, porque ningún contenido posible del informe cambia el plan.

**Valor ante resultado negativo.** Definición: conocimiento utilizable que queda aunque la hipótesis principal falle. Definición operacional: se redacta por adelantado el párrafo de conclusiones para el caso negativo y se comprueba que diga algo. Contraejemplo: un proyecto cuyo único producto es «demostrar que nuestro sistema funciona» no tiene valor negativo previsto.

**Ruta crítica.** Definición: cadena de tareas dependientes que determina la duración mínima del programa. Definición operacional: retrasar un mes cualquiera de sus tareas retrasa un mes el final. Contraejemplo: la redacción de un tutorial en paralelo puede ser valiosa y no estar en la ruta crítica.

**Posdoctorado.** Definición: en el uso habitual, posición temporal de investigación o de formación posterior al doctorado. Definición operacional: existe un empleador o entidad, un contrato o beca y unas condiciones verificables. Contraejemplo: completar esta clase no constituye un posdoctorado ni acredita nada; la palabra «orientativo» del título es literal.

## Desarrollo

### Cuatro formas de acumular

Una línea puede crecer de maneras distintas, y conviene nombrar cuál se está usando.

| Forma | Pregunta del siguiente proyecto | Qué añade | Riesgo |
|---|---|---|---|
| Mecanismo | ¿Por qué ocurre? | Explicación | Diseños lentos |
| Frontera | ¿Dónde deja de ocurrir? | Condiciones de validez | Parecer trabajo menor |
| Medición | ¿Lo estamos midiendo bien? | Instrumentos | Poco visible |
| Integración | ¿Cómo se relaciona con otro resultado? | Teoría | Sobreajuste retrospectivo |

El caso introductorio de la clase (precisión, después eficiencia, después generalización) combina frontera y medición. Ninguna forma es superior; lo débil es no poder decir cuál es.

### Dibujar dependencias antes que calendarios

El calendario oculta la estructura. Conviene dibujar primero quién necesita qué.

```mermaid
flowchart LR
    I[Instrumento de evaluación validado] --> P1[P1: existe el efecto en otro curso]
    I --> P2[P2: qué componente de la pista importa]
    P1 --> P3[P3: en qué estudiantes deja de funcionar]
    P2 --> S[Síntesis]
    P3 --> S
```

En este diagrama, P2 depende del instrumento pero no del resultado de P1. Si P1 falla, P2 sigue en pie. Esa propiedad vale más que cualquier optimización del cronograma.

### Hitos que pueden detener

Para cada proyecto escribe una tarjeta con cuatro líneas: fecha, evidencia que tendré, qué haré si es favorable, qué haré si no lo es. Añade un presupuesto máximo de tiempo. El sesgo conocido es seguir invirtiendo porque ya se invirtió; la tarjeta funciona porque la escribió una versión de ti que todavía no tenía nada que defender.

### Recursos, personas y permisos

Los cuellos de botella de una línea empírica suelen estar fuera del escritorio: aprobación ética, acceso a aulas, convenios de datos, disponibilidad de una persona que codifique respuestas. Se listan con su plazo estimado y su dueño, y entran en la ruta crítica. Requisitos éticos, salarios, duración de contratos y políticas de financiación cambian por país y convocatoria: compruébalos en la fuente vigente antes de planificar sobre ellos.

### Límites del método

Planificar en detalle dos años de investigación es en parte una ficción útil. Los hallazgos inesperados reordenan programas enteros, y un plan que no admite revisión selecciona contra ellos. La solución es versionar la hoja de ruta: cada cambio se fecha y se acompaña de la evidencia que lo motivó, de modo que se distinga aprender de racionalizar.

## Ejemplo trabajado paso a paso

Probabilidades y plazos **ficticios**, usados para comparar dos arquitecturas.

1. **Proyectos.** P1: confirmar el efecto en una segunda cohorte (8 meses). P2: ampliarlo a otra asignatura (10 meses). P3: identificar el componente activo (12 meses).
2. **Juicio de viabilidad.** P1 sale utilizable con probabilidad 0,8. P2, si recibe lo que necesita, con 0,7. P3, con 0,6.
3. **Arquitectura A, en cadena.** P2 requiere el resultado de P1 y P3 requiere el de P2. Probabilidad de completar P3 con éxito: 0,8 × 0,7 × 0,6 = 0,336. Duración secuencial: 8 + 10 + 12 = 30 meses, fuera de los 24 disponibles.
4. **Arquitectura B, en abanico.** Se rediseña P3 para que dependa solo del éxito de P1, y P2 y P3 corren en paralelo. Probabilidad de éxito de P3: 0,8 × 0,6 = 0,48. Ruta crítica: 8 + máx(10, 12) = 20 meses, con 4 de holgura.
5. **Costo oculto.** El paralelismo exige capacidad simultánea. Si la misma persona dedica la mitad de su tiempo a cada rama y las duraciones se duplican, la ruta crítica pasa a 8 + 24 = 32 meses. La ventaja de calendario solo existe con un segundo colaborador o reduciendo P2.
6. **Decisión.** Se adopta B con P2 recortado a un estudio de frontera pequeño y un hito en el mes 8: si P1 no replica, P3 se sustituye por un estudio de por qué no replicó.
7. **Registro.** Las probabilidades se anotan como juicios propios con fecha. Al cerrar cada proyecto se comparan con lo ocurrido; esa comparación entrena la planificación siguiente.

## Qué sostiene la evidencia y qué no

**Sostiene por aritmética** que encadenar dependencias de resultado multiplica riesgos: con probabilidades menores que uno, cada eslabón adicional reduce la probabilidad de llegar al final (el producto supone que las probabilidades indicadas son condicionales al eslabón previo).

**Sostiene como argumento metodológico** que alternar hipótesis rivales y pruebas capaces de excluirlas da estructura acumulativa a un programa; es la tesis del ensayo de Platt sobre inferencia fuerte, que es una defensa razonada y no un estudio de resultados de carrera.

**No sostiene** que exista una arquitectura óptima general. Depende de equipo, disciplina, financiación y tolerancia al riesgo.

**No sostiene** que seguir esta planificación mejore la probabilidad de obtener una plaza o una beca. Los procesos de selección incluyen factores que esta clase no mide.

## Laboratorio guiado
Diseña tres proyectos enlazados con hitos, dependencias y recursos.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Justifica por qué cada proyecto agrega conocimiento y no repite el anterior.

## Producto evaluable
Hoja de ruta de investigación.

## Verificación
- ¿El producto cumple el objetivo «construir una línea acumulativa»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Ejercicios graduados

**Ejercicio 1 (básico).** Indica si cada par tiene dependencia de artefacto, de resultado o ninguna: (a) validar una prueba de comprensión lectora y luego usarla en un experimento; (b) mostrar que la práctica espaciada funciona en un curso y luego estudiar qué intervalo es mejor en ese curso; (c) entrevistar docentes en marzo y analizar registros públicos en junio.

<details><summary>Solución</summary>

(a) Artefacto: se necesita el instrumento, cualquiera sea el resultado del experimento. (b) Resultado, al menos parcial: optimizar el intervalo de un efecto que no aparece carece de sentido. (c) Ninguna por lo descrito: la sucesión temporal no crea dependencia. Lo sería si las entrevistas decidieran qué registros analizar.

</details>

**Ejercicio 2 (intermedio).** Un programa tiene: A dura 6 meses; B dura 9 y requiere A; C dura 5 y requiere A; D dura 4 y requiere B y C. Calcula la duración mínima, la ruta crítica y la holgura de C.

<details><summary>Solución</summary>

A termina en el mes 6; B en el 15; C en el 11. D empieza cuando terminan ambas, en el mes 15, y acaba en el 19. Ruta crítica: A, B, D, de 19 meses. C puede retrasarse 4 meses sin mover el final. Esa holgura es el lugar natural para la tarea de duración más incierta que no esté ya en la ruta crítica.

</details>

**Ejercicio 3 (avanzado).** Escribe la tarjeta de hito para un proyecto de doce meses que pretende construir un corpus anotado de errores de razonamiento estadístico, sabiendo que el riesgo principal es que dos anotadores no coincidan. Incluye qué queda si se detiene.

<details><summary>Solución</summary>

Fecha: fin del mes 3. Evidencia: 200 respuestas anotadas de forma independiente por dos personas, con una medida de acuerdo elegida y un umbral fijado antes de anotar. Si se supera: escalar al corpus completo. Si no: dedicar un máximo de dos meses a revisar el esquema y volver a medir sobre respuestas nuevas, no sobre las ya discutidas. Si vuelve a fallar: detener. Queda el esquema, la matriz de desacuerdos y un informe sobre qué categorías no son distinguibles, que es útil para quien intente lo mismo.

</details>

## Errores frecuentes

1. **Llamar línea a una lista.** Si ningún resultado podría cambiar el proyecto siguiente, no hay acumulación, solo volumen.
2. **Poner lo más incierto en la base.** Todo lo posterior hereda el riesgo. Conviene probar temprano y barato, o desacoplar.
3. **Planificar paralelismo sin contar personas.** Dos ramas simultáneas con una sola investigadora son dos ramas lentas.
4. **Hitos sin consecuencia.** Se escriben para tranquilizar a quien financia. Si no hay una acción distinta según el resultado, no es un punto de decisión.
5. **Reescribir la historia al final.** Presentar la línea como si hubiera estado prevista borra los giros, que son parte de la evidencia. El registro versionado lo evita.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Acumulación | Proyectos intercambiables | Cada uno usa algo del anterior | Se explicita qué cambiaría ante el resultado opuesto |
| Dependencias | Solo calendario | Grafo con tipo de dependencia | Rediseño que reduce dependencias de resultado |
| Hitos | Fechas de informe | Umbral y acción por resultado | Incluye condición de abandono y tope de tiempo |
| Recursos | No se mencionan | Personas, permisos y plazos | Ruta crítica recalculada con capacidad real |
| Valor negativo | Todo depende de acertar | Conclusión prevista para el fallo | Cada proyecto deja un artefacto reutilizable |

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Fuentes de apoyo

- Platt, J. R. (1964). *Strong Inference*. Science. [DOI](https://doi.org/10.1126/science.146.3642.347) — Sostiene la idea de un programa que avanza excluyendo alternativas; lee la descripción del árbol de decisiones experimentales.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C. y Mellor, D. T. (2018). *The preregistration revolution*. Proceedings of the National Academy of Sciences. [DOI](https://doi.org/10.1073/pnas.1708274114) — Sostiene fijar planes e hitos antes de ver resultados y distinguir después lo que cambió; lee la distinción entre predicción y posdicción.

## Para seguir

- [B10C02 — Contribución de investigación doctoral](B10C02-contribucion-de-investigacion-doctoral.md): la unidad que esta clase encadena.
- [B11C01 — Escritura científica](../11-publicacion-cientifica/B11C01-escritura-cientifica.md): cómo comunicar cada eslabón de la línea.
- [B12C03 — Proyecto con equipos mixtos](../12-investigacion-interdisciplinaria/B12C03-proyecto-con-equipos-mixtos.md): cuando las ramas paralelas pertenecen a personas de campos distintos.
- [Solución orientativa de esta clase](../../solutions/B10C03.md). Ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B10C02 · Contribución de investigación doctoral](B10C02-contribucion-de-investigacion-doctoral.md) | [Bloque 10](README.md) · [Índice](../INDEX.md) | [B11C01 · Escritura científica →](../11-publicacion-cientifica/B11C01-escritura-cientifica.md) |
<!-- /nav -->
