<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C03 · Modelos multinivel](B31C03-modelos-multinivel.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C05 · Cuasiexperimentos →](B31C05-cuasiexperimentos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B31C04 — Datos faltantes

Bloque: Estadística aplicada · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Hacer una imputación múltiple, combinar sus resultados y acompañarla de un análisis de sensibilidad que puedas defender en tu tesis.

## Concepto y glosario
La **imputación múltiple** completa los valores ausentes muchas veces con valores plausibles distintos, analiza cada base por separado y combina los resultados, de modo que la incertidumbre por no haber visto esos datos entre en el error estándar.

Esta clase empieza donde termina [B13C04](../13-analitica-de-aprendizaje/B13C04-datos-faltantes-y-abandono.md), que enseña los mecanismos MCAR, MAR y MNAR (ausencia completamente al azar, al azar dado lo observado y no al azar), el flujo de participantes, las cotas y el punto de quiebre. El registro de cada valor tocado está en [B07C04](../07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md). Aquí aprendes a **estimar** con datos incompletos.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Antes de ejecutar, ordena de mayor a menor el error estándar que darán tres tratamientos de la misma columna incompleta: usar solo casos completos, rellenar con la media e imputar 100 veces. Ejecuta el script del ejemplo y comprueba.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Intervalos para la media de bienestar en datos ficticios según cómo se traten los valores ausentes: casos completos e imputación con la media dejan fuera el valor verdadero, la imputación múltiple lo contiene y el intervalo se desplaza al suponer que los ausentes están peor](../../assets/diagramas/clases/B31C04.svg)

## Caso de apertura

Ignacio encuestó a 600 estudiantes de doctorado. Todos contestaron la escala de estrés, que iba al comienzo; 239 no llegaron a la de bienestar, que iba al final, y faltan más entre los más estresados (datos ficticios).

Le pide ayuda a una IA y recibe `df["bienestar"].fillna(df["bienestar"].mean())`. Corre sin errores: media 64,5, intervalo de 63,8 a 65,2. Pero como estos datos los fabricamos, podemos ver que la media de las 600 personas es 61,1. El intervalo de Ignacio no la contiene y es más estrecho que el que habría obtenido **sin perder a nadie**.

> 💡 **Ejemplo breve.** Pesaste seis de diez cajas. Si anotas el promedio en las otras cuatro, tu planilla dice que pesaste diez y que cuatro pesaban exactamente igual.

## Conceptos clave en detalle

**Imputación simple y múltiple.** La simple pone un único valor en cada hueco y el software lo trata como observado. La múltiple crea M bases completas con sorteos distintos. *Definición operacional:* imputar, analizar cada base y combinar. *Contraejemplo:* promediar las M bases en una y analizarla; eso vuelve a ser imputación simple.

**Variable auxiliar.** Variable que entra al modelo de imputación porque predice el valor ausente o la probabilidad de que falte, aunque no sea parte de tu pregunta. *Definición operacional:* en el caso, el estrés. *Contraejemplo:* imputar bienestar usando el número de folio.

**Reglas de Rubin.** Fórmulas para combinar los M resultados. *Definición operacional:* la estimación es el promedio de las M estimaciones y su varianza es T = W + (1 + 1/M) · B, con W la varianza promedio dentro de cada base y B la varianza de las estimaciones entre bases. *Contraejemplo:* promediar los valores p.

**Ajuste delta.** Análisis de sensibilidad que suma una cantidad fija a los valores imputados para representar ausencia MNAR. *Definición operacional:* «suponemos que quienes no contestaron están 6 puntos peor que personas comparables que sí». *Contraejemplo:* elegir el delta después de ver cuál conserva la conclusión.

## Desarrollo

### Por qué la media falla dos veces

Rellenar con la media de quienes contestaron deja esa misma media, con su **sesgo** intacto. Y agrega 239 valores sin dispersión mientras aumenta el n, así que **encoge el error estándar**.

### La imputación múltiple, en cinco pasos

Con una variable incompleta `y` y una completa `x`:

1. Ajusta la regresión de `y` sobre `x` con los casos observados.
2. **Sortea** coeficientes y varianza residual compatibles con ese ajuste; tampoco los conoces con certeza.
3. Predice cada `y` ausente y **súmale ruido**: las personas reales no caen sobre la recta.
4. Analiza la base completada. Repite de 2 a 4, M veces.
5. Combina con las reglas de Rubin.

Con huecos en varias columnas se usan **ecuaciones encadenadas** (MICE): un modelo por variable incompleta (White, Royston y Wood, 2011). Están en `mice` de R (van Buuren y Groothuis-Oudshoorn, 2011) y en `statsmodels.imputation.mice`.

