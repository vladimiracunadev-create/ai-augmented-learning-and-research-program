<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B13C02 · Diseño comparativo de intervención](B13C02-diseno-comparativo-de-intervencion.md) | [Bloque 13](README.md) · [Índice](../INDEX.md) | [B13C04 · Datos faltantes y abandono →](B13C04-datos-faltantes-y-abandono.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B13C03 — Interpretación y mejora continua

Bloque: Analítica de aprendizaje · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Tomar decisiones a partir de resultados limitados.

## Concepto y glosario
Un resultado nulo o incierto puede informar cambios; no se debe seleccionar solo métricas favorables.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Terminó el piloto de un módulo de redacción técnica asistida por IA. El informe tiene cuatro líneas: las horas por entrega bajaron de 6 a 4; la nota de los textos entregados subió de 72 a 84; la nota en una redacción sin asistencia quedó en 71, contra 73 de la cohorte anterior; y 5 de 18 participantes dejaron de entregar en la segunda mitad. Los números son ficticios.

A las tres de la tarde hay reunión. Una persona del equipo quiere extender el módulo a todo el programa y ya redactó el titular: «33 % menos de tiempo y 12 puntos más». Otra quiere cancelarlo: «no aprendieron nada y perdimos a más de un cuarto del grupo». Ambas están leyendo la misma tabla y ambas están dejando líneas fuera.

Tu tarea es llevar a la reunión algo mejor que una tercera opinión: una regla de decisión que habría servido igual si los números hubieran salido al revés, y una propuesta de próxima prueba cuyo resultado pueda hacerte cambiar de posición.

> 💡 **Ejemplo breve.** La IA reduce tiempo pero también retención: un ahorro no justifica por sí solo adoptar el método.

![Árbol de decisión para ampliar, repetir, ajustar o detener una intervención](../../assets/diagramas/clases/B13C03.svg)

## Conceptos clave en detalle

**Criterio de éxito previo.** Condición sobre los resultados, fijada antes de observarlos, que autoriza una acción. *Definición operacional:* indica métrica, umbral, momento y acción asociada, y tiene fecha anterior a los datos. *Contraejemplo:* «consideraremos exitoso el piloto si vemos mejoras relevantes»; siempre habrá algo que se pueda llamar mejora relevante.

**Criterio de parada.** Condición que obliga a detener la intervención con independencia de sus beneficios en otras métricas. *Definición operacional:* se evalúa en momentos definidos y nombra a la persona que puede ejecutar la detención. *Contraejemplo:* «revisaremos si hay problemas»: no dice qué problema, cuándo ni quién.

**Resultado nulo.** Resultado en que la diferencia observada es pequeña respecto de lo que se consideraba importante. *Definición operacional:* se informa con la estimación y su precisión, y se distingue si los datos excluyen efectos relevantes o simplemente no permiten saberlo. *Contraejemplo:* llamar nulo a un piloto de cinco personas cuyos resultados van de −15 a +15; eso es un resultado incierto.

**Selección de métricas favorables.** Elegir qué resultados se informan o se destacan en función de su signo. *Definición operacional:* el conjunto de métricas del informe difiere del conjunto recogido o planificado, sin que la diferencia se declare. *Contraejemplo:* añadir una métrica no prevista porque apareció un problema inesperado, rotulándola como exploratoria, no es selección.

## Desarrollo

### Antes: convertir valores en umbrales

La parte difícil de un criterio previo no es estadística sino valorativa. Hay que responder: ¿cuánta pérdida de autonomía aceptarías a cambio de cuánto ahorro de tiempo? Si la respuesta es «ninguna», la autonomía es una guarda y el tiempo solo desempata. Si es «hasta tres puntos», ese número debe estar escrito. Un ejercicio útil es la carta al futuro: redacta tres informes ficticios posibles (muy bueno, ambiguo, malo) y decide qué harías con cada uno antes de tener el verdadero. Los casos en que dudas revelan los umbrales que faltan.

### Después: la tabla de decisiones

Con una métrica principal (autonomía) y una secundaria (tiempo), los casos se pueden enumerar:

| Autonomía | Tiempo | Acción por defecto | Qué debe acompañarla |
|---|---|---|---|
| Mejora sobre el umbral | Igual o menor | Ampliar con monitoreo | Plan de réplica en otra cohorte |
| Dentro del margen aceptado | Menor | Repetir con mayor precisión | Prueba diferida antes de generalizar |
| Dentro del margen aceptado | Igual o mayor | Ajustar | Hipótesis sobre qué componente cambiar |
| Cae más que el margen | Cualquiera | Detener esa versión | Aviso y apoyo a quienes participaron |
| No se pudo medir | Cualquiera | No decidir sobre eficacia | Arreglar el instrumento |

### El ciclo completo

```mermaid
flowchart TD
    A[Criterios y guardas escritos] --> B[Ejecutar]
    B --> C{¿Criterio de parada?}
    C -->|Sí| D[Detener y documentar daño]
    C -->|No| E[Análisis planificado]
    E --> F[Aplicar tabla de decisiones]
    F --> G[Registro de decisión]
    G --> H[Próxima prueba que podría contradecirla]
    H --> A
```

La última caja distingue la mejora continua de la justificación continua. Una próxima prueba está bien diseñada si puedes decir de antemano qué resultado te haría revertir la decisión.

## Ejemplo trabajado paso a paso

Piloto **ficticio** de un tutor para ejercicios de probabilidad. Criterios escritos antes: métrica principal, prueba autónoma a 30 días; margen tolerado, hasta 3 puntos por debajo del grupo de referencia; parada, abandono mayor a 30 % en cualquier brazo.

1. **Comprueba la parada.** Empezaron 20 con tutor y 20 con guía. Terminaron 17 y 18. Abandono: 15 % y 10 %. No se activa.
2. **Calcula la principal.** Medias a 30 días entre quienes terminaron: tutor 68, guía 74. Diferencia: −6 puntos.
3. **Calcula la secundaria.** Horas medias: tutor 7,5 y guía 10. Ahorro: 2,5 horas, es decir 25 % de las 10 horas de referencia.
4. **Sensibilidad al abandono.** Supón el escenario más favorable razonable: los 3 ausentes del tutor habrían sacado 74 y los 2 ausentes de la guía también 74. Tutor: (17 × 68 + 3 × 74)/20 = 68,9. Guía: (18 × 74 + 2 × 74)/20 = 74. Diferencia: −5,1. Sigue fuera del margen de 3.
5. **Aplica la tabla.** La autonomía cae más que el margen. Acción por defecto: detener esta versión, aunque el ahorro de tiempo sea atractivo.
6. **Formula una hipótesis de mecanismo.** Los registros muestran que el tutor entregaba la solución completa al segundo intento fallido. Hipótesis: esa regla reduce la práctica de recuperación. Es una hipótesis, no un hallazgo.
7. **Diseña la próxima prueba.** Versión nueva que exige tres intentos y devuelve pistas graduadas; mismo resultado principal, mismo margen. Predicción que la refutaría: diferencia a 30 días otra vez peor que −3.
8. **Escribe el registro.** «Fecha X. Se detiene la versión 1 por diferencia de −6 puntos (−5,1 en escenario favorable de abandono) frente a un margen de −3. El ahorro de 2,5 horas no compensa bajo los criterios fijados. Se autoriza un piloto de la versión 2. Revisa: responsable del curso».

## Qué sostiene la evidencia y qué no

**Sostiene** que la flexibilidad para elegir análisis y resultados después de ver los datos puede producir hallazgos que parecen sólidos y no lo son; Simmons, Nelson y Simonsohn (2011) lo demostraron con simulaciones y experimentos en psicología. **Sostiene también** que desempeño durante el estudio y retención posterior pueden divergir, por lo que decidir con la medición más temprana es arriesgado (Roediger y Karpicke, 2006).

**No sostiene** que exista un margen tolerable universal, ni que un criterio previo sea correcto por el hecho de ser previo: puede estar mal elegido y requerir revisión declarada. Tampoco sostiene que la explicación del paso 6 sea cierta; un mecanismo verosímil encontrado después de ver el resultado es material para la siguiente prueba.

## Laboratorio guiado
Establece criterios de éxito previos y crea tabla de decisiones para resultados contradictorios.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Decide si repetir, ajustar o detener una intervención y explica por qué.

## Producto evaluable
Informe de decisión y próxima prueba.

## Verificación
- ¿El producto cumple el objetivo «tomar decisiones a partir de resultados limitados»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Convierte en criterio de éxito previo la frase: «seguiremos con las tarjetas de repaso si a la gente le sirven».

<details><summary>Solución</summary>

Por ejemplo: «Seguiremos con las tarjetas el próximo semestre si, en la prueba sin material aplicada 28 días después de la unidad 3, al menos 70 % de quienes empezaron alcanza 75 puntos, y si el tiempo medio declarado de uso no supera 90 minutos semanales». Hay métrica, umbral, momento, denominador (quienes empezaron) y acción. «A la gente le sirven» podría haberse resuelto con una encuesta de satisfacción, que mide otra cosa.

</details>

**Ejercicio 2 (intermedio).** Una escuela selecciona a los 15 estudiantes con peor nota en un diagnóstico de 10 preguntas, les da un taller y vuelve a medir: suben de 38 a 52. Da dos explicaciones que no requieran que el taller funcione y un cambio de diseño que ayude a distinguirlas.

<details><summary>Solución</summary>

Primera: regresión a la media. Con solo 10 preguntas, parte de quienes quedaron últimos tuvo un mal día, y en la segunda medición se acercará a su nivel habitual. Segunda: familiaridad con el formato de la prueba o instrucción ordinaria recibida entre ambas fechas. Cambio de diseño: identificar a 30 elegibles con la misma regla y sortear 15 al taller y 15 a lista de espera, midiendo a ambos en las mismas fechas. Si la lista de espera sube a 50, casi toda la «mejora» tenía otra explicación.

</details>

**Ejercicio 3 (avanzado).** Escribe la tabla de decisiones para un piloto de retroalimentación automática de código donde la métrica principal es «errores encontrados sin ayuda en un programa nuevo» y hay dos secundarias: tiempo y confianza autoinformada. Incluye qué haces si sube la confianza y baja la métrica principal.

<details><summary>Solución</summary>

Una solución razonable: (a) principal sube al menos el umbral y tiempo no crece más de 20 %: ampliar a una segunda cohorte; (b) principal dentro del margen y tiempo baja: repetir con medición diferida; (c) principal dentro del margen y tiempo sube: ajustar o retirar el componente más costoso; (d) principal cae más que el margen: detener la versión, con independencia de tiempo y confianza; (e) confianza sube y principal baja: detener y registrar un posible problema de calibración, añadir en la siguiente prueba una estimación previa del propio puntaje para medir el desajuste. La confianza no aparece en ninguna fila como razón para ampliar: es un descriptor.

</details>

## Errores frecuentes

1. **Escribir el umbral después de conocer el resultado.** El umbral tiende a ubicarse justo del lado que autoriza lo que ya se quería hacer.
2. **Compensar una guarda con una secundaria.** Si la autonomía es condición, ninguna cantidad de horas ahorradas la compra.
3. **Leer «no significativo» como «no hay efecto».** Sin mirar la precisión, se confunde un estudio débil con un resultado nulo informativo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Criterios previos | Cualitativos o posteriores | Métrica, umbral, momento y acción | Incluye criterio de parada con responsable |
| Tratamiento de contradicciones | Elige la métrica favorable | Aplica una tabla de decisiones | Justifica la tabla con los valores en juego |
| Lectura de ausencias | Ignora abandono | Informa denominadores | Hace análisis de sensibilidad |
| Decisión | No se toma o no se explica | Repetir, ajustar o detener con razones | Documenta la alternativa descartada |
| Próxima prueba | «Seguir observando» | Cambio concreto y medible | Declara qué resultado revertiría la decisión |

## Fuentes de apoyo

- Simmons, J. P., Nelson, L. D. y Simonsohn, U. (2011). *False-Positive Psychology*. Psychological Science. [DOI 10.1177/0956797611417632](https://doi.org/10.1177/0956797611417632) — Sostiene que la flexibilidad posterior a los datos infla falsos positivos. Lee la demostración y los requisitos propuestos a autores.
- Barnett, A. G. (2004). *Regression to the mean: what it is and how to deal with it*. International Journal of Epidemiology. [DOI 10.1093/ije/dyh299](https://doi.org/10.1093/ije/dyh299) — Sostiene el concepto de regresión a la media del ejercicio 2. Lee la definición y los remedios de diseño.
- Roediger, H. L. y Karpicke, J. D. (2006). *Test-Enhanced Learning*. Psychological Science. [DOI 10.1111/j.1467-9280.2006.01693.x](https://doi.org/10.1111/j.1467-9280.2006.01693.x) — Sostiene que no conviene decidir solo con la medición inmediata. Lee la comparación entre intervalos.

## Para seguir

- [B13C02 — Diseño comparativo de intervención](B13C02-diseno-comparativo-de-intervencion.md): de dónde salen las comparaciones que aquí se interpretan.
- [B16C02 — Preregistro y replicación](../16-validacion-del-programa/B16C02-preregistro-y-replicacion.md): la versión formal de fijar criterios antes.
- [B16C03 — Auditoría final y evolución](../16-validacion-del-programa/B16C03-auditoria-final-y-evolucion.md): la misma lógica aplicada al programa completo.
- [Solución orientativa de B13C03](../../solutions/B13C03.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B13C02 · Diseño comparativo de intervención](B13C02-diseno-comparativo-de-intervencion.md) | [Bloque 13](README.md) · [Índice](../INDEX.md) | [B13C04 · Datos faltantes y abandono →](B13C04-datos-faltantes-y-abandono.md) |
<!-- /nav -->
