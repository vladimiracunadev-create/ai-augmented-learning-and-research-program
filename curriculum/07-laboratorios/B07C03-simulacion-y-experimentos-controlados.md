<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C02 · Estadística descriptiva e incertidumbre](B07C02-estadistica-descriptiva-e-incertidumbre.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B07C04 · Limpieza y documentación de datos →](B07C04-limpieza-y-documentacion-de-datos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B07C03 — Simulación y experimentos controlados

Bloque: Laboratorios · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Probar mecanismos con escenarios.

## Concepto y glosario
Una simulación explora consecuencias de supuestos; un experimento sobre datos observados exige un diseño adecuado.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Genera variantes sintéticas con diferentes tiempos y puntajes; registra las reglas y compara las métricas.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Media de quienes terminan según la probabilidad de abandono de quienes tienen menor habilidad, frente a la media verdadera de 65](../../assets/diagramas/clases/B07C03.svg)

## Caso de apertura

Un equipo ofrece un curso en línea con apoyo de IA y prepara la nota para su consejo: la calificación media de quienes terminaron subió de forma llamativa respecto del año anterior. Antes de enviarla, alguien observa que también subió el abandono. Surge la pregunta incómoda: ¿aprendieron más, o se fueron quienes iban peor?

No pueden volver atrás y repetir el año, y un experimento con estudiantes reales tomaría meses, consentimiento y revisión ética. Lo que sí pueden hacer esta tarde es construir un mundo de juguete en el que ellos fijan cuánto ayuda el curso y cuánto abandono hay, y mirar qué le ocurre a la media de quienes terminan. La decisión difícil no es programarlo, que son quince líneas. Es qué escribir en la nota después: la simulación puede mostrar que la explicación por abandono es **posible**, y no puede mostrar que sea la que **ocurrió**.

> 💡 **Ejemplo breve.** Simular dificultad o abandono permite explorar sensibilidad, no demostrar conducta real.

## Conceptos clave en detalle

**Modelo generativo.** Conjunto explícito de reglas que produce datos. *Definición operacional:* puedes escribir cada variable, de qué depende y con qué distribución se genera, antes de ver ninguna salida. *Contraejemplo:* pedirle a un asistente de IA «inventa cien notas realistas»; produce números, pero no hay reglas que puedas variar ni verdad conocida contra la cual comparar.

**Escenario.** Combinación completa de valores de parámetros que se ejecuta como unidad. *Definición operacional:* una fila de una tabla de diseño definida antes de correr. *Contraejemplo:* ir moviendo perillas hasta que aparezca el resultado esperado y reportar solo esa combinación.

**Experimento controlado.** Comparación en la que se manipula un factor manteniendo iguales los demás o haciéndolos comparables por asignación aleatoria. *Definición operacional:* puedes decir qué se manipuló, quién decidió la asignación y qué se mantuvo fijo. *Contraejemplo:* comparar a quienes eligieron usar IA con quienes eligieron no usarla; la elección puede depender de la habilidad previa.

**Análisis de sensibilidad.** Estudio de cuánto cambia una conclusión al variar supuestos dentro de rangos defendibles. *Definición operacional:* una tabla que relaciona valores del supuesto con valores de la conclusión, incluido el punto en que esta se invierte, si existe. *Contraejemplo:* repetir el mismo escenario mil veces; eso estima la variación por azar y no toca el supuesto.

## Desarrollo

### Anatomía de un estudio de simulación

Morris, White y Crowther (2019) proponen planificar los estudios de simulación usados para evaluar métodos estadísticos con la estructura ADEMP: objetivos, mecanismo generador de datos, estimandos, métodos y medidas de desempeño (por sus siglas en inglés). Aunque tu laboratorio sea mucho más modesto, las cinco preguntas sirven como lista de control:

1. **Objetivo.** ¿Qué quiero saber? «Cuánto puede inflar el abandono selectivo la media de quienes terminan».
2. **Generador.** ¿Cómo nacen los datos? Habilidad, regla de abandono, efecto del curso.
3. **Estimando.** ¿Cuál es la cantidad verdadera? El efecto del curso sobre todas las personas matriculadas.
4. **Método.** ¿Qué cálculo estoy poniendo a prueba? La media entre quienes terminan.
5. **Desempeño.** ¿Cómo sé si el método acierta? La distancia entre lo que informa y el estimando.

### Verificar el simulador antes de creerle

Un simulador es código y puede tener errores que producen resultados interesantes. Antes de interpretar, somételo a casos cuya respuesta conoces: con abandono cero debe recuperar el efecto real; con abandono igual para todos, la media de quienes terminan no debe desplazarse sistemáticamente; con probabilidad de abandono uno no debe quedar nadie (y tu código debe manejar ese caso sin dividir por cero). Si no pasa esas tres pruebas, cualquier hallazgo sorprendente es sospechoso de ser un error.

