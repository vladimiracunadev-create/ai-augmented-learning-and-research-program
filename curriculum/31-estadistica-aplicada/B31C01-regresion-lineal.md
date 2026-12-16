<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B30C03 · Proyecto final: una investigación y una ruta de evolución](../30-nuevos-paradigmas-de-formacion-e-investigacion/B30C03-proyecto-final-una-investigacion-y-una-ruta-de-evolucion.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C02 · Regresión logística →](B31C02-regresion-logistica.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B31C01 — Regresión lineal

Bloque: Estadística aplicada · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Ajustar, diagnosticar e informar una regresión lineal múltiple sin atribuir a sus coeficientes más de lo que dicen.

## Concepto y glosario
Una regresión lineal describe cómo cambia el promedio de una variable numérica (el **desenlace** o variable dependiente) según los valores de una o más variables (los **predictores** o variables independientes), sumando una contribución por cada predictor. Con varios predictores se llama **múltiple**, y cada coeficiente se lee comparando casos que difieren en ese predictor y tienen el mismo valor en los demás.

Esta clase da por sabidos el valor p, el intervalo de confianza y el tamaño de efecto de [B07C07](../07-laboratorios/B07C07-estadistica-inferencial.md). Lo nuevo es qué pasa cuando hay más de una variable en juego.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Predice si el coeficiente de las tutorías cambiará de tamaño al agregar el puntaje de ingreso y en qué dirección. Ejecuta el script del ejemplo trabajado y repítelo con otra semilla.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Dos lecturas de los mismos datos ficticios: la recta sin ajustar entre tutorías y puntaje final es casi plana, y al comparar estudiantes con el mismo puntaje de ingreso la pendiente es positiva](../../assets/diagramas/clases/B31C01.svg)

## Caso de apertura

Camila hace su tesis de magíster en educación con los registros de 400 estudiantes de primer año (datos ficticios). Quiere saber si asistir a tutorías entre pares se asocia con un mejor puntaje final. Cruza las dos variables, ajusta una recta y obtiene −0,09 puntos por tutoría. Escribe en su borrador: «Las tutorías no se relacionan con el rendimiento».

Su directora le hace una sola pregunta: «¿Quiénes van a tutoría?». Van, sobre todo, quienes entraron con peor puntaje. Camila estaba comparando a estudiantes que necesitan ayuda y la reciben con estudiantes que no la necesitan. Al agregar el puntaje de ingreso al modelo, el coeficiente pasa a 1,61 puntos por tutoría. Los datos son los mismos; cambió la comparación.

> 💡 **Ejemplo breve.** Ana y Bea entraron con 50 puntos. Ana fue a seis tutorías y Bea a ninguna. Preguntar en cuánto se diferencian sus notas finales es distinto de preguntar en cuánto se diferencia alguien que fue a seis de alguien que no fue, sin mirar cómo llegaron. La regresión múltiple contesta la primera pregunta.

## Conceptos clave en detalle

**Coeficiente.** Diferencia en el promedio del desenlace asociada a una unidad más del predictor, con los demás predictores del modelo fijos. *Definición operacional:* léelo siempre con tres datos: unidad del predictor, unidad del desenlace y lista de variables por las que ajustaste. *Contraejemplo:* «el coeficiente de tutorías es 1,61»; sin unidades ni ajuste, la frase no dice nada verificable.

**Residuo.** Valor observado menos valor predicho. *Definición operacional:* se grafica contra el valor predicho; buscas que no quede forma. *Contraejemplo:* mirar solo el R², que puede ser alto con una relación curva mal modelada.

**R².** Proporción de la varianza del desenlace que el modelo reproduce en esta muestra. *Definición operacional:* se informa como descripción del ajuste, entre 0 y 1. *Contraejemplo:* «R² = 0,43, así que las tutorías explican el 43% del rendimiento»; ese 43% es de todos los predictores juntos, y «explica» no significa «causa».

**Variable de confusión.** Variable que influye a la vez en el predictor de interés y en el desenlace. *Definición operacional:* se identifica antes de mirar resultados ([B04C05](../04-metodologia-cientifica/B04C05-inferencia-causal.md)). *Contraejemplo:* ajustar por algo que es consecuencia de las tutorías; eso puede borrar el efecto que buscas.

## Desarrollo

### De la recta a la ecuación

```text
final = b0 + b1 · tutorías + b2 · (ingreso − 60) + error
```

Los coeficientes se eligen por **mínimos cuadrados ordinarios** (MCO): los que hacen mínima la suma de los residuos al cuadrado. `b0` es el **intercepto**, el promedio predicho cuando todos los predictores valen cero; por eso se **centra** el ingreso restándole 60, para que ese cero sea una persona posible.

### Cómo leer cada tipo de predictor

