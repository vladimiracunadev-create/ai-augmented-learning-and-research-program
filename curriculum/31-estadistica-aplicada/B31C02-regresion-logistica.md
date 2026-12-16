<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C01 · Regresión lineal](B31C01-regresion-lineal.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C03 · Modelos multinivel →](B31C03-modelos-multinivel.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B31C02 — Regresión logística

Bloque: Estadística aplicada · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Modelar un desenlace de sí o no y traducir sus coeficientes a probabilidades y diferencias de riesgo que un tribunal de tesis pueda entender.

## Concepto y glosario
La regresión logística modela la probabilidad de que ocurra un desenlace **binario** (dos valores: reprueba o aprueba, deserta o sigue) según uno o más predictores. Como una probabilidad no puede salir de 0 a 1, el modelo no trabaja sobre ella directamente: suma los aportes de los predictores en otra escala, la de los **log-odds**, y después convierte el resultado en probabilidad.

Esta clase continúa [B31C01](B31C01-regresion-lineal.md): la idea de ajustar por otras variables es la misma. Lo nuevo es la escala, y casi todos los errores de interpretación vienen de ahí.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Antes de ejecutar, predice: si la razón de odds de trabajar es cercana a 2,4, ¿trabajar multiplica por 2,4 la probabilidad de reprobar? Ejecuta el script del ejemplo y comprueba.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Dos curvas logísticas con datos ficticios, para estudiantes que trabajan y que no trabajan: la razón de odds es la misma en toda la curva, pero la distancia en puntos porcentuales es de 20 con 50 por ciento de asistencia y de 11 con 95 por ciento](../../assets/diagramas/clases/B31C02.svg)

## Caso de apertura

Matías estudia la reprobación en un ramo de cálculo de primer año, con 900 estudiantes (datos ficticios). Ajusta una regresión logística y obtiene una razón de odds de 2,40 para «trabaja durante el semestre», a igual asistencia. Escribe en su resumen: «Quienes trabajan tienen 2,4 veces más probabilidad de reprobar».

Un miembro de la comisión le pide el cálculo. Con esos mismos datos, el riesgo de reprobar pasa de 30% a 48% al comparar no trabajar con trabajar: es 1,58 veces mayor, no 2,4. El coeficiente estaba bien. La traducción estaba mal, y era la frase que iba a citar la prensa de la universidad.

> 💡 **Ejemplo breve.** Si reprueban 50 de cada 100, las odds son 50 contra 50, es decir, 1. Si reprueban 75 de cada 100, las odds son 75 contra 25, es decir, 3. Las odds se triplicaron; la probabilidad solo se multiplicó por 1,5.

## Conceptos clave en detalle

**Odds.** Probabilidad de que algo ocurra dividida por la probabilidad de que no: p / (1 − p). En español se traduce a veces como «chances» o «momios». *Definición operacional:* con p = 0,20 las odds son 0,25; con p = 0,80 son 4. *Contraejemplo:* usar «odds» y «probabilidad» como sinónimos; solo se parecen cuando p es pequeña.

**Razón de odds (OR).** Odds de un grupo divididas por las de otro. *Definición operacional:* en regresión logística es `exp(coeficiente)`; 1 significa sin diferencia, sobre 1 odds mayores y bajo 1 menores. *Contraejemplo:* leer OR = 2,4 como «2,4 veces más probable» cuando el desenlace es frecuente.

**Razón de riesgos (RR).** Probabilidad de un grupo dividida por la del otro. *Definición operacional:* 47,6% / 30,2% = 1,58. *Contraejemplo:* calcularla en un estudio de casos y controles, donde tú elegiste cuántas personas con el desenlace incluir y, por tanto, la muestra no informa el riesgo.

**Diferencia de riesgos.** Resta de dos probabilidades, en puntos porcentuales. *Definición operacional:* 47,6% − 30,2% = 17,4 puntos. *Contraejemplo:* escribir «aumentó 17,4%»; un aumento de 30 a 48 es de 17 **puntos** y de cerca de 58 **por ciento**.

**Efecto marginal promedio o riesgo estandarizado.** Comparación en probabilidades que respeta el ajuste. *Definición operacional:* predice la probabilidad de cada persona poniéndole `trabaja = 0`, promedia; repite con `trabaja = 1`; compara los dos promedios. *Contraejemplo:* calcularla solo para «la persona promedio» y presentarla como si valiera para todas.

## Desarrollo

### El modelo y su curva

```text
log-odds de reprobar = b0 + b1 · trabaja + b2 · asistencia
```

Los **log-odds** son el logaritmo natural de las odds. Para volver a probabilidad se aplica la función logística, p = 1 / (1 + e^(−log-odds)), que dibuja una curva en S. Por esa forma, una misma OR de 2,4 lleva a alguien de 10% a 21% (11 puntos) y a alguien de 50% a 71% (21 puntos): sin saber de qué riesgo se parte, la OR no dice cuántas reprobaciones están en juego.