### De la sensibilidad a la frase final

El producto de una simulación es un enunciado condicional: «**Si** el abandono se relaciona con la habilidad de esta manera y con esta intensidad, **entonces** la media de quienes terminan sobrestima en tanto». La parte del «si» no se puede omitir al resumir. Una buena prueba: lee tu conclusión a alguien que no vio el código y pregúntale qué aprendió sobre estudiantes reales. Si responde algo distinto de «nada todavía, pero sé qué habría que medir», reescríbela.

## Ejemplo trabajado paso a paso

1. **Fijar el mundo.** Habilidad de cada persona: normal con media 60 y desviación 15. El curso suma exactamente 5 puntos a todas. La media verdadera tras el curso es, por construcción, 65.
2. **Fijar la regla de abandono.** Quien tiene habilidad 60 o más abandona con probabilidad 0,10. Quien tiene menos abandona con probabilidad `p`, el único parámetro que variaremos.
3. **Escribir y ejecutar** (solo biblioteca estándar):

   ```python
   import random

   def correr(p_abandono_dificil, n=10_000, semilla=7):
       rng = random.Random(semilla)
       notas = []
       for _ in range(n):
           habilidad = rng.gauss(60, 15)
           p = p_abandono_dificil if habilidad < 60 else 0.10
           if rng.random() >= p:          # termina el curso
               notas.append(habilidad + 5)  # efecto real: +5 para todos
       return len(notas) / n, sum(notas) / len(notas)

   for p in (0.10, 0.30, 0.50, 0.70):
       termina, media = correr(p)
       print(f"p={p:.2f}  termina={termina:.3f}  media_final={media:.1f}")
   ```

4. **Leer la tabla** producida por ese código (datos sintéticos):

   | `p` | Proporción que termina | Media de quienes terminan | Exceso sobre 65 |
   |---:|---:|---:|---:|
   | 0,10 | 0,900 | 64,9 | −0,1 |
   | 0,30 | 0,794 | 66,5 | +1,5 |
   | 0,50 | 0,693 | 68,3 | +3,3 |
   | 0,70 | 0,596 | 70,9 | +5,9 |

5. **Usar la primera fila como control.** Con `p = 0,10` el abandono es igual para todos y la media queda en 64,9, a una décima del valor verdadero. El simulador se comporta como debe.
6. **Interpretar.** El efecto del curso fue idéntico en las cuatro filas. Lo único que cambió es quién quedó para ser medido. Con `p = 0,70`, el exceso producido por la selección (5,9) es mayor que el propio efecto del curso (5).
7. **Redactar para el consejo.** «Un aumento de la media entre quienes terminan es compatible con abandono selectivo sin mejora adicional del curso. Antes de atribuirlo al apoyo de IA necesitamos la evaluación inicial de quienes abandonaron y resultados sobre todas las personas matriculadas».

## Qué sostiene la evidencia y qué no

Que la selección dependiente de la variable de interés puede sesgar un promedio es un resultado conocido, y la simulación anterior lo exhibe por construcción. Que los estudios de simulación deben planificarse y reportarse con objetivos, generador y medidas de desempeño explícitos cuenta con guías metodológicas publicadas, como la de Morris et al. (2019).

La simulación **no** aporta evidencia sobre cuánto abandono selectivo existe en ningún curso real, ni sobre si la IA ayuda a aprender, ni sobre la plausibilidad de una normal con media 60. Esos valores los elegimos. Un modelo también puede omitir el mecanismo que importa: aquí nadie abandona porque el curso le resulte aburrido por fácil, y agregar esa regla podría cambiar el signo del sesgo. Explorar muchos parámetros de un modelo equivocado no lo vuelve correcto.

## Ejercicios graduados

**Básico.** Clasifica cada afirmación como resultado de simulación, de experimento o de observación: (a) «si el 40% copia, la prueba deja de discriminar en nuestro modelo»; (b) «sorteamos el orden de dos materiales y comparamos la prueba posterior»; (c) «quienes usan más el tutor tienen mejores notas».

<details><summary>Solución</summary>

(a) Simulación: el 40% es un parámetro elegido y la conclusión es condicional al modelo. (b) Experimento: hay manipulación y asignación por sorteo, aunque todavía habría que revisar abandono y equivalencia de las pruebas. (c) Observación: el uso lo decide cada persona y puede depender de la motivación o del nivel previo, así que la frase describe una asociación.

</details>

**Intermedio.** En el ejemplo trabajado, predice **antes de ejecutar** qué ocurre si la regla se invierte: abandona con probabilidad 0,70 quien tiene habilidad de 60 o más, y con 0,10 quien tiene menos. Indica dirección y una comprobación.