| Predictor | Cómo se lee su coeficiente |
|---|---|
| Numérico (tutorías) | Puntos por cada tutoría adicional |
| Dos categorías (vespertino = 1, diurno = 0) | Diferencia entre la categoría 1 y la 0 |
| Varias categorías (sede) | Diferencia contra la categoría de referencia |
| Interacción (tutorías × vespertino) | Cuánto cambia la pendiente de uno según el otro |

### Qué significa «ajustar por»

Equivale, aproximadamente, a comparar tutorías y puntaje final **entre estudiantes que entraron parecidos**. De ahí tres consecuencias: solo se ajusta por lo que se midió (la motivación no medida sigue dentro de `b1`); donde no hay con quién comparar, el modelo **extrapola**; y la lista de ajuste se decide antes de ver los coeficientes, porque probar combinaciones hasta que salga lo esperado es una [práctica cuestionable](../26-metaciencia-y-transformacion-del-sistema-academico/B26C04-practicas-cuestionables-de-investigacion.md).

### Los supuestos, en orden de importancia

1. **Forma razonable.** El modelo supone que la quinta tutoría aporta lo mismo que la primera. Si los residuos dibujan una curva, prueba un término cuadrático o categorías.
2. **Observaciones independientes.** Si hay estudiantes agrupados en cursos, necesitas [B31C03](B31C03-modelos-multinivel.md).
3. **Dispersión pareja de los errores** (homocedasticidad). Si falla, fallan los errores estándar; los **robustos** (White, 1980; `HC3` en statsmodels) no la suponen.
4. **Errores aproximadamente normales.** Con cientos de casos suele ser lo menos urgente. El desenlace bruto no tiene por qué ser normal.

Revisa además los **casos influyentes** (pocos puntos que cambian la conclusión) y la **colinealidad** (predictores tan parecidos que el modelo no puede separarlos).

### La falacia de la tabla 2

La tabla de Camila también trae un coeficiente para el ingreso: 0,74. No es un segundo hallazgo. Westreich y Greenland (2013) llaman «falacia de la tabla 2» a leer así las variables de control: un modelo armado para interpretar una exposición no vuelve interpretables del mismo modo a las demás. Y esto tampoco lo resuelve la IA: si le pegas la salida y le pides «interpreta», revisa cada verbo causal.

## Ejemplo trabajado paso a paso

Reconstruyamos la tesis de Camila. Todos los datos son sintéticos, lo que tiene una ventaja para aprender: **conocemos la respuesta correcta**, porque en el código escribimos que cada tutoría suma 1,5 puntos.

1. **Escribir la pregunta y el modelo antes de calcular.** Predictor de interés: número de tutorías. Desenlace: puntaje final de 0 a 100. Ajuste: puntaje de ingreso, porque creemos que influye en ir a tutoría y en el resultado. Errores estándar: `HC3`, decidido de antemano.
2. **Predecir.** Si van más quienes llegan peor, ¿el coeficiente sin ajustar quedará por encima o por debajo de 1,5? Anótalo.
3. **Ejecutar.** Guarda esto como `lineal.py`. Necesita tres paquetes; con uv, `uv run --no-project --with numpy --with pandas --with statsmodels python lineal.py` los instala en un entorno temporal. Con pip: `pip install numpy pandas statsmodels`.

   ```python
   import numpy as np
   import pandas as pd
   import statsmodels.formula.api as smf

   # Datos sintéticos: conocemos la verdad porque la escribimos nosotros
   rng = np.random.default_rng(31001)
   n = 400
   previo = rng.normal(60, 12, n)  # puntaje de ingreso
   media_tutorias = np.clip(6 - 0.15 * (previo - 60), 0.3, None)  # van más quienes llegan peor
   tutorias = rng.poisson(media_tutorias)
   final = 20 + 0.70 * previo + 1.50 * tutorias + rng.normal(0, 8, n)  # efecto real: 1,5
   d = pd.DataFrame({"final": final, "tutorias": tutorias, "previo_c": previo - 60})

   simple = smf.ols("final ~ tutorias", d).fit(cov_type="HC3")
   ajustado = smf.ols("final ~ tutorias + previo_c", d).fit(cov_type="HC3")

   for nombre, m in [("Modelo 1: sin ajustar", simple), ("Modelo 2: ajustado", ajustado)]:
       print(nombre)
       ic = m.conf_int()
       for t in m.params.index:
           print(f"  {t:<10} b = {m.params[t]:7.2f}  EE = {m.bse[t]:.2f}"
                 f"  IC 95 % [{ic.loc[t, 0]:6.2f}; {ic.loc[t, 1]:6.2f}]")
       print(f"  n = {int(m.nobs)}  R2 = {m.rsquared:.3f}")

   r = ajustado.resid
   tercio = pd.qcut(ajustado.fittedvalues, 3, labels=["bajo", "medio", "alto"])
   print("Residuos según tercio del valor predicho")
   for k, g in r.groupby(tercio, observed=True):
       print(f"  {k:<6} media = {g.mean():5.2f}  desviación = {g.std():5.2f}")
   print(f"tutorías observadas: de {tutorias.min()} a {tutorias.max()}")
   ```

