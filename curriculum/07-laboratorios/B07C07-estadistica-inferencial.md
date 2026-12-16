<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 7 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C06 · Control de versiones para investigación](B07C06-control-de-versiones-para-investigacion.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B08C01 · Rúbricas y anclajes →](../08-evaluacion/B08C01-rubricas-y-anclajes.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B07C07 — Estadística inferencial

Bloque: Laboratorios · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Interpretar pruebas, valores p, intervalos y tamaños de efecto sin engañarse.

## Concepto y glosario
La inferencia estadística usa una muestra para decir algo, con incertidumbre declarada, sobre un conjunto mayor o sobre el proceso que generó los datos; un valor p, un intervalo y un tamaño de efecto contestan preguntas diferentes.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Predice si el intervalo del ejemplo incluirá el cero, ejecuta el script y repítelo con otra semilla.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Distribución por permutación de la diferencia entre dos grupos ficticios, con las colas del valor p marcadas, y debajo el intervalo de confianza de la misma diferencia](../../assets/diagramas/clases/B07C07.svg)

## Caso de apertura

Un equipo docente asignó al azar a 30 estudiantes: 15 practicaron como siempre y 15 con un asistente de IA que da pistas. En la prueba final, sin IA, promediaron 71,3 y 76,3 puntos, con p = 0,09 (datos ficticios).

Un informe dice: «No hubo diferencia significativa, el asistente no sirve». Otro: «Hay 91% de probabilidad de que funcione». Los dos se equivocan. El primero convierte la falta de evidencia fuerte en evidencia de ausencia; el segundo le atribuye al valor p algo que no calcula. Para decidir si ampliar, adoptar o abandonar hace falta saber qué diferencias son compatibles con lo observado y si importarían en el aula.

> 💡 **Ejemplo breve.** Un grupo que estudió con pistas obtuvo 5 puntos más que otro. Dos grupos formados al azar casi nunca empatan, incluso si la intervención no hace nada: la pregunta es cuánto pesa esa diferencia.

## Conceptos clave en detalle

**Población y muestra.** La población es el conjunto sobre el que quieres concluir; la muestra, lo que observaste. *Definición operacional:* escribe ambas, y la cantidad que quieres estimar, antes de calcular. *Contraejemplo:* medir a voluntarios de un taller de IA y concluir sobre «los universitarios»; ningún intervalo cubre esa distancia.

**Intervalo de confianza.** Rango construido con un procedimiento que, repetido muchas veces y bajo sus supuestos, contiene el valor verdadero en una proporción fijada. *Definición operacional:* se informa con nivel, método y extremos en unidades originales. *Contraejemplo:* «el 95% de los estudiantes mejora entre −0,3 y 10,3»; el intervalo habla de la diferencia entre medias, no de personas.

**Valor p.** Probabilidad de un resultado tan extremo como el observado, o más, **si fueran ciertos la hipótesis nula y los demás supuestos del modelo**. *Definición operacional:* declara hipótesis, estadístico y si la prueba es bilateral. *Contraejemplo:* «hay 9% de probabilidad de que se deba al azar»; el cálculo ya supone que solo actúa el azar.

**Tamaño de efecto.** Magnitud de la diferencia. *Definición operacional:* en unidades originales (5 puntos) o estandarizada; la d de Cohen divide la diferencia de medias por la desviación estándar combinada. *Contraejemplo:* presentar p = 0,0001 como prueba de un efecto grande; con suficientes personas, medio punto da un p diminuto.

**Errores tipo I y II.** El tipo I es rechazar una nula verdadera; el II, no rechazar una falsa. *Definición operacional:* α es la tasa del primero que aceptas de antemano, β la del segundo para un efecto concreto, y la potencia es 1 − β. *Contraejemplo:* «tengo 5% de probabilidad de haberme equivocado en este estudio»; α describe el procedimiento a largo plazo.

## Desarrollo

### De la muestra a la población

El **muestreo aleatorio** decide quién entra al estudio y permite generalizar. La **asignación aleatoria** decide quién recibe qué y permite atribuir la diferencia a la intervención. El caso tiene la segunda y no la primera.

La **permutación** supone que la intervención no cambió nada, baraja las etiquetas miles de veces y cuenta cuántas veces aparece una diferencia tan grande como la real: esa proporción es el valor p. El **bootstrap** remuestrea con reemplazo dentro de cada grupo y mira cuánto se mueve la diferencia: sus percentiles 2,5 y 97,5 dan un intervalo aproximado, que con muestras pequeñas tiende a quedar estrecho.

