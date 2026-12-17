<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B35C03 · Extracción de datos y riesgo de sesgo](B35C03-extraccion-y-riesgo-de-sesgo.md) | [Bloque 35](README.md) · [Índice](../INDEX.md) | [B35C05 · Certeza de la evidencia e informe de la revisión →](B35C05-certeza-e-informe-de-la-revision.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B35C04 — Combinar resultados: metaanálisis

Bloque: Revisiones sistemáticas y metaanálisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Calcular, comprobar e informar un metaanálisis de efectos fijos y aleatorios a partir de los datos extraídos de cada estudio.

## Concepto y glosario
Un metaanálisis combina las estimaciones de varios estudios en una síntesis numérica, dando más peso a las más precisas. Su resultado completo tiene tres partes: cuánto es el efecto, con qué incertidumbre se conoce y cuánto cambia de un estudio a otro.

**En palabras sencillas:** explícaselo a una persona ajena a tu área y contrasta tu definición con una fuente pertinente.

## Laboratorio guiado
Predice qué estudio pesará más, ejecuta el script y cambia la desviación estándar de E04 para ver qué se mueve. Documenta decisiones y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Gráfico de bosque de seis ensayos ficticios, con el efecto combinado fijo, el de efectos aleatorios con su intervalo y el intervalo de predicción, que cruza el cero](../../assets/diagramas/clases/B35C04.svg)

## Caso de apertura

Javiera tiene seis ensayos aleatorizados sobre tutorías entre pares (caso y datos ficticios; viene de [B35C03](B35C03-extraccion-y-riesgo-de-sesgo.md)). Con efectos fijos obtiene 0,24 (0,13 a 0,36); con aleatorios, 0,30 (0,11 a 0,48); con el ajuste de Hartung-Knapp, 0,30 (0,04 a 0,55); y su intervalo de predicción va de −0,25 a 0,84.

Son cuatro intervalos, y la facultad que decidirá si financia tutores le ha pedido «el número». Si elige ahora, después de verlos, elegirá el que mejor le queda.

> 💡 **Ejemplo breve.** Dos ensayos encuentran 0,10 con 400 alumnos y 0,70 con 40. El promedio simple es 0,40. Ponderando por tamaño, se acerca a 0,15. Y ninguna de las dos cifras avisa que los estudios se contradicen: eso hay que calcularlo aparte.

## Conceptos clave en detalle

**g de Hedges.** Diferencia de medias estandarizada con una corrección para muestras pequeñas. *Definición operacional:* la diferencia entre medias dividida por la desviación estándar combinada, multiplicada por 1 − 3/(4·gl − 1). *Contraejemplo:* promediar puntos con notas.

**Modelo de efecto fijo.** Supone un único efecto verdadero común a todos los estudios; las diferencias observadas serían error de muestreo. *Definición operacional:* peso de cada estudio = 1/varianza. *Contraejemplo:* usarlo para generalizar a universidades con programas distintos.

**Modelo de efectos aleatorios.** Supone que cada estudio tiene su propio efecto verdadero, sacado de una distribución, y estima la media de esa distribución. *Definición operacional:* peso = 1/(varianza + tau²), donde tau² es la varianza entre efectos verdaderos. *Contraejemplo:* creer que «corrige» la mezcla de estudios que no son comparables.

**Heterogeneidad.** Variación entre efectos verdaderos. *Definición operacional:* Q la contrasta, I² estima qué proporción de la variación observada no se debe a muestreo y tau la expresa en unidades del efecto. *Contraejemplo:* informar «I² = 56%» como si fuera el tamaño de la variación; es una proporción.

**Intervalo de predicción.** Rango en que se espera el efecto verdadero de un estudio nuevo similar. *Definición operacional:* suma tau² a la incertidumbre de la media. *Contraejemplo:* leer el intervalo de confianza de la media como «lo que pasará en mi facultad».

## Desarrollo

### ¿Se puede combinar?

[B20C05](../20-tipologia-de-articulos-tesis-y-publicaciones/B20C05-metanalisis.md) introduce la lógica partiendo de efectos ya calculados; aquí se calculan desde lo extraído y se ajusta la inferencia. Antes de abrir Python, comprueba que compartan constructo y comparador y que las muestras sean independientes. Si no se puede combinar, la guía SWiM da nueve ítems para informar una síntesis sin metaanálisis (Campbell et al., 2020).