### Tres reglas para decidir

1. **Incluye todas las variables del análisis, también el desenlace.** Parece trampa, pero omitirlo atenúa los coeficientes (Moons et al., 2006).
2. **Agrega auxiliares** y respeta la estructura: si hay cursos, la imputación debe saberlo ([B31C03](B31C03-modelos-multinivel.md)).
3. **Pregunta primero si hace falta.** Si en una regresión estar incompleto depende solo de predictores del modelo, los casos completos pueden bastar. Lee et al. (2021) ponen esa pregunta en el plan de análisis.

### Lo que el método no resuelve

MAR no se comprueba con los datos observados; por eso se añade el ajuste delta, pariente del punto de quiebre de B13C04. Con la IA, desconfía cuando proponga «limpiar los NaN»: es una decisión de análisis. Y nunca le pidas que genere respuestas que faltan: eso es inventar datos.

## Ejemplo trabajado paso a paso

Retomemos la tesis de Ignacio. Los datos son sintéticos y la ausencia se programó como MAR: depende del estrés, que se observa, y de nada más.

1. **Escribir el plan antes de calcular.** Estimando: media de bienestar (0 a 100) de los 600 encuestados. Método principal: imputación múltiple con estrés como auxiliar, M = 100. Sensibilidad: delta de −3, −6 y −9 puntos.
2. **Predecir.** Si faltan más los estresados y el estrés baja el bienestar, ¿la media de casos completos quedará por encima o por debajo?
3. **Ejecutar.** Guarda esto como `faltantes.py`. Solo necesita numpy: `uv run --no-project --with numpy python faltantes.py`, o `pip install numpy`.

   ```python
   import numpy as np

   # Datos sintéticos: estrés (lo tienen todos) y bienestar (falta más si hay más estrés)
   rng = np.random.default_rng(31004)
   n = 600
   estres = rng.normal(0, 1, n)
   completo = 60 - 8 * estres + rng.normal(0, 9, n)
   falta = rng.random(n) < 1 / (1 + np.exp(-(-0.6 + 1.3 * estres)))
   y = np.where(falta, np.nan, completo)
   obs = ~falta


   def resumen(nombre, media, ee):
       print(f"{nombre:<22} media = {media:5.2f}  EE = {ee:.2f}  IC 95 % [{media - 1.96 * ee:5.2f}; {media + 1.96 * ee:5.2f}]")


   def simple(nombre, v):
       resumen(nombre, v.mean(), v.std(ddof=1) / np.sqrt(len(v)))


   def imputacion_multiple(M=100, delta=0.0, semilla=7):
       g = np.random.default_rng(semilla)
       X = np.column_stack([np.ones(n), estres])
       Xo, yo = X[obs], y[obs]
       V = np.linalg.inv(Xo.T @ Xo)
       b = V @ Xo.T @ yo
       sse, gl = ((yo - Xo @ b) ** 2).sum(), len(yo) - 2
       q, u = [], []
       for _ in range(M):
           s2 = sse / g.chisquare(gl)                 # 1. sortea la varianza residual
           bm = g.multivariate_normal(b, s2 * V)      # 2. sortea los coeficientes
           ym = y.copy()                              # 3. sortea cada valor ausente
           ym[falta] = X[falta] @ bm + g.normal(0, np.sqrt(s2), falta.sum()) + delta
           q.append(ym.mean())                        # 4. analiza el conjunto completado
           u.append(ym.var(ddof=1) / n)
       W, B = np.mean(u), np.var(q, ddof=1)           # 5. combina (reglas de Rubin)
       T = W + (1 + 1 / M) * B
       return np.mean(q), np.sqrt(T), (1 + 1 / M) * B / T


   print(f"n = {n}; faltan {falta.sum()} ({falta.mean():.1%})")
   simple("Verdad (sin huecos)", completo)
   simple("Casos completos", y[obs])
   simple("Imputar la media", np.where(falta, y[obs].mean(), y))
   media, ee, frac = imputacion_multiple()
   resumen("Imputación múltiple", media, ee)
   print(f"parte de la varianza debida a los faltantes: {frac:.1%}")
   print("Sensibilidad: quienes no contestaron estarían delta puntos peor")
   for delta in (0, -3, -6, -9):
       media, ee, _ = imputacion_multiple(delta=delta)
       resumen(f"  delta = {delta}", media, ee)
   ```