4. **Leer la salida.** Con Python 3.11 o posterior imprime:

   ```text
   Modelo 1: sin ajustar
     Intercept  b =   71.96  EE = 1.19  IC 95 % [ 69.64;  74.29]
     tutorias   b =   -0.09  EE = 0.17  IC 95 % [ -0.43;   0.25]
     n = 400  R2 = 0.001
   Modelo 2: ajustado
     Intercept  b =   61.62  EE = 1.08  IC 95 % [ 59.51;  63.73]
     tutorias   b =    1.61  EE = 0.17  IC 95 % [  1.28;   1.93]
     previo_c   b =    0.74  EE = 0.04  IC 95 % [  0.67;   0.82]
     n = 400  R2 = 0.433
   Residuos según tercio del valor predicho
     bajo   media =  0.10  desviación =  7.67
     medio  media = -0.47  desviación =  8.58
     alto   media =  0.38  desviación =  7.69
   tutorías observadas: de 0 a 17
   ```

5. **Comparar los dos modelos.** Sin ajustar, la asociación es prácticamente nula. Ajustada, 1,61 puntos, con un intervalo de 1,28 a 1,93 que contiene el 1,5 con el que fabricamos los datos. La confusión por puntaje de ingreso estaba tapando el efecto.
6. **Mirar los residuos.** Medias cercanas a cero y desviaciones parecidas: sin señal gruesa de problemas. En la tesis, acompaña con el gráfico.
7. **Fijar el alcance.** Los datos van de 0 a 17 tutorías: el modelo no dice qué pasaría con 40.
8. **Informarlo en la tesis.** En métodos: «Se estimó una regresión lineal por mínimos cuadrados del puntaje final (0–100) sobre el número de tutorías asistidas, ajustada por puntaje de ingreso (centrado en 60). La variable de ajuste se definió antes del análisis. Se emplearon errores estándar robustos HC3 y se inspeccionaron los residuos (Python, statsmodels)». En resultados, una tabla y una frase:

   | | Modelo 1 b [IC 95%] | Modelo 2 b [IC 95%] |
   |---|---|---|
   | Tutorías (por sesión) | −0,09 [−0,43; 0,25] | 1,61 [1,28; 1,93] |
   | Ajuste por puntaje de ingreso | No | Sí |
   | n | 400 | 400 |
   | R² | 0,001 | 0,433 |

   *Nota.* Datos ficticios. Errores estándar robustos HC3.

   «Entre estudiantes con igual puntaje de ingreso, cada tutoría adicional se asoció con 1,61 puntos más en el puntaje final (IC 95%: 1,28 a 1,93). Sin ese ajuste, la asociación fue cercana a cero (−0,09; IC 95%: −0,43 a 0,25). Como la asistencia no fue asignada, no puede descartarse confusión por variables no medidas, como la motivación».

## Qué sostiene la evidencia y qué no

El álgebra de mínimos cuadrados y los estimadores robustos (White, 1980) son teoría estándar; la advertencia sobre coeficientes de control está argumentada por Westreich y Greenland (2013). Una conclusión causal no la sostiene la regresión por sí sola: depende del diseño y de variables que quizá no mediste. Y el ejemplo no es evidencia sobre tutorías: el efecto lo escribimos nosotros.

## Ejercicios graduados

**Básico.** Un modelo ficticio dice: `bienestar = 42 + 3,2 · horas_de_sueño − 5,0 · trabaja`, con bienestar de 0 a 100 y `trabaja` igual a 1 o 0. Interpreta los tres números.

<details><summary>Solución</summary>

42 es el promedio predicho para quien no trabaja y duerme cero horas, un caso que no interesa: convendría centrar el sueño en, por ejemplo, 7 horas. Entre personas con la misma situación laboral, una hora más de sueño se asocia con 3,2 puntos más. Entre personas que duermen lo mismo, quienes trabajan promedian 5 puntos menos. Ninguna de las tres frases es causal.

</details>

**Intermedio.** Una tesis ficticia evalúa un taller de escritura y ajusta por «borradores entregados después del taller». El coeficiente cae de 0,6 a 0,1 y la autora concluye que el taller no sirve. ¿Qué falla?

<details><summary>Solución</summary>

Los borradores pueden ser el camino por el que el taller mejora la nota: un **mediador**. Ajustar por él descuenta esa parte del efecto. Para «¿sirve el taller?» no se ajusta por variables que el taller modifica.