### De medias a un efecto con su varianza

Para cada estudio necesitas seis números: n, media y desviación estándar de cada grupo. La varianza de la d es aproximadamente

$$\operatorname{Var}(d) = \frac{n_t+n_c}{n_t n_c} + \frac{d^2}{2(n_t+n_c)}$$

y la de g es esa misma por el cuadrado de la corrección. Fija antes el signo (aquí, positivo favorece a la tutoría).

### Los dos modelos, en tres líneas

Con efectos $g_i$, varianzas $v_i$ y pesos $w_i$, el efecto combinado es siempre $\sum w_i g_i / \sum w_i$, con error estándar $\sqrt{1/\sum w_i}$. En efecto fijo, $w_i = 1/v_i$. En aleatorios, $w_i = 1/(v_i + \hat\tau^2)$. El estimador clásico de $\tau^2$ es el de DerSimonian y Laird (1986): $(Q - (k-1))/C$, truncado en cero, con $C = \sum w_i - \sum w_i^2 / \sum w_i$ calculado con los pesos fijos y $k$ el número de estudios.

Con $\tau^2 > 0$ los pesos se emparejan: el ensayo grande pierde influencia.

El modelo se elige por la pregunta y los supuestos, en el protocolo, y no según el resultado de la prueba Q ni según cuál dé el intervalo más amable (Borenstein et al., 2010).

### El problema de los pocos estudios

El intervalo DL habitual trata $\tau^2$ como conocido y con pocos estudios queda estrecho. El método de Hartung, Knapp, Sidik y Jonkman (HKSJ) reescala el error estándar según la dispersión observada y usa una t con $k-1$ grados de libertad. En las simulaciones de IntHout et al. (2014), con α de 5%, los errores de tipo I de HKSJ a lo sumo se duplicaron y los de DL podían superar el 30%; los autores piden cautela adicional con cinco o menos estudios de tamaños muy desiguales.

El **intervalo de predicción** se calcula, de forma aproximada, como $\hat\mu \pm t_{k-2}\sqrt{\hat\tau^2 + EE^2}$. Contesta otra pregunta: no cuál es el efecto medio, sino qué efecto puede tener el programa en un lugar nuevo.

## Ejemplo trabajado paso a paso

Resolvamos el caso completo. Los seis ensayos son ficticios.