### Cuándo la OR se parece a la RR

Cuando el desenlace es raro, odds y probabilidad casi coinciden y la OR aproxima a la RR. Cuando es frecuente, la OR se aleja del 1 más que la RR. Zhang y Yu (1998) usan 10% como referencia de desenlace común y describen esta exageración. En educación y ciencias sociales los desenlaces de interés suelen pasar con holgura de ese 10%, así que la regla práctica es informar siempre probabilidades.

### No compares OR entre modelos sin más

En logística, la OR puede cambiar al agregar una variable que **no** está correlacionada con tu predictor. Mood (2010) muestra por qué y advierte contra comparar OR entre modelos, grupos o muestras. El reflejo «el coeficiente cambió, luego había confusión», aprendido en regresión lineal, aquí puede engañarte.

### ¿Cuántos casos necesito?

Limita sobre todo el número de personas en la categoría **menos frecuente** del desenlace. La regla de «diez eventos por variable» tiene respaldo débil (van Smeden et al., 2016). Vigila además la **separación**: un predictor que adivina el desenlace sin error (nadie con beca reprobó) produce OR absurdas; la corrección de Firth es una forma de manejarla.

Antes de creerle al modelo, confirma qué valor está codificado como 1 y mira la tabla cruzada. Si tu objetivo es predecir y no estimar una asociación, ve a [B31C08](B31C08-machine-learning-como-metodo.md). Y si le pides a la IA que redacte, busca la frase «2,4 veces más probable»: la produce con total fluidez.

## Ejemplo trabajado paso a paso

Reconstruimos el análisis de Matías con datos sintéticos.

1. **Definir el desenlace y la población antes de calcular.** `reprueba = 1` si la nota final es insuficiente, entre quienes llegaron al final del ramo. Quienes se retiraron antes quedan fuera, y eso se declara (ver [B31C04](B31C04-datos-faltantes.md)).
2. **Decidir qué se va a informar.** OR ajustadas en la tabla; riesgos estandarizados, diferencia y razón de riesgos en el texto.
3. **Ejecutar.** Guarda esto como `logistica.py`. Con uv: `uv run --no-project --with numpy --with statsmodels python logistica.py`. Con pip: `pip install numpy statsmodels`. Las 1.000 remuestras pueden tardar alrededor de medio minuto.

   ```python
   import numpy as np
   import statsmodels.api as sm

   # Datos sintéticos: 900 estudiantes de un ramo de primer año
   rng = np.random.default_rng(31002)
   n = 900
   asistencia = rng.uniform(40, 100, n)  # % de clases
   trabaja = rng.binomial(1, 1 / (1 + np.exp(0.04 * (asistencia - 65))))
   eta = -1.00 + 0.90 * trabaja - 0.06 * (asistencia - 70)
   reprueba = rng.binomial(1, 1 / (1 + np.exp(-eta)))


   def diseno(t, a):
       return np.column_stack([np.ones(len(t)), t, (a - 70) / 10])


   X = diseno(trabaja, asistencia)
   m = sm.Logit(reprueba, X).fit(disp=False)
   ic = m.conf_int()
   print(f"n = {n}; reprobaciones = {reprueba.sum()} ({reprueba.mean():.1%})")
   for i, nombre in [(1, "trabaja"), (2, "asistencia/10")]:
       print(f"{nombre:<14} b = {m.params[i]:6.3f}  OR = {np.exp(m.params[i]):5.2f}"
             f"  IC 95 % [{np.exp(ic[i, 0]):.2f}; {np.exp(ic[i, 1]):.2f}]")


   def riesgos(params, a):
       """Riesgo medio si nadie trabajara y si todos trabajaran (estandarización)."""
       return [(1 / (1 + np.exp(-diseno(np.full(len(a), t), a) @ params))).mean() for t in (0, 1)]


   r0, r1 = riesgos(m.params, asistencia)
   boot = []
   for _ in range(1000):
       i = rng.integers(0, n, n)
       a0, a1 = riesgos(sm.Logit(reprueba[i], X[i]).fit(disp=False).params, asistencia[i])
       boot.append((a1 - a0, a1 / a0))
   lo, hi = np.percentile(boot, [2.5, 97.5], axis=0)
   print(f"riesgo estandarizado sin trabajar: {r0:.1%}")
   print(f"riesgo estandarizado trabajando:   {r1:.1%}")
   print(f"diferencia de riesgos: {100 * (r1 - r0):.1f} puntos  IC 95 % [{100 * lo[0]:.1f}; {100 * hi[0]:.1f}]")
   print(f"razón de riesgos: {r1 / r0:.2f}  IC 95 % [{lo[1]:.2f}; {hi[1]:.2f}]")
   for a in (50, 95):
       p = m.predict(diseno(np.array([0, 1]), np.array([a, a])))
       print(f"asistencia {a} %: {p[0]:.1%} -> {p[1]:.1%}  (+{100 * (p[1] - p[0]):.1f} puntos)")
   ```