### Leer el intervalo antes que el veredicto

Fija primero la menor diferencia que cambiaría tu decisión; supón que son 3 puntos.

| Intervalo del 95% | Lectura |
|---|---|
| 4 a 9 | Todo lo compatible es relevante |
| 0,5 a 2 | «Significativo» e irrelevante |
| −1 a 1 | No significativo; descarta un efecto que importe |
| −0,3 a 10,3 | No significativo; el estudio no resolvió la pregunta |

Las dos últimas filas reciben la misma etiqueta y piden decisiones opuestas.

### Los dos errores

Con n fijo, bajar α reduce las falsas alarmas y aumenta los efectos perdidos. La potencia se planifica **antes** de recoger datos, desde el menor efecto que interesa; calcularla después con el efecto observado no agrega información.

### Comparaciones múltiples

Con diez pruebas independientes, α = 0,05 y todas las nulas ciertas, la probabilidad de **al menos una** falsa alarma es 1 − 0,95¹⁰ ≈ 40%. Ocurre al mirar muchos desenlaces, subgrupos o variantes del análisis. Declara antes el desenlace principal, informa cuántas pruebas hiciste y ajusta: Bonferroni compara cada p con α dividido por el número de pruebas; Benjamini y Hochberg controlan la proporción esperada de falsos hallazgos entre lo que declaras hallazgo.

### Cómo elegir una prueba básica

| Pregunta | Opción habitual | Con menos supuestos | Efecto que informas |
|---|---|---|---|
| Dos medias, grupos independientes | t de Welch | Permutación | Diferencia de medias, d |
| Antes y después, mismas personas | t pareada | Permutación de signos | Media de las diferencias |
| Tres o más medias | ANOVA de Welch | Kruskal-Wallis (rangos) | Diferencias entre pares |
| Dos proporciones | Ji cuadrado | Exacta de Fisher | Diferencia de riesgos |
| Dos variables numéricas | Pearson | Spearman (rangos) | Coeficiente |

Una prueba de rangos no contrasta exactamente la misma hipótesis que una de medias. Y ninguna fila arregla la falta de independencia: si asignaste por equipos, la unidad es el equipo.

### Cómo informarlo

Diseño y n por grupo; estimación en unidades originales con su intervalo; tamaño de efecto; prueba y valor p exacto; número de comparaciones; una limitación. Con remuestreo, añade repeticiones y semilla.

## Ejemplo trabajado paso a paso

Retomemos el caso de apertura con sus datos completos, todos sintéticos.

1. **Escribir la pregunta antes de calcular.** Estimando: diferencia de medias en la prueba final, pistas menos control. Nula: la modalidad de práctica no cambia el puntaje de nadie. Prueba bilateral, α = 0,05, un solo desenlace.
2. **Predecir.** Anota qué valor p e intervalo esperas.
3. **Ejecutar.** Guarda esto como `inferencia.py`. Solo usa la biblioteca estándar de Python 3.11.

   ```python
   import random
   import statistics as st

   # Puntajes ficticios de dos grupos asignados al azar (0 a 100)
   control = [58, 61, 64, 66, 67, 69, 70, 71, 72, 74, 75, 77, 79, 82, 85]
   pistas = [63, 66, 68, 70, 72, 73, 75, 76, 78, 79, 81, 83, 84, 87, 90]


   def dif(a, b):
       return st.mean(b) - st.mean(a)


   def p_permutacion(a, b, rng, reps=20_000):
       obs, todos, extremos = abs(dif(a, b)), a + b, 0
       for _ in range(reps):
           rng.shuffle(todos)
           extremos += abs(dif(todos[: len(a)], todos[len(a) :])) >= obs - 1e-9
       return (extremos + 1) / (reps + 1)


   def ic_bootstrap(a, b, rng, reps=20_000):
       d = sorted(
           dif(rng.choices(a, k=len(a)), rng.choices(b, k=len(b))) for _ in range(reps)
       )
       return d[int(0.025 * reps)], d[int(0.975 * reps) - 1]


   s = ((st.variance(control) + st.variance(pistas)) / 2) ** 0.5  # grupos de igual n
   rng = random.Random(20260)
   p = p_permutacion(control, pistas, rng)
   bajo, alto = ic_bootstrap(control, pistas, rng)

   print(f"n = {len(control)} y {len(pistas)}")
   print(f"medias: {st.mean(control):.2f} y {st.mean(pistas):.2f}")
   print(f"desviaciones: {st.stdev(control):.2f} y {st.stdev(pistas):.2f}")
   print(f"diferencia: {dif(control, pistas):.2f} puntos")
   print(f"d de Cohen: {dif(control, pistas) / s:.2f}")
   print(f"p (permutación, bilateral): {p:.4f}")
   print(f"IC 95 % (bootstrap percentil): [{bajo:.2f}; {alto:.2f}]")
   ```