1. **Releer el protocolo.** Análisis principal: efectos aleatorios. El intervalo HKSJ y el de predicción se fijan antes de calcular, como enmienda fechada.
2. **Ejecutar.** Guarda esto como `metaanalisis.py`. Necesita NumPy y SciPy; con uv no hay que instalarlos aparte (con pip: `pip install numpy scipy`).

   ```python
   from math import sqrt

   import numpy as np
   from scipy import stats

   # Seis ensayos aleatorizados FICTICIOS de tutoría entre pares.
   # (id, n_t, media_t, de_t, n_c, media_c, de_c): examen de 0 a 100
   datos = [
       ("E01", 210, 61.8, 14.0, 205, 60.6, 13.6),
       ("E02", 64, 66.9, 12.1, 61, 61.2, 12.8),
       ("E04", 38, 58.4, 10.2, 41, 50.3, 11.0),
       ("E05", 120, 70.3, 15.5, 118, 67.9, 15.1),
       ("E06", 45, 55.0, 9.4, 44, 53.9, 9.9),
       ("E07", 85, 63.5, 13.3, 88, 57.8, 12.7),
   ]


   def hedges(nt, mt, st, nc, mc, sc):
       gl = nt + nc - 2
       d = (mt - mc) / sqrt(((nt - 1) * st**2 + (nc - 1) * sc**2) / gl)
       j = 1 - 3 / (4 * gl - 1)  # corrección por muestras pequeñas
       var_d = (nt + nc) / (nt * nc) + d**2 / (2 * (nt + nc))
       return j * d, j**2 * var_d


   ids = [f[0] for f in datos]
   g, v = np.array([hedges(*f[1:]) for f in datos]).T
   k = len(g)

   # Efecto fijo: pesos 1/varianza
   w = 1 / v
   fijo, ee_f = np.sum(w * g) / w.sum(), sqrt(1 / w.sum())

   # Heterogeneidad y tau2 de DerSimonian-Laird
   Q = np.sum(w * (g - fijo) ** 2)
   tau2 = max(0, (Q - (k - 1)) / (w.sum() - np.sum(w**2) / w.sum()))
   I2 = max(0, (Q - (k - 1)) / Q)

   # Efectos aleatorios: pesos 1/(varianza + tau2)
   wa = 1 / (v + tau2)
   alea, ee_a = np.sum(wa * g) / wa.sum(), sqrt(1 / wa.sum())

   print("id      g     IC 95 %         peso fijo  peso aleat.")
   for i in range(k):
       e = 1.96 * sqrt(v[i])
       print(f"{ids[i]}  {g[i]:5.2f}  [{g[i]-e:5.2f}; {g[i]+e:5.2f}]"
             f"   {w[i]/w.sum():7.1%}    {wa[i]/wa.sum():7.1%}")


   def ic(nombre, m, semi):
       print(f"{nombre:<28}{m:5.2f}  [{m-semi:5.2f}; {m+semi:5.2f}]")


   z = stats.norm.ppf(0.975)
   print(f"\nQ = {Q:.2f} (gl = {k-1}, p = {stats.chi2.sf(Q, k-1):.3f})")
   print(f"I2 = {I2:.1%}   tau2 = {tau2:.4f}   tau = {sqrt(tau2):.3f}\n")
   ic("efecto fijo", fijo, z * ee_f)
   ic("aleatorios (DL, normal)", alea, z * ee_a)
   q = np.sum(wa * (g - alea) ** 2) / (k - 1)
   ee_hk = ee_a * sqrt(q)
   ic("aleatorios (DL + HKSJ)", alea, stats.t.ppf(0.975, k - 1) * ee_hk)
   ic("intervalo de predicción", alea, stats.t.ppf(0.975, k - 2) * sqrt(tau2 + ee_a**2))

   print("\nsin cada estudio (aleatorios, DL):")
   for i in range(k):
       gi, vi = np.delete(g, i), np.delete(v, i)
       wi = 1 / vi
       fi = np.sum(wi * gi) / wi.sum()
       Qi = np.sum(wi * (gi - fi) ** 2)
       t2 = max(0, (Qi - (k - 2)) / (wi.sum() - np.sum(wi**2) / wi.sum()))
       wr = 1 / (vi + t2)
       m, ee = np.sum(wr * gi) / wr.sum(), sqrt(1 / wr.sum())
       print(f"  sin {ids[i]}: {m:5.2f}  [{m-z*ee:5.2f}; {m+z*ee:5.2f}]  tau2 = {t2:.4f}")
   ```

3. **Leer la salida.** `uv run --no-project --with numpy --with scipy python metaanalisis.py` imprime:

   ```text
   id      g     IC 95 %         peso fijo  peso aleat.
   E01   0.09  [-0.11;  0.28]     37.4%      23.7%
   E02   0.46  [ 0.10;  0.81]     11.1%      15.0%
   E04   0.76  [ 0.30;  1.21]      6.7%      11.2%
   E05   0.16  [-0.10;  0.41]     21.4%      20.1%
   E06   0.11  [-0.30;  0.53]      8.1%      12.6%
   E07   0.44  [ 0.14;  0.74]     15.3%      17.5%

   Q = 11.27 (gl = 5, p = 0.046)
   I2 = 55.6%   tau2 = 0.0293   tau = 0.171

   efecto fijo                  0.24  [ 0.13;  0.36]
   aleatorios (DL, normal)      0.30  [ 0.11;  0.48]
   aleatorios (DL + HKSJ)       0.30  [ 0.04;  0.55]
   intervalo de predicción      0.30  [-0.25;  0.84]

   sin cada estudio (aleatorios, DL):
     sin E01:  0.36  [ 0.15;  0.56]  tau2 = 0.0241
     sin E02:  0.27  [ 0.06;  0.48]  tau2 = 0.0319
     sin E04:  0.23  [ 0.07;  0.38]  tau2 = 0.0104
     sin E05:  0.34  [ 0.10;  0.58]  tau2 = 0.0438
     sin E06:  0.33  [ 0.11;  0.54]  tau2 = 0.0366
     sin E07:  0.27  [ 0.05;  0.48]  tau2 = 0.0322
   ```