</details>

**Avanzado.** En el script, cambia `0.15` por `0` en la línea de `media_tutorias`, de modo que ir a tutoría deje de depender del puntaje de ingreso. Predice qué ocurrirá con el coeficiente de los dos modelos y con sus errores estándar. Ejecútalo y explica.

<details><summary>Solución</summary>

Sin relación entre ingreso y tutorías, el ingreso deja de ser confusor: los dos modelos deberían estimar valores alrededor de 1,5. El error estándar del modelo ajustado debería ser menor, porque el puntaje de ingreso absorbe buena parte de la variación del puntaje final que en el modelo simple queda como ruido. Es la situación de un experimento con asignación al azar: ajustar por una variable previa ya no corrige sesgo, pero gana precisión.

</details>

## Errores frecuentes

1. **Elegir los predictores por su valor p.** Un confusor importante puede no ser «significativo» en tu muestra, y la selección automática invalida los intervalos que informas después.
2. **Leer todos los coeficientes como efectos.** Solo el predictor de interés admite esa discusión.
3. **Celebrar el R².** Un R² bajo puede convivir con un coeficiente preciso y útil, y uno alto con un coeficiente sesgado.

## Prueba de autonomía
Un borrador de tesis ficticio dice: «Con 120 trabajadoras, cada hora semanal de teletrabajo disminuye el estrés en 0,8 puntos (p = 0,01; R² = 0,31), ajustando por edad, cargo y satisfacción laboral actual. Además, la edad reduce el estrés (b = −0,2)». El teletrabajo se solicita voluntariamente y va de 0 a 16 horas. Sin IA, señala al menos cuatro problemas y reescribe el párrafo de resultados como debería aparecer.

## Producto evaluable
Informe de dos páginas con datos sintéticos o públicos: justificación del ajuste, script con semilla, modelo sin ajustar y ajustado, gráfico de residuos y párrafo de resultados.

## Verificación
- ¿El producto cumple el objetivo «ajustar, diagnosticar e informar una regresión lineal múltiple sin atribuir a sus coeficientes más de lo que dicen»?
- ¿Cada coeficiente comentado tiene unidades, intervalo y lista de ajuste?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Toma un artículo de tu disciplina con una regresión múltiple: identifica el predictor de interés, la justificación del ajuste y las frases causales. Registra DOI o enlace, sección y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Especificación | Mete lo que hay en la planilla | Justifica cada variable de ajuste | Distingue confusores de mediadores con un diagrama |
| Interpretación | Coeficientes sin unidades | Unidades, intervalo y «a igual valor de» | Comprueba una predicción a mano |
| Informe | Solo el modelo que salió bien | Modelo sin ajustar y ajustado | Script con semilla que reproduce cada cifra |
| Alcance | Lenguaje causal sin diseño | Habla de asociación | Nombra un confusor no medido y su dirección probable |

## Fuentes de apoyo

- Gelman, A., Hill, J. y Vehtari, A. (2020). *Regression and other stories*. Cambridge University Press. [https://doi.org/10.1017/9781139161879](https://doi.org/10.1017/9781139161879) — Libro dedicado a la regresión aplicada; para estudiar el tema con más extensión.
- Westreich, D. y Greenland, S. (2013). *The table 2 fallacy: presenting and interpreting confounder and modifier coefficients*. American Journal of Epidemiology, 177(4). [https://doi.org/10.1093/aje/kws412](https://doi.org/10.1093/aje/kws412) — Por qué no debes leer las variables de control como hallazgos.
- White, H. (1980). *A heteroskedasticity-consistent covariance matrix estimator and a direct test for heteroskedasticity*. Econometrica, 48(4). [https://doi.org/10.2307/1912934](https://doi.org/10.2307/1912934) — Origen de los errores estándar robustos a heterocedasticidad.

## Para seguir

- [B04C05 — Inferencia causal](../04-metodologia-cientifica/B04C05-inferencia-causal.md): por qué variables ajustar y por cuáles no.
- [B31C02 — Regresión logística](B31C02-regresion-logistica.md): cuando el desenlace es sí o no.
- [B31C03 — Modelos multinivel](B31C03-modelos-multinivel.md): cuando las observaciones vienen agrupadas.
- [B31C05 — Cuasiexperimentos](B31C05-cuasiexperimentos.md): diseños para sostener más que una asociación.
- [Solución orientativa de esta clase](../../solutions/B31C01.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B30C03 · Proyecto final: una investigación y una ruta de evolución](../30-nuevos-paradigmas-de-formacion-e-investigacion/B30C03-proyecto-final-una-investigacion-y-una-ruta-de-evolucion.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C02 · Regresión logística →](B31C02-regresion-logistica.md) |
<!-- /nav -->