4. **Leer la salida.** Con Python 3.11 y numpy 2.4 imprime:

   ```text
   n = 600; faltan 239 (39.8%)
   Verdad (sin huecos)    media = 61.12  EE = 0.49  IC 95 % [60.17; 62.08]
   Casos completos        media = 64.50  EE = 0.59  IC 95 % [63.34; 65.65]
   Imputar la media       media = 64.50  EE = 0.35  IC 95 % [63.80; 65.19]
   Imputación múltiple    media = 61.31  EE = 0.62  IC 95 % [60.09; 62.53]
   parte de la varianza debida a los faltantes: 39.3%
   Sensibilidad: quienes no contestaron estarían delta puntos peor
     delta = 0            media = 61.31  EE = 0.62  IC 95 % [60.09; 62.53]
     delta = -3           media = 60.12  EE = 0.64  IC 95 % [58.86; 61.37]
     delta = -6           media = 58.92  EE = 0.66  IC 95 % [57.62; 60.22]
     delta = -9           media = 57.73  EE = 0.69  IC 95 % [56.37; 59.08]
   ```

   El script usa 1,96; las reglas completas de Rubin usan una t. En tu tesis, usa la implementación de tu software.

5. **Comparar.** Casos completos: 3,4 puntos sobre la verdad. Imputar la media: el mismo sesgo y un error estándar menor que el de la base sin huecos, que es una alarma. Imputación múltiple: 61,31, con un error estándar mayor, como corresponde a quien sabe menos.
6. **Leer la sensibilidad.** Cada 3 puntos de delta mueven la media unos 1,2 puntos, porque falta el 40%. Si la conclusión dependiera de estar sobre o bajo 60, habría que discutir qué delta es plausible.
7. **No sobrevender.** Acierta porque programamos un mundo MAR con un modelo correcto. Con datos reales no tendrás la fila «Verdad».
8. **Informarlo en la tesis.** En métodos: «De 600 participantes, 239 (39,8%) no tenían puntaje de bienestar; la ausencia fue más frecuente a mayor estrés [mostrar la tabla]. La estimación principal usa imputación múltiple bajo el supuesto de ausencia al azar dado el estrés (regresión lineal bayesiana, 100 imputaciones, reglas de Rubin, semilla 7). Se informa además el análisis de casos completos y un ajuste delta de −3 a −9 puntos sobre los valores imputados». En resultados:

   | Análisis | Media | IC 95% |
   |---|---:|---|
   | Imputación múltiple (principal) | 61,3 | 60,1 a 62,5 |
   | Casos completos | 64,5 | 63,3 a 65,7 |
   | IM, ausentes 3 puntos peor | 60,1 | 58,9 a 61,4 |
   | IM, ausentes 6 puntos peor | 58,9 | 57,6 a 60,2 |
   | IM, ausentes 9 puntos peor | 57,7 | 56,4 a 59,1 |

   *Nota.* Datos ficticios. IM: imputación múltiple.

   «Suponiendo ausencia al azar dado el estrés, supuesto no comprobable, la media de bienestar fue 61,3 (IC 95%: 60,1 a 62,5). Si quienes no contestaron estuvieran 6 puntos peor que personas comparables, sería 58,9».

## Qué sostiene la evidencia y qué no

La imputación múltiple y sus límites están descritos por White, Royston y Wood (2011); incluir el desenlace, apoyado con simulaciones por Moons et al. (2006). No hay un porcentaje de ausencia que obligue a imputar ni un delta correcto, y ninguna cantidad de imputaciones convierte MNAR en MAR.

## Ejercicios graduados

**Básico.** Cinco imputaciones ficticias dan medias 50, 52, 49, 53 y 51, y en cada base la varianza de la media es 4. Calcula la estimación combinada y su error estándar.

<details><summary>Solución</summary>

Estimación 51. B = (1 + 1 + 4 + 4 + 0)/4 = 2,5 y W = 4, así que T = 4 + 1,2 × 2,5 = 7 y el error estándar es √7 ≈ 2,65. Con una sola base habrías informado 2.

</details>

**Intermedio.** Una tesis ficticia imputa las horas de sueño, ausentes en el 30%, usando edad y carrera, y deja fuera la nota «para no contaminar». Luego encuentra que el sueño casi no se asocia con la nota. ¿Qué le dices?

<details><summary>Solución</summary>

Que el procedimiento la empuja hacia ese resultado: los valores sorteados sin usar la nota no guardan con ella la relación que quiere estimar. El desenlace debe entrar al modelo de imputación (Moons et al., 2006). Tiene que rehacerla y explicar el cambio.

</details>

**Avanzado.** En el script, reemplaza en la línea de `falta` la variable `estres` por `(60 - completo) / 8`, de modo que la ausencia dependa del propio bienestar. Predice qué hará la imputación múltiple con delta = 0. Ejecútalo y encuentra, a tanteo, un delta que acerque la estimación a la verdad. Explica por qué en una tesis real no podrías hacer esa segunda parte.