4. **Mirar los pesos.** E01, grande y casi nulo, pasa de 37% a 24% del peso. Por eso el efecto aleatorio supera al fijo.
5. **Mirar la heterogeneidad.** I² de 56% y tau de 0,17, más de la mitad del efecto medio.
6. **Leer media y predicción.** 0,30 (HKSJ: 0,04 a 0,55): la media es probablemente positiva. Predicción de −0,25 a 0,84: en una facultad nueva caben un efecto levemente negativo y uno grande.
7. **Probar la fragilidad.** Ninguna exclusión cambia el signo. Sin E04 la media baja a 0,23 y tau² cae a un tercio: vale leer qué hizo distinto ese ensayo.
8. **Comprobar por otra vía.** Pasa los mismos datos por un paquete mantenido (`statsmodels` en Python o `metafor` en R) y coteja.
9. **Redactar.** «Seis ensayos (1.119 estudiantes; datos ficticios). Efectos aleatorios, tau² DL, IC HKSJ: g = 0,30 (IC 95%: 0,04 a 0,55); I² = 56%, tau = 0,17; intervalo de predicción 95%: −0,25 a 0,84». Y para la facultad: «En promedio parece ayudar un poco; no podemos asegurar que ayude aquí. Proponemos un piloto evaluado».

## Qué sostiene la evidencia y qué no

La diferencia entre modelos es teoría establecida (Borenstein et al., 2010), y los problemas del intervalo DL con pocos estudios tienen respaldo en simulaciones (IntHout et al., 2014). En 72,4% de 479 metaanálisis Cochrane significativos y con heterogeneidad, el intervalo de predicción admitía un efecto nulo o de signo contrario (IntHout et al., 2016).

No se sostiene que combinar estudios sesgados elimine su sesgo, ni que haya un I² que prohíba combinar. Con seis estudios, subgrupos y pruebas de asimetría tienen muy poca capacidad.

## Ejercicios graduados

**Básico.** Dos estudios dan g = 0,20 con varianza 0,01 y g = 0,60 con varianza 0,04. Calcula a mano el efecto fijo.

<details><summary>Solución</summary>

Pesos 100 y 25. Efecto: (100 · 0,20 + 25 · 0,60)/125 = 35/125 = 0,28. Error estándar: √(1/125) ≈ 0,089. IC 95%: aproximadamente de 0,10 a 0,46. El promedio simple habría dado 0,40.

</details>

**Intermedio.** Con esos dos estudios, calcula Q, tau² de DL y el efecto aleatorio. ¿Hacia dónde se movió?

<details><summary>Solución</summary>

Q = 100 · (−0,08)² + 25 · 0,32² = 3,20. C = 125 − (100² + 25²)/125 = 40. tau² = (3,20 − 1)/40 = 0,055. Nuevos pesos ≈ 15,4 y 10,5; efecto ≈ 0,36. Subió porque los pesos se emparejan y el estudio favorable gana influencia. Con dos estudios, tau² es inestimable en la práctica: sirve solo para la aritmética.

</details>

**Avanzado.** Un tesista informa: «Se usó efecto fijo porque Q no fue significativa (p = 0,18, k = 4). g = 0,35 (0,21 a 0,49). La intervención tendrá un efecto de entre 0,21 y 0,49 en nuestras escuelas». Señala tres errores.

<details><summary>Solución</summary>

Eligió el modelo por Q, que con cuatro estudios tiene poca potencia: no rechazar no muestra homogeneidad. Quiere generalizar a otros contextos, que es una pregunta de efectos aleatorios y, con k = 4, con un intervalo que reconozca lo mal estimado que está tau². Y leyó un intervalo de confianza como rango de lo que ocurrirá en sus escuelas; esa es la pregunta del intervalo de predicción, bastante más ancho.

</details>

## Errores frecuentes

1. **Elegir modelo después de ver los resultados.** Se fija en el protocolo; lo demás es sensibilidad.
2. **Informar la media sin heterogeneidad.** Oculta que los efectos pueden ir de −0,2 a 0,8.
3. **Meter la misma muestra dos veces.** Dos informes de los mismos alumnos no son dos estudios.
4. **No mirar el signo.** En un instrumento donde menos es mejor, un buen resultado entra como daño.