4. **Leer la salida.** Con Python 3.11 imprime:

   ```text
   n = 900; reprobaciones = 349 (38.8%)
   trabaja        b =  0.874  OR =  2.40  IC 95 % [1.76; 3.26]
   asistencia/10  b = -0.514  OR =  0.60  IC 95 % [0.54; 0.66]
   riesgo estandarizado sin trabajar: 30.2%
   riesgo estandarizado trabajando:   47.6%
   diferencia de riesgos: 17.4 puntos  IC 95 % [11.3; 23.7]
   razón de riesgos: 1.58  IC 95 % [1.34; 1.86]
   asistencia 50 %: 51.7% -> 72.0%  (+20.3 puntos)
   asistencia 95 %: 9.6% -> 20.3%  (+10.7 puntos)
   ```

5. **Leer la OR como OR.** A igual asistencia, las odds de reprobar de quien trabaja son 2,40 veces las de quien no. El intervalo contiene el valor con que se fabricaron los datos: exp(0,90) ≈ 2,46.
6. **Traducir a riesgos.** Si toda la cohorte tuviera la asistencia que tuvo y nadie trabajara, el modelo predice 30,2% de reprobación; si todos trabajaran, 47,6%. Son 17,4 puntos más y una razón de riesgos de 1,58. El intervalo sale de repetir el ajuste completo en 1.000 remuestras de estudiantes.
7. **Mirar dónde.** La misma OR equivale a 20 puntos entre quienes asisten a la mitad de las clases y a 11 entre quienes asisten al 95%.
8. **Informarlo en la tesis.** En métodos: «Se ajustó una regresión logística de la reprobación (sí/no) sobre situación laboral y porcentaje de asistencia (por cada 10 puntos, centrado en 70). Se informan razones de odds con IC 95% y, para facilitar la interpretación, riesgos estandarizados a la distribución de asistencia de la muestra, con intervalos bootstrap percentil (1.000 remuestras, semilla 31002; Python, statsmodels)». En resultados:

   | Predictor | OR ajustada | IC 95% |
   |---|---:|---|
   | Trabaja durante el semestre | 2,40 | 1,76 a 3,26 |
   | Asistencia (por 10 puntos) | 0,60 | 0,54 a 0,66 |

   *Nota.* n = 900, 349 reprobaciones. Datos ficticios.

   «Reprobó el 38,8% de la muestra. A igual asistencia, trabajar se asoció con mayores odds de reprobar (OR = 2,40; IC 95%: 1,76 a 3,26). En términos absolutos, el riesgo estandarizado fue de 47,6% trabajando y 30,2% sin trabajar (diferencia: 17,4 puntos porcentuales; IC 95%: 11,3 a 23,7). El diseño es observacional: quienes trabajan pueden diferir en ingreso familiar o carga de cuidados, no medidos aquí».

## Qué sostiene la evidencia y qué no

La relación entre probabilidad, odds y OR es exacta, y que la OR se aparta de la RR con desenlaces frecuentes está bien establecido (Zhang y Yu, 1998). Sigue abierto qué regla de tamaño muestral usar, y las disciplinas difieren en si prefieren informar OR o efectos en probabilidades. El ejemplo no dice nada sobre estudiantes reales que trabajan.

## Ejercicios graduados

**Básico.** Muestra ficticia: desertan 40 de 200 estudiantes sin beca y 15 de 150 con beca. Calcula la OR y la RR de desertar con beca frente a sin beca.

<details><summary>Solución</summary>

Odds: 15/135 ≈ 0,111 con beca y 40/160 = 0,25 sin beca, así que OR ≈ 0,44. Riesgos: 10% y 20%, así que RR = 0,50. La OR está más lejos de 1.

</details>

**Intermedio.** Un artículo ficticio informa un coeficiente de −0,69 para «participa en mentoría» sobre la probabilidad de abandonar el doctorado y concluye: «la mentoría reduce en 69% el abandono». Corrige la frase.

<details><summary>Solución</summary>

−0,69 está en log-odds. exp(−0,69) ≈ 0,50: las odds de abandonar son la mitad. Cuánto baja la probabilidad depende del riesgo de partida: desde 40% (odds 0,667) se llega a odds 0,333, es decir, 25% (15 puntos y 37,5% menos); desde 10% se llega a cerca de 5,3%. Además, «reduce» es causal y habría que saber cómo se accede a la mentoría.

</details>