<details><summary>Solución</summary>

La media de quienes terminan debe quedar por debajo de 65, porque se retiran sobre todo quienes tienen habilidad alta: el curso parecería peor de lo que es. La magnitud debería ser parecida a la de la última fila con signo contrario, por la simetría de la normal alrededor de 60. Se comprueba modificando la línea que asigna `p` y corriendo con varias semillas. Escribir la predicción antes evita racionalizar cualquier salida.

</details>

**Avanzado.** Diseña un análisis de sensibilidad de dos factores para la pregunta «¿puede un efecto real de 0 puntos parecer un efecto de +5?». Especifica factores, niveles, un control y qué tabla entregarías.

<details><summary>Solución</summary>

Factor 1: probabilidad de abandono bajo la mediana de habilidad (por ejemplo 0,10; 0,40; 0,70; 0,90). Factor 2: dispersión de la habilidad (por ejemplo 5, 15, 25). Fija el efecto real en 0. Son 12 celdas, cada una con varias semillas; en cada celda reporta media de quienes terminan menos 60 y su rango entre semillas. Control: la columna con abandono 0,10 en ambos grupos debe dar valores cercanos a 0 en todas las dispersiones. La respuesta a la pregunta es la región de la tabla donde el exceso llega a 5, redactada de forma condicional. Es esperable que el sesgo crezca con la dispersión: con personas muy parecidas, seleccionar entre ellas mueve poco la media.

</details>

## Errores frecuentes

1. **Presentar la salida como hallazgo empírico.** Los datos salieron de tus reglas; no informan sobre personas.
2. **Ajustar parámetros hasta obtener el resultado deseado.** Es selección de resultados. Define la grilla antes y reporta todas las filas.
3. **Correr una sola semilla.** No permite distinguir un patrón del modelo de una casualidad del sorteo.
4. **No probar casos de respuesta conocida.** Un error de signo o de índice puede producir justo el efecto «interesante».
5. **Aceptar código de simulación generado por IA sin leer el generador.** Los supuestos decisivos (qué depende de qué) suelen estar en una sola línea, y son tuyos aunque no la hayas escrito.

## Prueba de autonomía
Explica qué supuesto altera la conclusión y por qué.

## Producto evaluable
Script, escenarios y análisis de sensibilidad.

## Verificación
- ¿El producto cumple el objetivo «probar mecanismos con escenarios»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Supuestos | Implícitos en el código | Reglas y parámetros listados | Cada parámetro con rango y justificación |
| Diseño de escenarios | Una combinación | Grilla definida antes de correr | Incluye interacción entre dos supuestos |
| Verificación del simulador | Ninguna | Un caso con respuesta conocida | Varios controles, incluidos extremos |
| Sensibilidad | «El resultado es robusto» sin tabla | Tabla supuesto–conclusión | Identifica dónde se invierte la conclusión |
| Conclusión | Habla del mundo real | Enunciado condicional | Propone qué dato real discriminaría entre explicaciones |

## Fuentes de apoyo

- Morris, T. P., White, I. R. y Crowther, M. J. (2019). *Using simulation studies to evaluate statistical methods*. Statistics in Medicine. [https://doi.org/10.1002/sim.8086](https://doi.org/10.1002/sim.8086) — Origen de la estructura ADEMP; lee la sección de planificación.
- Heckman, J. J. (1979). *Sample selection bias as a specification error*. Econometrica, 47(1). [https://doi.org/10.2307/1912352](https://doi.org/10.2307/1912352) — Formulación clásica del sesgo por selección que exhibe el ejemplo trabajado; basta la introducción.

## Para seguir

- [B07C01 — Entorno reproducible](B07C01-entorno-reproducible.md): semilla, versión y comando son parte del resultado simulado.
- [B04C03 — Diseño y análisis de investigación](../04-metodologia-cientifica/B04C03-diseno-y-analisis-de-investigacion.md): cuándo hace falta pasar de la simulación a un diseño con datos.
- [B08C01 — Rúbricas y anclajes](../08-evaluacion/B08C01-rubricas-y-anclajes.md): el bloque siguiente aborda cómo se produce el puntaje que aquí dimos por dado.
- [B13C02 — Diseño comparativo de intervención](../13-analitica-de-aprendizaje/B13C02-diseno-comparativo-de-intervencion.md): la versión con personas de la pregunta de apertura.
- [Solución orientativa de esta clase](../../solutions/B07C03.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C02 · Estadística descriptiva e incertidumbre](B07C02-estadistica-descriptiva-e-incertidumbre.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B07C04 · Limpieza y documentación de datos →](B07C04-limpieza-y-documentacion-de-datos.md) |
<!-- /nav -->