## Prueba de autonomía
Un informe ficticio dice: «Metaanálisis de efectos aleatorios de 5 ensayos sobre práctica espaciada: g = 0,42 (IC 95% DL: 0,06 a 0,78), I² = 71%, tau = 0,31. Uno de los ensayos aporta el efecto más alto, 1,10, con 28 participantes. Sin ese ensayo, g = 0,24 (−0,03 a 0,51). Conclusión: está demostrado que la práctica espaciada funciona en cualquier aula». Sin IA, explica qué sostienen estos números y qué no, estima de manera aproximada un intervalo de predicción (usa t = 3,18) y reescribe la conclusión.

## Producto evaluable
Metaanálisis reproducible con al menos cinco estudios: tabla de entrada, script, salida con ambos modelos, intervalo de predicción, exclusión por turno y un párrafo de resultados.

## Verificación
- ¿El producto cumple el objetivo de la clase?
- ¿La explicación distingue hechos de suposiciones?
- ¿Puedes aplicarlo en un caso distinto sin IA?
- ¿Identificaste una limitación y un paso de mejora?

## Profundización
Repite el análisis con `combine_effects` de `statsmodels` o con `metafor` y compara cifra por cifra. Registra paquete, versión y fecha.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Efectos | Escalas mezcladas | g con varianza | Cada cifra trazable |
| Modelo | Elegido por el resultado | Fijado antes | Informa estimador e intervalo |
| Heterogeneidad | Ausente | I² y tau | Intervalo de predicción |
| Fragilidad | No se prueba | Exclusión por turno | Explica qué estudio mueve el resultado |
| Comunicación | «Funciona» | Magnitud e intervalo | No promete el efecto local |

## Fuentes de apoyo

- Borenstein, M., Hedges, L. V., Higgins, J. P. T. y Rothstein, H. R. (2010). *A basic introduction to fixed-effect and random-effects models for meta-analysis*. Research Synthesis Methods, 1(2). [https://doi.org/10.1002/jrsm.12](https://doi.org/10.1002/jrsm.12) — Supuestos de cada modelo.
- DerSimonian, R. y Laird, N. (1986). *Meta-analysis in clinical trials*. Controlled Clinical Trials, 7(3). [https://doi.org/10.1016/0197-2456(86)90046-2](https://doi.org/10.1016/0197-2456(86)90046-2) — El artículo del estimador clásico de efectos aleatorios.
- IntHout, J., Ioannidis, J. P. A. y Borm, G. F. (2014). *The Hartung-Knapp-Sidik-Jonkman method for random effects meta-analysis is straightforward and considerably outperforms the standard DerSimonian-Laird method*. BMC Medical Research Methodology, 14(1). [https://doi.org/10.1186/1471-2288-14-25](https://doi.org/10.1186/1471-2288-14-25) — Por qué ajustar con pocos estudios.
- IntHout, J., Ioannidis, J. P. A., Rovers, M. M. y Goeman, J. J. (2016). *Plea for routinely presenting prediction intervals in meta-analysis*. BMJ Open, 6(7). [https://doi.org/10.1136/bmjopen-2015-010247](https://doi.org/10.1136/bmjopen-2015-010247) — El intervalo de predicción y su interpretación.
- Campbell, M., McKenzie, J. E., Sowden, A. et al. (2020). *Synthesis without meta-analysis (SWiM) in systematic reviews: reporting guideline*. BMJ, 368. [https://doi.org/10.1136/bmj.l6890](https://doi.org/10.1136/bmj.l6890) — Qué informar cuando no puedes combinar.

## Para seguir

- [B35C05 — Certeza de la evidencia e informe de la revisión](B35C05-certeza-e-informe-de-la-revision.md): cuánto confiar en este 0,30.
- [B20C05 — Metaanálisis](../20-tipologia-de-articulos-tesis-y-publicaciones/B20C05-metanalisis.md): la introducción al tema.
- [B37C02 — R para investigar](../37-herramientas-de-analisis/B37C02-r-para-investigar.md): el entorno de `metafor`.
- [Solución orientativa de esta clase](../../solutions/B35C04.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B35C03 · Extracción de datos y riesgo de sesgo](B35C03-extraccion-y-riesgo-de-sesgo.md) | [Bloque 35](README.md) · [Índice](../INDEX.md) | [B35C05 · Certeza de la evidencia e informe de la revisión →](B35C05-certeza-e-informe-de-la-revision.md) |
<!-- /nav -->