4. **Leer la salida.** `python3 inferencia.py` imprime:

   ```text
   n = 15 y 15
   medias: 71.33 y 76.33
   desviaciones: 7.58 y 7.84
   diferencia: 5.00 puntos
   d de Cohen: 0.65
   p (permutación, bilateral): 0.0918
   IC 95 % (bootstrap percentil): [-0.33; 10.27]
   ```

5. **Magnitud primero.** Cinco puntos, unos dos tercios de desviación estándar. Supera los 3 que importaban al equipo.
6. **Después el intervalo.** De −0,3 a 10,3: compatible con efecto nulo, con uno irrelevante y con uno del doble de lo observado.
7. **Recién ahora, el valor p.** Cerca del 9% de las reasignaciones dio 5 puntos o más en cualquier dirección. Con α = 0,05 no se rechaza la nula. El `+ 1` evita informar p = 0. Con otra semilla, p y los extremos se mueven un poco.
8. **Redactar.** «En 30 estudiantes asignados al azar (15 por grupo; datos ficticios), quienes practicaron con pistas obtuvieron 5,0 puntos más (IC 95% bootstrap percentil: −0,3 a 10,3; d = 0,65; permutación bilateral, p = 0,092; 20.000 repeticiones, semilla 20260; una sola comparación). Los datos son compatibles con ausencia de efecto y con un efecto de importancia práctica».
9. **Decidir.** Ni adoptar ni descartar: otro semestre, con muestra calculada para distinguir 3 puntos de cero.

## Qué sostiene la evidencia y qué no

Las definiciones y el aumento de falsas alarmas con pruebas repetidas son teoría estándar. Greenland y colaboradores (2016) catalogan las malas lecturas habituales, y la American Statistical Association advierte contra decidir solo por si un valor p cruza un umbral (Wasserstein y Lazar, 2016).

Se sigue debatiendo si abandonar la palabra «significativo» y cuándo preferir un análisis bayesiano. Los rótulos «pequeño» o «grande» para d son convenciones. Y el ejemplo no es evidencia sobre asistentes de IA: los puntajes fueron escritos para caer en la zona incómoda.

## Ejercicios graduados

**Básico.** Informe ficticio: «La diferencia fue de 0,8 puntos sobre 100 (IC 95%: 0,3 a 1,3; p = 0,002); el nuevo manual mejora sustancialmente el aprendizaje». ¿Qué se sostiene?

<details><summary>Solución</summary>

Que los datos encajan mal con una diferencia nula. No se sostiene «sustancialmente»: hasta el extremo superior es poco más de un punto. Y «mejora» es causal: exige saber cómo se asignaron las personas.

</details>

**Intermedio.** Ocho subescalas dieron p = 0,004; 0,021; 0,038; 0,11; 0,27; 0,44; 0,63 y 0,81, y se informan «tres hallazgos». Aplica Bonferroni con α = 0,05.

<details><summary>Solución</summary>

El umbral es 0,05/8 = 0,00625 y solo sobrevive 0,004. Con ocho nulas ciertas e independientes, la probabilidad de al menos un p < 0,05 era 1 − 0,95⁸ ≈ 0,34. Los otros dos se informan como exploratorios, junto con las pruebas que no salieron.

</details>

**Avanzado.** En el script, usa `control * 4` y `pistas * 4`. Predice qué pasa con la diferencia, el valor p y el intervalo, ejecútalo y explica por qué hacer esto con datos reales sería fabricar un resultado.

<details><summary>Solución</summary>

La diferencia sigue en 5,0 y d casi no cambia. El valor p cae muy por debajo de 0,01 y el intervalo se estrecha a cerca de la mitad (su ancho escala con 1/√n), dejando fuera el cero. El efecto es el mismo; lo que creció fue la precisión atribuida. Las copias no son personas nuevas ni observaciones independientes: aportan cero información y el procedimiento las cuenta como si la aportaran.

</details>

## Errores frecuentes