<details><summary>Solución</summary>

Ahora la ausencia es MNAR: con delta 0 la estimación queda sesgada hacia arriba y algún delta negativo la acerca. En una tesis real no existe la columna `completo`, así que elegir el delta que «da bien» sería elegir el resultado. Se fija un rango por razones sustantivas y se informa entero.

</details>

## Errores frecuentes

1. **Rellenar con la media.** Conserva el sesgo y fabrica precisión.
2. **Imputar una vez con un buen modelo y seguir como si nada.** Falta B: la incertidumbre por no haber observado.
3. **Informar solo la base imputada.** Quien lee necesita cuántos faltaban, en qué variables, con qué supuesto y qué daban los casos completos.

## Prueba de autonomía
Un capítulo ficticio dice: «Los valores perdidos (34% en ingreso familiar) fueron reemplazados por la mediana. El ingreso no se asoció con la deserción (p = 0,21)». Quienes no informaron ingreso desertaron bastante más que el resto. Sin IA, explica qué problemas tiene, propón un plan de análisis en cinco líneas (modelo de imputación y sensibilidad incluidos) y redacta la frase de métodos.

## Producto evaluable
Informe de dos páginas sobre datos incompletos, sintéticos o públicos: ausencia por variable, script con semilla, imputación múltiple frente a casos completos, ajuste delta y párrafos de métodos y resultados.

## Verificación
- ¿El producto cumple el objetivo «hacer una imputación múltiple, combinar sus resultados y acompañarla de un análisis de sensibilidad»?
- ¿Están declarados el supuesto, las variables del modelo de imputación, M y la semilla?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Contrasta un artículo de tu área que use imputación múltiple con los tres pasos de Lee et al. (2021). Registra DOI o enlace y estado de verificación. En ruta avanzada, repite el ejemplo con `statsmodels.imputation.mice`.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Supuesto | Imputa sin nombrarlo | Declara MAR y sus variables | Argumenta por qué es plausible y cómo podría fallar |
| Modelo de imputación | Media o mediana | Incluye variables del análisis y desenlace | Añade auxiliares justificadas y respeta la estructura |
| Sensibilidad | Ninguna | Ajuste delta con varios valores | Rango fijado de antemano por razones sustantivas |

## Fuentes de apoyo

- White, I. R., Royston, P. y Wood, A. M. (2011). *Multiple imputation using chained equations: issues and guidance for practice*. Statistics in Medicine, 30(4). [https://doi.org/10.1002/sim.4067](https://doi.org/10.1002/sim.4067) — Guía práctica: modelo de imputación, número de imputaciones y limitaciones.
- van Buuren, S. y Groothuis-Oudshoorn, K. (2011). *mice: multivariate imputation by chained equations in R*. Journal of Statistical Software, 45(3). [https://doi.org/10.18637/jss.v045.i03](https://doi.org/10.18637/jss.v045.i03) — Documentación del paquete de R más conocido para hacerlo, de acceso abierto.
- Moons, K. G. M., Donders, R. A. R. T., Stijnen, T. y Harrell, F. E. (2006). *Using the outcome for imputation of missing predictor values was preferred*. Journal of Clinical Epidemiology, 59(10). [https://doi.org/10.1016/j.jclinepi.2006.01.009](https://doi.org/10.1016/j.jclinepi.2006.01.009) — Por qué el desenlace entra al modelo de imputación.
- Lee, K. J., Tilling, K. M., Cornish, R. P., Little, R. J. A., Bell, M. L., Goetghebeur, E., Hogan, J. W. y Carpenter, J. R. (2021). *Framework for the treatment and reporting of missing data in observational studies: the Treatment And Reporting of Missing data in Observational Studies framework*. Journal of Clinical Epidemiology, 134. [https://doi.org/10.1016/j.jclinepi.2021.01.008](https://doi.org/10.1016/j.jclinepi.2021.01.008) — Qué planificar y qué informar; úsalo como lista de control.

## Para seguir

- [B13C04 — Datos faltantes y abandono](../13-analitica-de-aprendizaje/B13C04-datos-faltantes-y-abandono.md): mecanismos, flujo, cotas y punto de quiebre.
- [B07C04 — Limpieza y documentación de datos](../07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md): dejar rastro de cada valor tocado.
- [B31C01 — Regresión lineal](B31C01-regresion-lineal.md): el modelo que está dentro de la imputación del ejemplo.
- [Solución orientativa de esta clase](../../solutions/B31C04.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C03 · Modelos multinivel](B31C03-modelos-multinivel.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C05 · Cuasiexperimentos →](B31C05-cuasiexperimentos.md) |
<!-- /nav -->
