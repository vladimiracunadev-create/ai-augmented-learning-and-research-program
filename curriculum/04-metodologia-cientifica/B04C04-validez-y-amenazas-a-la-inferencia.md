<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C03 · Diseño y análisis de investigación](B04C03-diseno-y-analisis-de-investigacion.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C05 · Inferencia causal →](B04C05-inferencia-causal.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B04C04 — Validez y amenazas a la inferencia

Bloque: Metodología científica · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Anticipar explicaciones rivales antes de recolectar datos.

## Concepto y glosario
Validez es el grado en que la evidencia disponible sostiene una inferencia determinada para un uso determinado. No es una propiedad del test ni del estudio en abstracto: el mismo dato puede sostener una frase y no otra. Una amenaza a la validez es una explicación rival que produciría los mismos datos aunque la conclusión fuera falsa.

![El grupo seleccionado por su mal pretest sube de 40,5 a 50,3 en una simulación sin ninguna intervención](../../assets/diagramas/clases/B04C04.svg)

## Caso de apertura

Una profesora aplica un diagnóstico de álgebra a 400 estudiantes, selecciona a los 40 con peor puntuación y les ofrece seis semanas con un tutor de IA. Al volver a examinarlos, su media ha subido diez puntos. La facultad quiere financiar el programa y le pide el informe el viernes.

Ella sospecha que algo no cierra. Esos 40 fueron elegidos por tener un mal día o un mal nivel, y no sabe en qué proporción. Además cursaron seis semanas de clases normales, ya conocían el formato del examen y tres dejaron de venir. Cada una de esas cosas puede subir la media sin que el tutor haya hecho nada.

Tiene que decidir qué firma. Puede presentar los diez puntos y añadir un párrafo de limitaciones al final, donde nadie lo leerá. Puede decir que no se puede concluir nada, lo que es cierto y poco útil. O puede entregar una tabla de explicaciones rivales, indicar cuáles puede descartar con datos que ya tiene y proponer el cambio de diseño mínimo que descartaría las demás. La tercera salida habría sido mucho más barata en septiembre, antes de recolectar.

## Conceptos clave en detalle

**Explicación rival.** Proceso alternativo capaz de generar el resultado observado. *Definición operacional:* puedes completar la frase «aunque la intervención no hiciera nada, veríamos esto porque…». *Contraejemplo:* «puede haber otros factores» no nombra ningún proceso y no se puede contrastar.

**Validez de constructo.** Correspondencia entre lo que se mide o manipula y el concepto del que se habla. *Definición operacional:* hay evidencia de que el indicador se comporta como debería hacerlo el constructo y no como otra cosa. *Contraejemplo:* un examen de álgebra con enunciados largos, aplicado a estudiantes que leen en su segunda lengua, mide en parte comprensión lectora.

**Validez interna.** Grado en que la diferencia observada puede atribuirse a la causa propuesta dentro del estudio. *Definición operacional:* la lista de rivales plausibles está escrita y cada una tiene un control, un dato o un estado de «abierta». *Contraejemplo:* una correlación muy estable puede replicarse cien veces y seguir confundida.

**Regresión a la media.** Tendencia de quienes fueron seleccionados por una medición extrema a puntuar menos extremo al medirse de nuevo, cuando la medida contiene ruido. *Definición operacional:* aparece en un grupo seleccionado igual y no intervenido. *Contraejemplo:* si toda la población mejora por igual, sin selección por extremos, el cambio tiene otra explicación.

## Desarrollo

### Un catálogo para interrogar el propio diseño

Campbell (1957) sistematizó una familia de amenazas para experimentos en contextos sociales que sigue siendo un excelente instrumento de preguntas. En versión de trabajo:

| Amenaza | Pregunta que hay que hacerse | Control típico |
|---|---|---|
| Historia | ¿Qué más pasó entre las dos mediciones? | Grupo de comparación simultáneo |
| Maduración | ¿Habrían cambiado igual con el tiempo? | Grupo de comparación, serie previa |
| Efecto de la prueba | ¿Haber hecho el pretest mejora el postest? | Formas paralelas, grupo sin pretest |
| Instrumentación | ¿Cambió el instrumento o quien califica? | Pauta fija, calificación ciega |
| Regresión | ¿Se eligió a la gente por un valor extremo? | Asignación aleatoria dentro de los extremos |
| Selección | ¿Los grupos diferían antes? | Aleatorización |
| Mortalidad | ¿Quién dejó de estar y por qué? | Registro de abandonos, análisis por asignación |

### El mecanismo de la regresión, visto en código

La amenaza menos intuitiva se entiende mejor fabricándola. El programa crea 5.000 personas con un nivel real, les toma dos mediciones con ruido y **no interviene sobre nadie**.

```python
import random, statistics as st
rng = random.Random(4)
real = [rng.gauss(60, 8) for _ in range(5000)]
pre = [r + rng.gauss(0, 8) for r in real]
post = [r + rng.gauss(0, 8) for r in real]  # sin ninguna intervención
peores = sorted(range(5000), key=pre.__getitem__)[:500]
a = st.mean(pre[i] for i in peores)
b = st.mean(post[i] for i in peores)
print(f"pre={a:.1f} post={b:.1f} cambio={b - a:+.1f}")
```

Imprime `pre=40.5 post=50.3 cambio=+9.8`. El 10 % con peor pretest «mejora» casi diez puntos sin tutor, sin clases y sin paso del tiempo. Fueron seleccionados en parte por su nivel y en parte por un error de medición desfavorable, y el error no se repite. Cuanto menos fiable el instrumento y más extrema la selección, mayor el efecto.

### Anticipar: el ensayo previo del fracaso

El procedimiento de esta clase tiene cinco pasos y se hace antes de recolectar. Escribe la frase que querrías publicar. Imagina que los datos salen exactamente como esperas. Redacta tres cartas de un revisor hostil que acepta tus datos y niega tu conclusión. Para cada carta, identifica la observación que daría resultados distintos según tengas razón tú o el revisor. Por último, decide qué entra en el diseño, qué se medirá como covariable o control y qué quedará como límite declarado.

```mermaid
flowchart TD
    A[Frase que quiero sostener] --> B[Listar rivales]
    B --> C{¿Hay una observación que la distinga?}
    C -->|Sí, y es viable| D[Cambiar el diseño]
    C -->|Sí, pero es cara| E[Declarar como límite]
    C -->|No| F[Reformular la frase]
    F --> B
```

### Límites y tensiones

No todas las validezas se maximizan a la vez. Controlar mucho el contexto mejora la interna y puede empeorar la externa. Además, la flexibilidad en el análisis es una amenaza que aparece después de recolectar: Simmons, Nelson y Simonsohn (2011) mostraron con simulaciones y experimentos que decisiones como elegir entre variables dependientes o seguir añadiendo participantes hasta obtener significación elevan mucho la tasa de falsos positivos. Por eso el plan de análisis forma parte del diseño. Finalmente, la lista de rivales nunca es completa; su función es hacer visibles las plausibles, no certificar que no existen otras.

## Ejemplo trabajado paso a paso

Se rehace el caso de apertura con datos **ficticios**.

1. **Resultado bruto.** Los 40 seleccionados pasan de 41 a 51: +10 puntos.
2. **Rival 1, regresión.** La profesora localiza la cohorte anterior, donde no hubo tutor. Sus 40 peores pasaron de 42 a 49 en las mismas fechas: +7.
3. **Comparar cambios.** La diferencia entre cambios es 10 − 7 = 3 puntos. El grueso de la mejora ocurre también sin programa.
4. **Rival 2, mortalidad.** Tres personas no rindieron el postest y la media de 51 corresponde a 37. Si esas tres hubieran obtenido su puntuación inicial, supongamos 35 cada una, la media final sería (37·51 + 3·35)/40 = (1.887 + 105)/40 = 49,8.
5. **Releer.** Con ese supuesto, la mejora es de 8,8 y la diferencia con la cohorte anterior baja a 1,8. (El pretest de 41 incluye a los 40.)
6. **Rival 3, historia.** La cohorte anterior tuvo otro docente. Esta amenaza queda abierta: ningún dato disponible la separa.
7. **Redacción.** «La mejora observada es en su mayor parte compatible con regresión a la media y progreso habitual. No hay base para atribuir diez puntos al tutor».
8. **Cambio de diseño.** El semestre siguiente se seleccionan los 80 peores y se sortea quiénes reciben el tutor primero. Ambos grupos comparten selección, fechas, docente y examen, con lo que varias rivales dejan de distinguir entre ellos.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que la selección por valores extremos en medidas ruidosas produce cambios aparentes sin intervención: es una consecuencia matemática y la simulación lo reproduce.

**Sostiene con firmeza** que la flexibilidad analítica no declarada infla los falsos positivos (Simmons, Nelson y Simonsohn, 2011).

**Sostiene como marco** la utilidad de catalogar amenazas (Campbell, 1957) y de tratar la validez como un argumento sobre el significado e interpretación de puntuaciones (Messick, 1995). Cuál es la mejor taxonomía sigue siendo discutido.

## Laboratorio guiado
Toma un estudio tuyo en preparación o un informe público que concluya que «X mejoró Y».

1. Copia la frase central sin suavizarla.
2. Recorre las siete amenazas de la tabla y escribe, para cada una, «no aplica porque…» o la versión concreta de la rival.
3. Ordena las tres más plausibles y diseña para cada una la observación que la distinguiría.
4. Ejecuta el código de la clase cambiando el ruido de medición de 8 a 4 y a 16. Predice antes en qué dirección se moverá el cambio aparente y anota si acertaste.
5. Cuando uses una IA, pídele solo rivales adicionales a tu lista y marca cuáles eran pertinentes.

## Autonomía y transferencia
Sin IA: una empresa anuncia que los equipos con más accidentes el año pasado redujeron sus accidentes un 30 % tras un curso de seguridad. Escribe tres explicaciones rivales y el diseño más barato que distinguiría la principal de ellas del efecto del curso.

## Producto evaluable
Matriz de amenazas de una página: frase a sostener, rivales, observación discriminante, decisión de diseño y límites que quedan abiertos, fechada antes de recolectar.

## Verificación
- ¿Cada rival nombra un proceso concreto?
- ¿Al menos un cambio de diseño se deriva de la matriz?
- ¿Distingues lo descartado con datos de lo descartado con argumentos?
- ¿La frase final es compatible con las amenazas que quedaron abiertas?

## Ejercicios graduados

**Ejercicio 1 (básico).** Nombra la amenaza principal en cada caso: (a) la prueba final la califica quien diseñó la intervención y sabe quién la recibió; (b) la mitad del grupo con IA abandonó antes del examen; (c) entre pretest y postest se publicó la guía oficial de soluciones.

<details><summary>Solución</summary>

(a) Instrumentación, por cambio en el criterio de quien mide; se controla con calificación ciega y pauta fija. (b) Mortalidad; hay que reportar quién abandonó y analizar a todos los asignados. (c) Historia; un grupo de comparación simultáneo estaría expuesto a la misma guía.

</details>

**Ejercicio 2 (intermedio).** Un instrumento tiene fiabilidad 0,60, entendida como la proporción de la varianza observada que es varianza real. En el modelo clásico, la puntuación esperada en una segunda medición es media + fiabilidad × (puntuación − media). Si la media es 60 y alguien obtuvo 40, ¿qué esperas en la segunda medición sin intervención? ¿Y con fiabilidad 0,90?

<details><summary>Solución</summary>

Con 0,60: 60 + 0,60·(40 − 60) = 48, una «mejora» esperada de 8 puntos. Con 0,90: 60 + 0,90·(−20) = 42, una mejora esperada de 2. El mismo criterio de selección produce artefactos muy distintos según la calidad del instrumento, por lo que la fiabilidad debe conocerse antes de fijar la regla de ingreso a un programa.

</details>

**Ejercicio 3 (avanzado).** Vas a comparar dos cursos: uno permite usar IA y otro no, con examen final común. No puedes aleatorizar estudiantes. Escribe la matriz mínima: dos rivales de selección, una de instrumentación, una de contaminación y, para cada una, qué harías.

<details><summary>Solución</summary>

Selección 1: quien elige el curso con IA tiene más experiencia; medir desempeño previo sin IA y comparar dentro de niveles. Selección 2: los horarios atraen a quienes trabajan; registrar carga laboral o asignar por sección existente sin posibilidad de cambio. Instrumentación: cada docente califica a su curso; intercambiar exámenes anonimizados. Contaminación: el curso «sin IA» la usa en casa; medir uso declarado de forma anónima e interpretar el contraste como diferencia entre políticas de curso, no entre usar y no usar. Tras esto siguen abiertas diferencias entre docentes: la frase final debe decirlo.

</details>

## Errores frecuentes

- **Escribir las amenazas después del análisis.** Se convierten en un párrafo ritual de limitaciones que ya no puede cambiar el diseño.
- **Tratar el pretest-postest de un grupo seleccionado como evidencia de efecto.** La regresión a la media puede producir por sí sola el resultado.
- **Listar amenazas sin jerarquía.** Treinta filas genéricas ocultan las dos que podían hundir la conclusión.
- **Creer que una muestra grande corrige la confusión.** El tamaño reduce el ruido aleatorio; una diferencia sistemática se estima con más precisión y sigue ahí.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Rivales | Genéricas | Tres procesos concretos | Ordenadas por plausibilidad con justificación |
| Discriminación | Sin observación asociada | Una observación por rival principal | Predice resultados distintos bajo cada hipótesis |
| Momento | Posterior a los datos | Matriz fechada antes de recolectar | Documenta qué cambió en el diseño por ella |
| Regresión y abandono | No se consideran | Identificados cuando aplican | Cuantificados con un cálculo o simulación |
| Conclusión | Excede la evidencia | Acotada | Indica el siguiente estudio más informativo |

## Fuentes de apoyo

- Campbell, D. T. (1957). *Factors relevant to the validity of experiments in social settings*. Psychological Bulletin. [DOI](https://doi.org/10.1037/h0040950) — Origen del catálogo de amenazas de la clase; lee la exposición de las variables que comprometen la validez interna.
- Messick, S. (1995). *Validity of psychological assessment: Validation of inferences from persons' responses and performances as scientific inquiry into score meaning*. American Psychologist. [DOI](https://doi.org/10.1037/0003-066X.50.9.741) — Sostiene la idea de validez como propiedad de la inferencia; lee la parte sobre validez de constructo.
- Simmons, J. P., Nelson, L. D. y Simonsohn, U. (2011). *False-Positive Psychology*. Psychological Science. [DOI](https://doi.org/10.1177/0956797611417632) — Respalda la sección sobre flexibilidad analítica; lee las simulaciones y las recomendaciones finales.

## Para seguir

- Antes: [B04C01 · Preguntas, hipótesis y operacionalización](B04C01-preguntas-hipotesis-y-operacionalizacion.md) y [B04C03 · Diseño y análisis](B04C03-diseno-y-analisis-de-investigacion.md).
- Después: [B04C05 · Inferencia causal](B04C05-inferencia-causal.md), que formaliza la confusión, y [B04C07 · Muestreo y potencia](B04C07-muestreo-y-potencia.md), para la validez de conclusión estadística.
- Solución orientativa: [B04C04](../../solutions/B04C04.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C03 · Diseño y análisis de investigación](B04C03-diseno-y-analisis-de-investigacion.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C05 · Inferencia causal →](B04C05-inferencia-causal.md) |
<!-- /nav -->