1. **Leer p como la probabilidad de que la hipótesis sea cierta.** Se calcula suponiendo la nula; no puede devolver la probabilidad de ese supuesto.
2. **Concluir «no hay efecto» porque p > 0,05.** Un intervalo ancho que incluye el cero significa que no sabes; solo uno estrecho alrededor del cero descarta efectos relevantes.
3. **Informar significancia sin magnitud.** Sin unidades ni tamaño de efecto, nadie puede juzgar si el resultado importa.
4. **Probar hasta que salga y contar solo eso.** Cada desenlace, subgrupo o variante adicional es otra oportunidad de falsa alarma.

## Prueba de autonomía
Un estudio ficticio asignó al azar a 24 personas a dos formas de tomar apuntes e informa: diferencia de 6 puntos a favor de la nueva, IC 95% de −2 a 14, p = 0,13. Sin IA, escribe qué puede y qué no puede concluirse, qué significa ese 0,13 y qué harías si la menor diferencia relevante fueran 4 puntos.

## Producto evaluable
Informe de una página de una comparación entre dos grupos sintéticos: pregunta previa, script con semilla, salida, estimación con intervalo, tamaño de efecto, valor p y conclusión con su límite.

## Verificación
- ¿El producto cumple el objetivo «interpretar pruebas, valores p, intervalos y tamaños de efecto sin engañarse»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Valor p | Lo lee como probabilidad de la hipótesis | Lo define condicionado a la nula | Nombra además los supuestos que podrían fallar |
| Intervalo | Solo mira si incluye el cero | Interpreta ambos extremos en unidades | Lo contrasta con una diferencia mínima relevante fijada antes |
| Magnitud | No la informa | Diferencia en unidades originales | Añade un efecto estandarizado y discute su importancia |
| Transparencia | Informa solo lo que salió | Declara prueba, n y comparaciones hechas | Entrega script con semilla que reproduce cada cifra |
| Alcance | Generaliza o afirma causas sin base | Ajusta la conclusión al diseño | Distingue qué permite la asignación y qué exigiría un muestreo |

## Fuentes de apoyo

- Wasserstein, R. L. y Lazar, N. A. (2016). *The ASA statement on p-values: context, process, and purpose*. The American Statistician, 70(2). [https://doi.org/10.1080/00031305.2016.1154108](https://doi.org/10.1080/00031305.2016.1154108) — Empieza por sus seis principios.
- Greenland, S., Senn, S. J., Rothman, K. J., Carlin, J. B., Poole, C., Goodman, S. N. y Altman, D. G. (2016). *Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations*. European Journal of Epidemiology, 31(4). [https://doi.org/10.1007/s10654-016-0149-3](https://doi.org/10.1007/s10654-016-0149-3) — Sirve para auditar tus frases.
- Lakens, D. (2013). *Calculating and reporting effect sizes to facilitate cumulative science: a practical primer for t-tests and ANOVAs*. Frontiers in Psychology, 4. [https://doi.org/10.3389/fpsyg.2013.00863](https://doi.org/10.3389/fpsyg.2013.00863) — Qué efecto calcular según el diseño.
- Efron, B. (1979). *Bootstrap methods: another look at the jackknife*. The Annals of Statistics, 7(1). [https://doi.org/10.1214/aos/1176344552](https://doi.org/10.1214/aos/1176344552) — Origen del bootstrap.
- Benjamini, Y. y Hochberg, Y. (1995). *Controlling the false discovery rate: a practical and powerful approach to multiple testing*. Journal of the Royal Statistical Society: Series B, 57(1). [https://doi.org/10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) — Tasa de falsos descubrimientos.

## Para seguir

- [B07C02 — Estadística descriptiva e incertidumbre](B07C02-estadistica-descriptiva-e-incertidumbre.md): la base de esta clase.
- [B07C03 — Simulación y experimentos controlados](B07C03-simulacion-y-experimentos-controlados.md): probar cuando conoces la verdad.
- [B13C02 — Diseño comparativo de intervención](../13-analitica-de-aprendizaje/B13C02-diseno-comparativo-de-intervencion.md): el diseño detrás de la prueba.
- [Solución orientativa de esta clase](../../solutions/B07C07.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 7 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C06 · Control de versiones para investigación](B07C06-control-de-versiones-para-investigacion.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B08C01 · Rúbricas y anclajes →](../08-evaluacion/B08C01-rubricas-y-anclajes.md) |
<!-- /nav -->