**Avanzado.** En el script, cambia el intercepto `-1.00` por `-4.00`, de modo que reprobar sea raro, y deja igual el 0,90 de trabajar. Predice qué ocurrirá con la OR, la RR, la diferencia de riesgos y el ancho de los intervalos. Ejecútalo.

<details><summary>Solución</summary>

La OR verdadera no cambia (exp(0,90) ≈ 2,46), aunque su estimación se moverá y su intervalo será bastante más ancho porque quedan pocos eventos. La RR se acercará a la OR, porque con desenlace raro odds y probabilidad casi coinciden. La diferencia de riesgos caerá a pocos puntos. Es el mismo efecto en log-odds con una importancia absoluta muy distinta.

</details>

## Errores frecuentes

1. **Leer la OR como razón de riesgos con un desenlace frecuente.** Exagera la asociación en la frase que más se va a citar.
2. **Informar solo la OR.** Sin riesgo de base, nadie puede saber cuántas personas están implicadas.
3. **Juzgar el modelo por su porcentaje de aciertos.** Si reprueba el 10%, decir siempre «aprueba» acierta el 90% y no sirve para nada.

## Prueba de autonomía
Una tesis ficticia informa: «Entre 500 pacientes de un centro de salud, de quienes 300 faltaron a algún control, recibir recordatorio por WhatsApp tuvo OR = 0,50 (IC 95%: 0,35 a 0,71) de inasistencia. Por tanto, el recordatorio reduce a la mitad la probabilidad de faltar». Sin IA, explica qué está mal, calcula a qué probabilidad llevaría esa OR a un grupo que sin recordatorio falta el 60% de las veces y reescribe la conclusión.

## Producto evaluable
Informe de dos páginas sobre una regresión logística con datos sintéticos o públicos: definición del desenlace, tabla cruzada, script con semilla, tabla de OR con intervalos, riesgos estandarizados para el predictor de interés y párrafo de resultados con su limitación.

## Verificación
- ¿El producto cumple el objetivo «modelar un desenlace de sí o no y traducir sus coeficientes a probabilidades y diferencias de riesgo»?
- ¿Distingues en cada frase odds, probabilidad, puntos porcentuales y por ciento?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Toma un artículo de tu área que informe una OR y calcula, aproximadamente, a qué diferencia de riesgos equivale con la frecuencia del desenlace. Registra DOI o enlace y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Escala | Confunde odds con probabilidad | Interpreta la OR como OR | Traduce a riesgos estandarizados con intervalo |
| Magnitud | Solo OR o solo p | OR con IC y riesgo de base | Muestra cómo cambia la diferencia según el punto de partida |
| Informe | Salida del programa pegada | Tabla y párrafo legibles | Script con semilla que reproduce cada cifra |
| Alcance | Afirma que el predictor causa el desenlace | Lenguaje de asociación | Discute confusores y posibles mediadores |

## Fuentes de apoyo

- Zhang, J. y Yu, K. F. (1998). *What's the relative risk? A method of correcting the odds ratio in cohort studies of common outcomes*. JAMA, 280(19). [https://doi.org/10.1001/jama.280.19.1690](https://doi.org/10.1001/jama.280.19.1690) — Por qué la OR exagera la RR cuando el desenlace es común.
- Mood, C. (2010). *Logistic regression: why we cannot do what we think we can do, and what we can do about it*. European Sociological Review, 26(1). [https://doi.org/10.1093/esr/jcp006](https://doi.org/10.1093/esr/jcp006) — Por qué no se comparan OR entre modelos o grupos sin más.
- van Smeden, M., de Groot, J. A. H., Moons, K. G. M., Collins, G. S., Altman, D. G., Eijkemans, M. J. C. y Reitsma, J. B. (2016). *No rationale for 1 variable per 10 events criterion for binary logistic regression analysis*. BMC Medical Research Methodology, 16(1). [https://doi.org/10.1186/s12874-016-0267-3](https://doi.org/10.1186/s12874-016-0267-3) — Los límites de la regla de diez eventos por variable, y la separación.

## Para seguir

- [B31C01 — Regresión lineal](B31C01-regresion-lineal.md): el ajuste por otras variables, con desenlace numérico.
- [B31C03 — Modelos multinivel](B31C03-modelos-multinivel.md): cuando las personas vienen agrupadas en cursos o centros.
- [B31C08 — Machine learning como método de investigación](B31C08-machine-learning-como-metodo.md): cuando el objetivo es predecir.
- [B04C05 — Inferencia causal](../04-metodologia-cientifica/B04C05-inferencia-causal.md): qué falta para decir «reduce».
- [Solución orientativa de esta clase](../../solutions/B31C02.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C01 · Regresión lineal](B31C01-regresion-lineal.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C03 · Modelos multinivel →](B31C03-modelos-multinivel.md) |
<!-- /nav -->
