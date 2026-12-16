<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 7 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C06 · Series de tiempo](B31C06-series-de-tiempo.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C08 · Machine learning como método de investigación →](B31C08-machine-learning-como-metodo.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B31C07 — Estadística bayesiana

Bloque: Estadística aplicada · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Combinar una distribución previa con datos, leer la posterior e informar cuánto dependen las conclusiones de lo que se supuso.

## Concepto y glosario
La estadística bayesiana describe con probabilidades lo que no sabes sobre una cantidad. Partes de una **distribución previa** (qué valores te parecen plausibles antes de ver los datos), escribes un **modelo** de cómo se generan los datos y obtienes, por el teorema de Bayes, una **distribución posterior** (qué valores te parecen plausibles después de verlos).

**En palabras sencillas:** empiezas con una opinión dicha en números, los datos la corrigen y terminas con una opinión nueva, también en números. Cuantos más datos hay, menos importa por dónde empezaste.

## Laboratorio guiado
Antes de ejecutar el script, predice cuál de las tres previas dará la diferencia más pequeña con 40 personas por grupo y si la discrepancia seguirá con 400. Ejecútalo, compara y luego inventa una cuarta previa que defendería alguien convencido de que los recordatorios no sirven.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Caso de apertura

Fernanda hace su tesina sobre una ayudantía (caso ficticio). Sorteó a 80 estudiantes: a 40 les llegó un recordatorio antes de cada entrega y a 40 no. Entregaron a tiempo 29 y 23: 72,5% contra 57,5%.

Su jefa de carrera le pregunta: «¿Qué tan probable es que el recordatorio ayude? ¿Y que ayude al menos diez puntos? Por menos no contrato el servicio». Un valor p no contesta ninguna de las dos, porque se calcula *suponiendo* que no hay efecto (lo viste en [B07C07](../07-laboratorios/B07C07-estadistica-inferencial.md)). Un análisis bayesiano sí, a cambio de que Fernanda diga qué creía antes de mirar.

> 💡 **Ejemplo breve.** Si una amiga acierta tres veces seguidas qué carta vas a sacar, no concluyes que es vidente. Si acierta tres veces seguidas qué micro va a pasar, concluyes que conoce el recorrido. Los datos son igual de buenos; lo que cambia es lo que era plausible antes.

![Tres curvas: una previa ancha, la verosimilitud de los datos y la posterior resultante, más estrecha y situada entre ambas](../../assets/diagramas/clases/B31C07.svg)

## Conceptos clave en detalle

**Previa.** Distribución sobre el **parámetro** (la cantidad desconocida, como una tasa) antes de usar los datos. *Definición operacional:* familia, números y justificación, escritos antes del análisis. *Contraejemplo:* elegirla después de ver cuál deja la conclusión más bonita.

**Verosimilitud.** Cuán probables serían los datos para cada valor del parámetro. *Definición operacional:* sale del modelo; 29 entregas de 40 son mucho más esperables con tasa 0,70 que con 0,30. *Contraejemplo:* leerla como la probabilidad de cada valor del parámetro; eso es la posterior.

**Posterior.** Distribución sobre el parámetro después de combinar previa y verosimilitud. *Definición operacional:* se resume con mediana o media, un intervalo y las probabilidades que importan para decidir. *Contraejemplo:* informar solo la media, sin incertidumbre.

**Intervalo de credibilidad.** Rango que contiene una proporción dada de la posterior. *Definición operacional:* uno del 95% dice que, **dados modelo, previa y datos**, el parámetro está ahí con probabilidad 0,95. *Contraejemplo:* dar esa lectura a un intervalo de confianza, un error documentado (Morey y colaboradores, 2016).

**Sensibilidad a la previa.** Repetir el análisis con otras previas razonables. *Definición operacional:* una tabla con al menos tres, incluida una escéptica. *Contraejemplo:* probar tres casi idénticas y declarar que el resultado es robusto.

## Desarrollo

### La regla, con números que caben en la mano

La posterior es proporcional a la previa multiplicada por la verosimilitud. Supón que la tasa de entregas solo puede ser 0,5 o 0,7, que antes les das la misma probabilidad y que observas 3 entregas a tiempo de 3.

| Tasa | Previa | Probabilidad de 3 de 3 | Producto | Posterior |
|---:|---:|---:|---:|---:|
| 0,5 | 0,50 | 0,125 | 0,0625 | 0,27 |
| 0,7 | 0,50 | 0,343 | 0,1715 | 0,73 |

La última columna es el producto dividido por la suma de los productos (0,234), para que el total sea 1. Eso es todo: multiplicar y reescalar.

### Un caso donde la cuenta sale sola

Para una proporción hay un atajo. Si la previa es una **distribución beta** con parámetros *a* y *b*, y observas *k* éxitos en *n* intentos, la posterior es una beta con *a + k* y *b + n − k*. Puedes leer *a* y *b* como éxitos y fracasos vistos de antemano: Beta(1, 1) es plana; Beta(6, 4) se centra en 60% y pesa como diez observaciones; Beta(60, 40) tiene el mismo centro y pesa como cien. Al escribir tu previa, pregúntate cuántos datos es honesto que valga.

### De dónde sale una previa

| Origen | Cuándo sirve | Riesgo |
|---|---|---|
| Plana | No sabes nada y tienes bastantes datos | Puede dar peso a valores absurdos |
| Débilmente informativa | Sabes qué sería ridículo | Poco, si la documentas |
| Estudios anteriores | Se parecen a tu contexto | Heredas sus sesgos |
| Juicio de expertos | Hay oficio y no datos | Exceso de confianza |
| Escéptica | Quieres saber si convencerías a quien duda | Ninguno especial |

Una previa se puede probar antes de usarla simulando datos desde ella (**chequeo predictivo previo**): si considera normal que la mitad de los cursos tenga cero entregas, está mal y te enteraste gratis. Después de ajustar se hace lo mismo desde la posterior, para ver si el modelo genera datos parecidos a los tuyos. Gabry y colaboradores (2019) argumentan que los gráficos ayudan en cada etapa de ese ciclo de construir y revisar el modelo.

### Cuando no hay atajo

La mayoría de los modelos, como los de [B31C03](B31C03-modelos-multinivel.md), no tiene atajo. Se usan **cadenas de Markov Monte Carlo** (MCMC), que extraen muestras de la posterior (Stan, PyMC, `brms`). Antes de leerlas revisa la convergencia: R̂ cercano a 1, **tamaño efectivo de muestra** suficiente y ninguna advertencia del muestreador.

### Qué preguntarle a la posterior, y cómo informarlo

Con muestras de la posterior, contestar es contar. La probabilidad de que el recordatorio ayude es la fracción de muestras con diferencia mayor que cero; la de que ayude al menos 10 puntos, la fracción mayor que 10. Son preguntas distintas, y el umbral se fija por la decisión, antes de mirar.

Kruschke (2021) propone una guía de informe. Lo mínimo en una tesis: modelo y previas justificadas; programa y semilla; diagnósticos si hubo MCMC; posterior con intervalo y probabilidades relevantes; chequeo del modelo; sensibilidad a la previa.

## Ejemplo trabajado paso a paso

Vamos a contestarle a la jefa de carrera. Los datos se generan con tasas verdaderas de 55% sin recordatorio y 70% con él, es decir, un efecto real de 15 puntos.

1. **Escribir la pregunta y el umbral.** Parámetro de interés: diferencia entre las dos tasas, en puntos porcentuales. Probabilidades pedidas: P(diferencia > 0) y P(diferencia > 10).
2. **Fijar las previas antes de mirar.** Tres, iguales para ambos grupos para no presuponer un efecto: plana Beta(1, 1); moderada Beta(6, 4), que espera tasas en torno a 60% con poca convicción; muy informativa Beta(60, 40), que está bastante segura de que ambas tasas rondan 60% y por tanto es escéptica ante diferencias grandes.
3. **Ejecutar.** Guarda esto como `bayes.py`. Necesita NumPy: `uv run --no-project --with numpy==2.2.6 python bayes.py`, o bien `pip install numpy==2.2.6` y después `python3 bayes.py`.

   ```python
   import numpy as np

   rng = np.random.default_rng(3107)


   def datos(n):
       """Entregas a tiempo, ficticias. Tasas verdaderas: 0,55 sin y 0,70 con recordatorio."""
       return int(rng.binomial(n, 0.55)), int(rng.binomial(n, 0.70)), n


   def analiza(nombre, k0, k1, n, a, b, draws=400_000):
       g = np.random.default_rng(99)
       p0 = g.beta(a + k0, b + n - k0, draws)
       p1 = g.beta(a + k1, b + n - k1, draws)
       d = 100 * (p1 - p0)
       lo, med, hi = np.percentile(d, [2.5, 50, 97.5])
       print(f"{nombre:16s} {med:5.1f}  [{lo:6.1f}; {hi:5.1f}]   "
             f"{np.mean(d > 0):6.3f}   {np.mean(d > 10):6.3f}")


   previas = {"plana": (1, 1), "moderada": (6, 4), "muy informativa": (60, 40)}
   for n in (40, 400):
       k0, k1, n = datos(n)
       print(f"\nn = {n} por grupo · sin: {k0}/{n} ({k0 / n:.1%}) · con: {k1}/{n} ({k1 / n:.1%})")
       print(f"{'previa':16s} {'dif.':>5s}  {'cred. 95 % (puntos)':17s} P(d>0)  P(d>10)")
       for nombre, (a, b) in previas.items():
           analiza(nombre, k0, k1, n, a, b)
   ```

4. **Leer la salida.**

   ```text
   n = 40 por grupo · sin: 23/40 (57.5%) · con: 29/40 (72.5%)
   previa            dif.  cred. 95 % (puntos) P(d>0)  P(d>10)
   plana             14.4  [  -6.0;  34.0]    0.917    0.664
   moderada          12.0  [  -6.7;  30.3]    0.897    0.584
   muy informativa    4.3  [  -7.1;  15.6]    0.769    0.161

   n = 400 por grupo · sin: 218/400 (54.5%) · con: 279/400 (69.8%)
   previa            dif.  cred. 95 % (puntos) P(d>0)  P(d>10)
   plana             15.2  [   8.5;  21.8]    1.000    0.937
   moderada          14.9  [   8.3;  21.4]    1.000    0.927
   muy informativa   12.2  [   6.2;  18.1]    1.000    0.765
   ```

5. **¿Ayuda?** Con 40 por grupo, la probabilidad es 0,92 con previa plana, 0,90 con la moderada y 0,77 con la muy informativa.
6. **¿Ayuda lo suficiente?** Que supere los 10 puntos tiene probabilidad 0,66, 0,58 o 0,16. Esto era lo que la jefa de carrera necesitaba saber: la respuesta a «¿vale lo que cuesta?» todavía **depende de con qué convicción se llegue**.
7. **¿Qué hacen más datos?** Con 400 por grupo, plana y moderada casi coinciden (0,94 y 0,93), y hasta la muy informativa sube a 0,77. Los datos terminan dominando a la previa, y «terminar» puede tardar.
8. **Redactar.** «En 80 estudiantes sorteados (datos sintéticos, semilla 3107), la diferencia en entregas a tiempo tuvo una mediana posterior de 14,4 puntos con previas Beta(1, 1) (credibilidad del 95%: −6,0 a 34,0; P(d > 0) = 0,92; P(d > 10) = 0,66). La conclusión sobre el umbral es sensible a la previa: P(d > 10) baja a 0,58 con Beta(6, 4) y a 0,16 con Beta(60, 40)».
9. **Decidir.** Ni contratar por todo el año ni descartar: otro semestre con sorteo y con el tamaño fijado antes de empezar.

## Qué sostiene la evidencia y qué no

Dados modelo y previa, la posterior se sigue por matemática. Cómo elegir la previa se discute; Van de Schoot y colaboradores (2021) dan un panorama del proceso completo. Lo bayesiano no es más objetivo: hace explícita una decisión. Y no arregla una mala asignación ni una mala medición.

## Ejercicios graduados

**Básico.** Con previa Beta(2, 2) observas que 18 de 20 personas completaron un diario de estudio (datos ficticios). ¿Cuál es la posterior y su media, sabiendo que la de una Beta(a, b) es a/(a + b)? ¿Por qué no es 90%?

<details><summary>Solución</summary>

Posterior Beta(20, 4), de media 20/24 ≈ 83%. No es 90% porque la previa aporta dos éxitos y dos fracasos, que tiran hacia el 50%. Con 180 de 200, la media sería 182/204 ≈ 89%.

</details>

**Intermedio.** Un capítulo ficticio dice: «El intervalo de confianza del 95% fue de 0,3 a 4,1, por lo que hay 95% de probabilidad de que el efecto esté ahí. Usamos una previa no informativa, así que el resultado es objetivo». Señala los problemas.

<details><summary>Solución</summary>

Primero, le da a un intervalo de confianza la lectura de uno de credibilidad; si quiere esa frase, debe calcular una posterior y decir con qué modelo y qué previa. Segundo, «no informativa» no equivale a «objetiva»: la escala, el modelo y la familia siguen siendo decisiones. Falta, además, mostrar el resultado con otras previas.

</details>

**Avanzado.** En este script **no hay ningún efecto**: ambas tasas son 55%. Se simulan 2.000 estudios y se declara éxito si P(diferencia > 0) supera 0,95, de dos maneras: mirando una sola vez con 400 por grupo, o mirando cada 40 personas y parando apenas se cruza. Predice ambos porcentajes. Tarda un par de minutos.

```python
import numpy as np
rng = np.random.default_rng(31077)
una = varias = 0
for _ in range(2000):
    a = rng.random(400) < 0.55
    b = rng.random(400) < 0.55
    probs = []
    for n in range(40, 401, 40):
        p0 = rng.beta(1 + a[:n].sum(), 1 + n - a[:n].sum(), 4000)
        p1 = rng.beta(1 + b[:n].sum(), 1 + n - b[:n].sum(), 4000)
        probs.append((p1 > p0).mean())
    una += probs[-1] > 0.95
    varias += max(probs) > 0.95
print(f"una mirada al final: {una / 2000:.1%}")
print(f"diez miradas, parando en la primera: {varias / 2000:.1%}")
```

<details><summary>Solución</summary>

Imprime:

```text
una mirada al final: 4.5%
diez miradas, parando en la primera: 17.2%
```

Con diez oportunidades de parar, el efecto inexistente se declara más del triple de veces. Cada posterior está bien calculada; lo que se deterioró es la tasa de falsas alarmas de la **regla de decisión**. Por eso la regla de término se declara antes y sus propiedades se estudian por simulación, como acabas de hacer.

</details>

## Errores frecuentes

1. **Elegir la previa después de ver el resultado.** Usa los datos dos veces.
2. **Informar una sola previa.** Quien lee no sabe cuánto de la conclusión pusiste tú.
3. **Responder solo si el efecto es positivo.** La decisión suele depender de si es lo bastante grande.
4. **Leer un MCMC sin revisar la convergencia.** Los números aparecen aunque el muestreo haya fallado.

## Prueba de autonomía
Un tesista ficticio probó un instructivo nuevo de laboratorio: 11 de 12 estudiantes terminaron la práctica sin ayuda. Con previa plana informa «mediana posterior de 90% y probabilidad mayor que 0,99 de que la tasa supere el 50%, por lo que el instructivo nuevo es superior al antiguo». No hubo grupo con el instructivo antiguo. Sin IA, escribe qué se sostiene, qué no, qué previa alternativa probarías y qué dato o diseño falta.

## Producto evaluable
Informe de dos páginas de un análisis bayesiano con datos sintéticos: pregunta, umbral de decisión, tres previas justificadas, script con semilla, posterior con intervalo y párrafo de sensibilidad.

## Verificación
- ¿Las previas se fijaron antes de ver el resultado?
- ¿Cada probabilidad va con la condición «dados este modelo y esta previa»?
- ¿Puedes hacer a mano la tabla de dos tasas, sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Usa la guía de Kruschke (2021) como lista de cotejo de tu producto. Registra autor, fecha, DOI, sección y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Previa | No se declara | Números y justificación | Chequeo predictivo previo |
| Posterior | Solo un punto | Intervalo de credibilidad | Probabilidad de superar un umbral fijado antes |
| Sensibilidad | Ausente | Tres previas | Discute cuándo cambia la decisión |
| Interpretación | Confunde confianza y credibilidad | Las distingue | Separa «es positivo» de «es suficiente» |
| Reproducibilidad | Cifras sin origen | Script con semilla | Regla de término declarada |

## Fuentes de apoyo

- Van de Schoot, R., Depaoli, S., King, R., Kramer, B., Märtens, K., Tadesse, M. G., Vannucci, M., Gelman, A., Veen, D., Willemsen, J. y Yau, C. (2021). *Bayesian statistics and modelling*. Nature Reviews Methods Primers, 1(1). [https://doi.org/10.1038/s43586-020-00001-2](https://doi.org/10.1038/s43586-020-00001-2) — Introducción general, de la previa a la revisión del modelo.
- Kruschke, J. K. (2021). *Bayesian analysis reporting guidelines*. Nature Human Behaviour, 5(10). [https://doi.org/10.1038/s41562-021-01177-7](https://doi.org/10.1038/s41562-021-01177-7) — Qué informar; úsala como lista de cotejo para tu capítulo de resultados.
- Gabry, J., Simpson, D., Vehtari, A., Betancourt, M. y Gelman, A. (2019). *Visualization in Bayesian workflow*. Journal of the Royal Statistical Society: Series A, 182(2). [https://doi.org/10.1111/rssa.12378](https://doi.org/10.1111/rssa.12378) — El análisis bayesiano como proceso iterativo de construir, evaluar y ampliar modelos, apoyado en gráficos.
- Morey, R. D., Hoekstra, R., Rouder, J. N., Lee, M. D. y Wagenmakers, E.-J. (2016). *The fallacy of placing confidence in confidence intervals*. Psychonomic Bulletin & Review, 23(1). [https://doi.org/10.3758/s13423-015-0947-8](https://doi.org/10.3758/s13423-015-0947-8) — Por qué un intervalo de confianza no admite la lectura probabilística habitual.

## Para seguir

- [B07C07 — Estadística inferencial](../07-laboratorios/B07C07-estadistica-inferencial.md): el enfoque clásico.
- [B31C03 — Modelos multinivel](B31C03-modelos-multinivel.md): donde lo bayesiano se vuelve especialmente útil.
- [Solución orientativa de esta clase](../../solutions/B31C07.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 7 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C06 · Series de tiempo](B31C06-series-de-tiempo.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C08 · Machine learning como método de investigación →](B31C08-machine-learning-como-metodo.md) |
<!-- /nav -->
