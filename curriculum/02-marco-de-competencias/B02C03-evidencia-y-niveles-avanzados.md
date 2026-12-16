<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B02C02 · Reconocimiento de experiencia previa](B02C02-reconocimiento-de-experiencia-previa.md) | [Bloque 02](README.md) · [Índice](../INDEX.md) | [B03C01 · Recuperación activa y práctica espaciada →](../03-metodologias-de-aprendizaje/B03C01-recuperacion-activa-y-practica-espaciada.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B02C03 — Evidencia y niveles avanzados

Bloque: Marco de competencias · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Diferenciar aplicación, integración y aporte original.

## Concepto y glosario
Un proyecto avanzado integra conocimiento; un aporte original debe situarse frente a lo ya conocido y someterse a crítica.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura
Un técnico de una empresa de reparto (caso ficticio) programó un optimizador de rutas que redujo los kilómetros diarios de su flota. Un profesor le sugiere presentarlo como trabajo de investigación. Un asistente de IA, al que le describe el proyecto, redacta una introducción que dice: «Este trabajo propone un enfoque novedoso para el problema de ruteo de vehículos».

El problema de ruteo de vehículos lleva décadas estudiándose. El técnico usó una biblioteca abierta, ajustó restricciones de su ciudad e integró el resultado con el sistema de pedidos. Eso puede ser un trabajo profesional excelente. Lo que todavía no sabe nadie es si contiene algo que la comunidad del área no supiera.

Tiene que decidir qué firmar. Si escribe «novedoso», hace una afirmación sobre la literatura que no ha revisado y que un revisor puede derribar con una sola referencia. Si escribe «informe de implementación», quizá deje sin explorar algo genuino: descubrió que una heurística habitual empeora cuando las ventanas de entrega se concentran a mediodía. Esta clase le da las preguntas para ubicar cada parte de su trabajo en el nivel de afirmación que puede sostener.

> 💡 **Ejemplo breve.** Crear una aplicación de rutas no es por sí solo investigación; probar un método nuevo frente a referencias podría generar una contribución.

![Embudo con los filtros que debe superar una afirmación de aporte original](../../assets/diagramas/clases/B02C03.svg)

## Conceptos clave en detalle

**Aplicación.** Uso competente de un método conocido en un problema dado. *Definición operacional:* el éxito se juzga contra los requisitos del problema. *Contraejemplo:* mostrar que un método conocido falla sistemáticamente bajo una condición no documentada excede la aplicación.

**Integración.** Combinación justificada de métodos o saberes existentes para resolver un problema que ninguno resolvía solo. *Definición operacional:* puedes retirar un componente y mostrar qué deja de funcionar. *Contraejemplo:* usar tres bibliotecas en el mismo programa no es integración en este sentido si ninguna decisión depende de combinarlas.

**Aporte original.** Afirmación, método, dato o interpretación que modifica lo que una comunidad puede sostener. *Definición operacional:* se enuncia como diferencia respecto del antecedente más cercano, con evidencia y abierta a refutación. *Contraejemplo:* ser el primero en hacer algo en tu empresa es novedad local, no aporte al área.

**Antecedente más cercano.** Trabajo previo que más se parece a lo que afirmas. *Definición operacional:* aquel que un revisor adverso citaría para decir «esto ya estaba». *Contraejemplo:* un manual introductorio del área no cumple esa función.

**Línea base.** Alternativa contra la que se compara un resultado. *Definición operacional:* es un método razonable que un especialista usaría hoy, ejecutado con un esfuerzo de ajuste comparable al tuyo. *Contraejemplo:* comparar contra rutas trazadas a mano infla cualquier mejora algorítmica.

**Revisión independiente.** Examen por alguien con competencia y sin interés en el resultado. *Definición operacional:* puede acceder a los materiales, puede decir que no y su respuesta queda registrada. *Contraejemplo:* pedirle a un modelo de lenguaje que evalúe la originalidad del texto que él mismo redactó.

## Desarrollo

### Tres preguntas, tres cargas de prueba
Los niveles no ordenan personas ni méritos. Ordenan lo que hay que demostrar.

| Nivel | Pregunta que responde | Evidencia mínima | Revisor adecuado | Cómo se cae |
|---|---|---|---|---|
| Aplicación | ¿Resuelve el problema? | Pruebas contra requisitos | Usuario o par profesional | Falla en operación |
| Integración | ¿Por qué esta combinación? | Comparación al retirar componentes | Especialista | Un componente sobraba |
| Aporte original | ¿Qué no se sabía? | Búsqueda documentada, línea base, resultado reproducible | Revisor independiente del área | Ya estaba hecho o no se reproduce |

### La originalidad se sostiene por contraste
No existe una prueba directa de que algo sea nuevo. Lo que se construye es un argumento con tres partes: dónde busqué, qué es lo más parecido que encontré y en qué difiere lo mío. Sin la primera parte, «no encontré nada» no informa. Además, qué cuenta como original varía: Guetzkow, Lamont y Mallard (2004) documentaron que evaluadores de humanidades y ciencias sociales reconocen como originales cosas de tipos distintos, incluidos enfoques, datos o temas y no solo resultados.

### El embudo de la afirmación

```mermaid
flowchart TD
    A[Creo que esto es nuevo] --> B{¿Búsqueda documentada?}
    B -->|No| Z[Solo puedo afirmar: no lo conocía]
    B -->|Sí| C{¿Difiere del antecedente más cercano?}
    C -->|No| Y[Replicación o aplicación]
    C -->|Sí| D{¿Resiste una línea base justa?}
    D -->|No| X[Diferencia sin mejora demostrada]
    D -->|Sí| E{¿Otra persona lo reproduce y lo critica?}
    E -->|No todavía| W[Candidato a aporte]
    E -->|Sí| V[Aporte sostenible por ahora]
```

Ninguna salida es un fracaso. Una replicación bien hecha es valiosa: el proyecto de Open Science Collaboration (2015) repitió 100 estudios de psicología precisamente porque saber qué se sostiene es conocimiento.

### Límites y el papel de la IA
Un asistente puede ayudarte a encontrar vocabulario de búsqueda, a formular la objeción más fuerte o a revisar tu comparación. No puede certificar ausencia de antecedentes: no sabe lo que no está en sus fuentes y puede producir referencias inexistentes. Y ninguna matriz de esta clase otorga un grado: qué se exige para un máster o un doctorado lo determina cada institución, con normas propias que debes comprobar en su versión vigente.

## Ejemplo trabajado paso a paso
El técnico quiere sostener su observación sobre ventanas de entrega. Cifras **ficticias**.

1. **Enuncia la afirmación mínima.** «Con más de la mitad de las entregas concentradas entre 12:00 y 14:00, la heurística A produce rutas más largas que la heurística B».
2. **Busca y documenta.** Tres bases, seis combinaciones de términos, fecha de búsqueda. 140 resultados, 18 leídos por resumen, 5 a texto completo.
3. **Identifica el antecedente más cercano.** Un artículo compara A y B con ventanas distribuidas uniformemente. No reporta el caso concentrado.
4. **Define la línea base.** B con sus parámetros ajustados durante las mismas 4 horas que se dedicaron a ajustar A.
5. **Compara.** En 30 días de pedidos: media de 412 km con A y 381 km con B. Diferencia: 31 km, un 7,5 % de 412.
6. **Controla con el caso contrario.** En 30 días con ventanas dispersas: 366 km con A y 370 km con B. El efecto no aparece, como predecía la afirmación.
7. **Delimita.** Una ciudad, una flota, 60 días. No autoriza a hablar de «ruteo urbano» en general.
8. **Llena la matriz competencia-producto-revisor.**

| Parte | Nivel | Producto | Revisor |
|---|---|---|---|
| Integración con pedidos | Aplicación | Sistema en uso | Jefe de operaciones |
| Restricciones de la ciudad en el optimizador | Integración | Informe con retiro de componentes | Especialista en logística |
| Efecto de ventanas concentradas | Candidato a aporte | Nota técnica con datos y código | Investigador externo |

9. **Redacta la frase firmable.** «En nuestra operación observamos que A rinde peor que B con ventanas concentradas; no encontramos este caso en la búsqueda documentada y ponemos a disposición los materiales para su réplica».

## Laboratorio guiado
Diseña productos distintos para niveles profesional, especialista y de investigación sobre un mismo problema.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Explica qué evidencia faltaría para sostener originalidad.

## Producto evaluable
Matriz competencia-producto-revisor.

## Verificación
- ¿El producto cumple el objetivo «diferenciar aplicación, integración y aporte original»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Qué sostiene la evidencia y qué no
**Se sostiene** que la valoración de originalidad depende en parte de normas disciplinares, y que resultados publicados pueden no replicarse, por lo que la comprobación independiente tiene valor propio.

**Está en discusión** cómo medir originalidad de forma general. Los indicadores basados en citas u otras señales capturan cosas distintas y con sesgos conocidos.

**No se sostiene** que una búsqueda, por amplia que sea, demuestre que nadie hizo algo antes, ni que la calidad de la redacción o el juicio favorable de un modelo de lenguaje sean evidencia de aporte.

## Ejercicios graduados

**1. Básico.** Ubica en un nivel: (a) montar un panel de ventas con una herramienta comercial; (b) combinar reconocimiento de texto y reglas contables para conciliar facturas, mostrando qué falla sin cada parte; (c) mostrar con datos y réplica que un preprocesamiento habitual introduce un sesgo no descrito.

<details><summary>Solución</summary>

(a) Aplicación. (b) Integración: la evidencia clave es qué falla al retirar cada componente. (c) Candidato a aporte original; dejará de ser candidato cuando exista búsqueda documentada, comparación con el antecedente más cercano y revisión independiente.
</details>

**2. Intermedio.** Reescribe en versión firmable: «Nuestro chatbot es el primero en mejorar la atención a pacientes en español».

<details><summary>Solución</summary>

Hay tres afirmaciones sin sostener: prioridad («el primero»), efecto causal («mejorar») y alcance («pacientes en español»). Versión firmable: «Implementamos un asistente en español en la recepción de una clínica; durante el periodo observado, el tiempo mediano de respuesta a consultas administrativas fue menor que en el trimestre anterior. No comparamos con un grupo control ni revisamos sistemáticamente sistemas anteriores». Las cifras concretas irían donde existan.
</details>

**3. Avanzado.** Un método propio alcanza 91 % de exactitud frente a 84 % de la línea base. Descubres que ajustaste tu método con 200 combinaciones de parámetros sobre el conjunto de prueba y corriste la línea base con valores por defecto. ¿Qué queda en pie?

<details><summary>Solución</summary>

De la comparación, nada que sostenga superioridad. Hay dos fallas independientes: esfuerzo de ajuste desigual y selección de parámetros sobre el conjunto de prueba, que sesga el 91 % al alza. Reparación: separar validación y prueba, dar el mismo presupuesto de ajuste a ambos métodos, evaluar una sola vez en datos no tocados y reportar la diferencia que resulte. El hecho de haber encontrado el problema pertenece al registro. Si la ventaja desaparece, la afirmación baja en el embudo a «diferencia sin mejora demostrada».
</details>

## Errores frecuentes
- **Confundir nuevo para mí con nuevo.** La sensación de descubrimiento es idéntica en ambos casos.
- **Comparar contra una línea base débil.** Produce mejoras grandes que no informan sobre el método.
- **Inferir nivel por dificultad.** Un trabajo puede ser muy arduo y ser aplicación.
- **Buscar antecedentes solo con el propio vocabulario.** Otras comunidades nombran distinto el mismo problema.
- **Extender el alcance en la redacción.** La prueba fue en una flota y la conclusión habla de logística.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Diferenciación de niveles | Todo se llama investigación | Tres productos distintos sobre un problema | Descompone un mismo trabajo en partes de distinto nivel |
| Antecedentes | «No encontré nada» | Búsqueda documentada | Antecedente más cercano y diferencia explícita |
| Comparación | Sin línea base | Línea base razonable | Mismo esfuerzo de ajuste y caso de control |
| Alcance | Generaliza | Declara límites | Frase firmable con materiales para réplica |

## Fuentes de apoyo
- Guetzkow, J., Lamont, M. y Mallard, G. (2004). *What is originality in the humanities and the social sciences?* American Sociological Review, 69(2), 190–212. [DOI](https://doi.org/10.1177/000312240406900203) — Sostiene que la originalidad se reconoce de formas distintas según el campo; lee la tipología.
- Open Science Collaboration (2015). *Estimating the reproducibility of psychological science*. Science, 349(6251). [DOI](https://doi.org/10.1126/science.aac4716) — Sostiene el valor de la réplica independiente; lee resumen y discusión.

## Para seguir
- [B04C02 — Revisión del estado del arte](../04-metodologia-cientifica/B04C02-revision-del-estado-del-arte.md): cómo hacer la búsqueda que aquí se exige.
- [B10C02 — Contribución de investigación doctoral](../10-trayectorias-avanzadas/B10C02-contribucion-de-investigacion-doctoral.md): el nivel de aporte desarrollado.
- [B11C02 — Replicación y artefactos abiertos](../11-publicacion-cientifica/B11C02-replicacion-y-artefactos-abiertos.md): cómo dejar el trabajo en condiciones de ser reproducido.
- [Solución orientativa de la prueba de autonomía](../../solutions/B02C03.md). Ábrela solo después de tu intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B02C02 · Reconocimiento de experiencia previa](B02C02-reconocimiento-de-experiencia-previa.md) | [Bloque 02](README.md) · [Índice](../INDEX.md) | [B03C01 · Recuperación activa y práctica espaciada →](../03-metodologias-de-aprendizaje/B03C01-recuperacion-activa-y-practica-espaciada.md) |
<!-- /nav -->
