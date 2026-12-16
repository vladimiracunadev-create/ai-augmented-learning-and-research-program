<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C05 · Cuasiexperimentos](B31C05-cuasiexperimentos.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C07 · Estadística bayesiana →](B31C07-estadistica-bayesiana.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B31C06 — Series de tiempo

Bloque: Estadística aplicada · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Analizar datos ordenados en el tiempo sin confundir tendencia con relación, y evaluar un pronóstico sin mirar el futuro.

## Concepto y glosario
Una serie de tiempo es una sucesión de mediciones de lo mismo hechas en momentos ordenados: matrícula por año, consultas por semana, préstamos por mes. Lo que la distingue de una planilla cualquiera es que **el orden contiene información** y que cada valor suele parecerse a los anteriores, de modo que las filas no son independientes.

**En palabras sencillas:** si te digo cuánta gente fue hoy a la biblioteca, ya sabes bastante sobre cuánta irá mañana. Eso es útil para pronosticar y peligroso para casi todas las fórmulas que suponen observaciones sueltas.

## Laboratorio guiado
Antes de ejecutar el script, apuesta: de 1.000 pares de series generadas sin ninguna relación entre sí, ¿en cuántos la correlación superará 0,5? Escribe tu número, ejecuta y compara. Después cambia el largo de las series de 120 a 40 y a 400.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Caso de apertura

Matías escribe su tesis de bibliotecología (caso ficticio). Tiene diez años de préstamos mensuales y un hallazgo que lo entusiasma: se correlacionan con los suscriptores a una plataforma de video, con r = 0,8. Además le pidieron un pronóstico, y una IA le entregó un modelo con «muy buen ajuste», evaluado separando al azar el 20% de los meses.

En el seminario, una compañera le hace dos preguntas: «¿Hay algo que haya subido en estos diez años y que *no* se correlacione con tus préstamos?» y «Cuando tu modelo predijo marzo de 2021, ¿ya había visto abril de 2021?».

> 💡 **Ejemplo breve.** La estatura de un niño y el precio del pan suben los dos durante diez años. Su correlación es altísima y no tienen nada que ver: lo único que comparten es que el tiempo pasó.

![Arriba, dos paseos aleatorios independientes que parecen moverse juntos. Abajo, una serie mensual con estacionalidad, dividida en un tramo de entrenamiento y uno posterior de evaluación](../../assets/diagramas/clases/B31C06.svg)

## Conceptos clave en detalle

**Tendencia.** Movimiento de largo plazo del nivel de la serie. *Definición operacional:* la graficas completa y dices cuánto cambia por año, en sus unidades. *Contraejemplo:* llamar tendencia a la subida de marzo a mayo en una biblioteca universitaria; eso se repite cada año.

**Estacionalidad.** Patrón que se repite con periodo fijo: 12 meses, 7 días. *Definición operacional:* declaras el periodo y comparas cada mes con el mismo mes de otros años. *Contraejemplo:* una crisis económica cada tanto es un ciclo de largo variable.

**Autocorrelación.** Correlación de la serie consigo misma desplazada. El desplazamiento se llama **rezago**: 1 compara con el mes anterior; 12, con el mismo mes del año pasado. *Definición operacional:* informas los rezagos que tienen sentido para tu periodo. *Contraejemplo:* concluir que no hay memoria mirando solo el rezago 6.

**Estacionariedad.** Propiedad de una serie cuyas características estadísticas no dependen de cuándo la observas. Con tendencia o estacionalidad, no la hay. **Diferenciar**, es decir reemplazar cada valor por su cambio respecto del anterior, suele acercarla. *Definición operacional:* miras el gráfico y la autocorrelación antes y después. *Contraejemplo:* «fluctúa mucho, así que no es estacionaria»; el ruido puro fluctúa mucho y sí lo es.

**Fuga temporal.** Usar, para predecir un momento, información que solo existió después. *Definición operacional:* por cada dato que entra a la predicción, preguntas en qué fecha estuvo disponible. *Contraejemplo:* rellenar un mes faltante con el promedio del anterior y el siguiente, y luego «predecirlo».

## Desarrollo

### Primero, el gráfico

Antes de modelar, dibuja la serie entera. Verás cosas que ningún coeficiente te dirá: un salto el mes en que cambió el sistema de registro, seis meses en cero por una remodelación. Averigua la causa de cada rareza y comprueba que no falten periodos: una fila ausente no es un cero (ver [B31C04](B31C04-datos-faltantes.md)).

Después piensa la serie como tres piezas: tendencia (¿están subiendo los préstamos?), estacionalidad (¿cuánta gente necesito en octubre?) y un resto (¿pasó algo anormal en mayo?). Cada pregunta mira una pieza distinta.

### Correlación espuria entre series

Toma una serie en la que cada mes es el anterior más un número aleatorio: un **paseo aleatorio**. Genera dos de forma independiente y correlaciónalas. En la simulación de esta clase, cerca de cuatro de cada diez pares superan 0,5 en valor absoluto sin tener nada que ver. Dos series con mucha memoria pasan largos tramos subiendo o bajando, y basta que esos tramos coincidan. El problema es clásico: Granger y Newbold le dedicaron en 1974 *Spurious regressions in econometrics*.

Qué hacer: mira si hay tendencia antes de correlacionar; pregunta si la relación sobrevive en los **cambios** o sin la tendencia; ten una razón anterior a los datos para esperarla. Y aun así no la llames causa: para eso hace falta un diseño, como los de [B31C05](B31C05-cuasiexperimentos.md).

### Los residuos también tienen memoria

Lo que sobra después de ajustar una regresión (los **residuos**) puede seguir autocorrelacionado. Los errores estándar corrientes suponen residuos independientes; con autocorrelación positiva suelen salir demasiado pequeños y los valores p, demasiado optimistas. Si es alta, necesitas errores que la contemplen o un modelo que la incluya, como los de la familia ARIMA.

### Evaluar un pronóstico

La regla: **los datos de evaluación son posteriores a los de entrenamiento**. Si separas meses al azar, el modelo conoce febrero y abril cuando le preguntas por marzo.

| Cómo separas | Qué simula |
|---|---|
| 20% de meses al azar | Rellenar huecos en un pasado ya conocido |
| Los últimos 24 meses | Pronosticar dos años desde hoy, una vez |
| Origen móvil: entrenar hasta t, predecir t+1, avanzar | Usar el modelo mes tras mes |

Y se compara con **métodos ingenuos**: el *promedio histórico*; el *ingenuo*, que repite el último mes; y el *ingenuo estacional*, que repite ese mes del año pasado. Si tu modelo no le gana al ingenuo estacional, ese es el resultado de tu capítulo. El **error absoluto medio** (EAM) es el promedio de cuánto te equivocaste, sin signo, en unidades de la serie.

### Cuando hubo una intervención

Si algo cambió en una fecha conocida y tienes muchos periodos antes y después, existe la **serie de tiempo interrumpida**: modela la trayectoria previa y pregunta si después cambió el nivel o la pendiente. Lopez Bernal, Cummins y Gasparrini (2017) tienen un tutorial, e insisten en proponer de antemano qué forma debería tener el impacto, un paso que se suele omitir.

## Ejemplo trabajado paso a paso

Reproduciremos los problemas de Matías con datos sintéticos.

1. **Escribir las preguntas.** ¿Cuán fácil es obtener |r| > 0,5 sin relación alguna? ¿Qué método pronostica mejor los últimos 24 meses de 120? ¿Cuánto cambia la nota de un método si barajo los meses?
2. **Predecir.** Ordena los cuatro métodos de mejor a peor antes de ejecutar.
3. **Ejecutar.** Guarda esto como `series.py` y córrelo con `uv run --no-project --with numpy==2.2.6 python series.py` (o instala antes con `pip install numpy==2.2.6`).

   ```python
   import numpy as np

   rng = np.random.default_rng(3106)

   # Parte 1. Dos series independientes por construcción, 1.000 veces
   niveles, cambios = [], []
   for _ in range(1000):
       a, b = rng.normal(size=(2, 120)).cumsum(axis=1)
       niveles.append(abs(np.corrcoef(a, b)[0, 1]))
       cambios.append(abs(np.corrcoef(np.diff(a), np.diff(b))[0, 1]))
   print(f"|r| > 0,5 en niveles:     {np.mean(np.array(niveles) > 0.5):6.1%}")
   print(f"|r| > 0,5 en diferencias: {np.mean(np.array(cambios) > 0.5):6.1%}")

   # Parte 2. Préstamos mensuales de una biblioteca ficticia, 10 años
   n, m, corte = 120, 12, 96
   t = np.arange(n)
   ruido = np.zeros(n)
   for i in range(1, n):
       ruido[i] = 0.6 * ruido[i - 1] + rng.normal(0, 25)
   estacion = np.array([-260, -300, 80, 160, 190, 120, -120, 60, 130, 170, 90, -320])
   y = 900 + 2.5 * t + estacion[t % m] + ruido


   def acf(x, k):
       x = x - x.mean()
       return (x[:-k] * x[k:]).sum() / (x * x).sum()


   def regresion(hasta, futuro):
       def X(s):
           return np.column_stack([s, np.eye(m)[s % m]])
       coef, *_ = np.linalg.lstsq(X(t[:hasta]), y[:hasta], rcond=None)
       return X(futuro) @ coef


   ent = y[:corte]
   print(f"\nautocorrelación, rezago 1:  {acf(ent, 1):5.2f}")
   print(f"autocorrelación, rezago 6:  {acf(ent, 6):5.2f}")
   print(f"autocorrelación, rezago 12: {acf(ent, 12):5.2f}")
   res = ent - regresion(corte, t[:corte])
   print(f"residuos (tendencia + mes), rezago 1: {acf(res, 1):5.2f}")

   futuro = t[corte:]
   pron = {
       "promedio histórico": np.full(n - corte, ent.mean()),
       "ingenuo": np.full(n - corte, ent[-1]),
       "ingenuo estacional": np.tile(ent[-m:], 2),
       "tendencia + mes": regresion(corte, futuro),
   }
   print(f"\nentrena con {corte} meses, evalúa en los {n - corte} siguientes")
   for nombre, p in pron.items():
       print(f"{nombre:19s} EAM = {np.abs(y[corte:] - p).mean():6.1f}")

   # Parte 3. El error que no se puede cometer: barajar antes de separar
   idx = rng.permutation(n)
   tr, te = idx[:corte], idx[corte:]
   vecino = np.array([y[tr[np.abs(tr - j).argmin()]] for j in te])
   vecino_honesto = np.full(n - corte, y[corte - 1])
   print(f"\n«copiar el mes conocido más cercano», meses barajados: EAM = {np.abs(y[te] - vecino).mean():6.1f}")
   print(f"la misma regla, respetando el orden:                   EAM = {np.abs(y[corte:] - vecino_honesto).mean():6.1f}")
   ```

4. **Leer la salida.**

   ```text
   |r| > 0,5 en niveles:      39.7%
   |r| > 0,5 en diferencias:   0.0%

   autocorrelación, rezago 1:   0.53
   autocorrelación, rezago 6:   0.24
   autocorrelación, rezago 12:  0.82
   residuos (tendencia + mes), rezago 1:  0.48

   entrena con 96 meses, evalúa en los 24 siguientes
   promedio histórico  EAM =  224.3
   ingenuo             EAM =  372.9
   ingenuo estacional  EAM =   44.7
   tendencia + mes     EAM =   18.2

   «copiar el mes conocido más cercano», meses barajados: EAM =  185.7
   la misma regla, respetando el orden:                   EAM =  372.9
   ```

5. **La correlación.** Cuatro de cada diez pares independientes dan |r| > 0,5; diferenciados, ninguno. El r = 0,8 de Matías no sostiene un capítulo.
6. **La estructura.** El rezago 12 es el más alto: estacionalidad anual. Y los residuos conservan 0,48, así que no informaremos valores p de esa regresión.
7. **El pronóstico.** El ingenuo estacional se equivoca en 45 préstamos al mes y la regresión en 18: el modelo aporta. Contra el ingenuo simple (373) casi cualquier cosa habría parecido excelente; elegir una línea base débil también infla un resultado.
8. **La fuga.** La misma regla tonta obtiene 186 con meses barajados y 373 respetando el orden. No mejoró la regla: se le permitió mirar el futuro.
9. **Redactar.** «En una serie sintética de 120 meses (semilla 3106), entrenando con los primeros 96 y evaluando en los 24 siguientes, una regresión con tendencia e indicadores de mes obtuvo un EAM de 18,2 préstamos, frente a 44,7 del ingenuo estacional. Se usó un único origen de pronóstico».

## Qué sostiene la evidencia y qué no

Es firme que la memoria de las series produce correlaciones altas sin relación y que un pronóstico se evalúa con datos posteriores. Qué modelo usar depende del caso. Nuestra serie fue construida con justo lo que la regresión supone; con datos reales, la ventaja puede ser menor o no existir.

## Ejercicios graduados

**Básico.** Consultas ficticias a un servicio de orientación: marzo de 2025, 430; febrero de 2026, 100, que es el último dato. Pronostica marzo de 2026 con el método ingenuo y con el ingenuo estacional. ¿Cuál usarías para asignar personal?

<details><summary>Solución</summary>

Ingenuo: 100. Ingenuo estacional: 430. Para asignar personal, el estacional: febrero es un mes bajo y marzo uno alto, y el ingenuo simple te dejaría con menos de la cuarta parte de la gente.

</details>

**Intermedio.** Un borrador ficticio predice la demanda diaria de un comedor con el promedio móvil centrado de 7 días y la temperatura registrada ese día, separa al azar 80/20 e informa un error del 3%. Encuentra tres problemas.

<details><summary>Solución</summary>

El promedio **centrado** incluye el propio día y los tres siguientes: contiene la respuesta y el futuro. La temperatura **registrada** no se conoce al pronosticar; habría que usar la predicción disponible la víspera. Y la separación al azar pone días vecinos en ambos lados. Además, falta una línea base, como «lo mismo que este día la semana pasada».

</details>

**Avanzado.** Estas dos series son ruido independiente más la misma tendencia suave. Predice la correlación en niveles y la correlación después de quitarle a cada una su recta de tendencia. Ejecuta y explica.

```python
import numpy as np
rng = np.random.default_rng(31066)
t = np.arange(120)
a = 0.05 * t + rng.normal(size=120)
b = 0.05 * t + rng.normal(size=120)
r = lambda u, v: np.corrcoef(u, v)[0, 1]
sin = lambda u: u - np.polyval(np.polyfit(t, u, 1), t)
print(f"r en niveles: {r(a, b):.2f}")
print(f"r sin la tendencia: {r(sin(a), sin(b)):.2f}")
```

<details><summary>Solución</summary>

Imprime:

```text
r en niveles: 0.78
r sin la tendencia: 0.10
```

En niveles domina la tendencia, que es la misma en ambas. Quitada la recta, queda ruido independiente y la correlación cae a un valor pequeño. El tiempo actuaba como confusor. Aquí bastó quitar una recta porque la tendencia era una recta; a un paseo aleatorio eso no lo arregla y lo indicado es diferenciar.

</details>

## Errores frecuentes

1. **Correlacionar niveles de dos series con tendencia.** Lo que mides puede ser solamente que ambas vivieron los mismos años.
2. **Separar entrenamiento y evaluación al azar.** El modelo recibe los meses vecinos del que debe predecir y el error sale mejor de lo que será.
3. **Informar el error sin línea base.** «Se equivoca en 18 préstamos» no dice nada hasta saber en cuánto se equivoca repetir el año pasado.
4. **Modelar sin haber graficado.** Un cambio en la forma de registrar puede convertirse en tu hallazgo principal.

## Prueba de autonomía
Un estudiante ficticio tiene 8 años de atenciones mensuales en urgencias pediátricas y de ventas mensuales de estufas en la misma ciudad. Encuentra r = 0,86 y propone concluir que las estufas enferman a los niños, y entregar un modelo de pronóstico validado con 20% de meses al azar. Sin IA, escribe qué explicación rival es la más evidente, qué dos análisis le pedirías, cómo evaluarías el pronóstico y contra qué lo compararías.

## Producto evaluable
Informe de dos páginas sobre una serie sintética o pública: gráfico crudo, pronóstico evaluado con datos posteriores, comparación con una línea base, script con semilla y una limitación.

## Verificación
- ¿Cada dato usado para predecir habría estado disponible en esa fecha?
- ¿El error se informa en unidades originales y junto a una línea base?
- ¿Puedes aplicar el método a otra serie sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Modifica `series.py` para evaluar con origen móvil y contrasta tu método con el capítulo 5 del manual de Hyndman y Athanasopoulos. Registra autor, fecha, DOI o enlace, sección y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Descripción | Modela sin graficar | Identifica tendencia y estacionalidad | Documenta rupturas y sus causas |
| Relaciones | Correlaciona niveles | Revisa cambios o quita la tendencia | Declara antes rezago y mecanismo |
| Evaluación | Separación al azar | Datos posteriores | Origen móvil |
| Línea base | Ausente | Ingenuo estacional u otra pertinente | Justifica por qué es exigente |
| Informe | Solo un ajuste | Error, fechas y método | Reproducible con semilla |

## Fuentes de apoyo

- Hyndman, R. J. y Athanasopoulos, G. (2021). *Forecasting: principles and practice* (3.ª ed.). OTexts. [https://otexts.com/fpp3/](https://otexts.com/fpp3/) — Manual abierto. Empieza por el capítulo 5 (métodos ingenuos y evaluación) y sigue con la sección de estacionariedad del 9.
- Granger, C. W. J. y Newbold, P. (1974). *Spurious regressions in econometrics*. Journal of Econometrics, 2(2). [https://doi.org/10.1016/0304-4076(74)90034-7](https://doi.org/10.1016/0304-4076%2874%2990034-7) — Artículo clásico sobre regresiones espurias entre series de tiempo.
- Lopez Bernal, J., Cummins, S. y Gasparrini, A. (2017). *Interrupted time series regression for the evaluation of public health interventions: a tutorial*. International Journal of Epidemiology. [https://doi.org/10.1093/ije/dyw098](https://doi.org/10.1093/ije/dyw098) — Para cuando tu pregunta es qué cambió después de una fecha conocida.

## Para seguir

- [B31C01 — Regresión lineal](B31C01-regresion-lineal.md): la herramienta de base.
- [B31C05 — Cuasiexperimentos](B31C05-cuasiexperimentos.md): el diseño necesario para decir «causa».
- [Solución orientativa de esta clase](../../solutions/B31C06.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C05 · Cuasiexperimentos](B31C05-cuasiexperimentos.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C07 · Estadística bayesiana →](B31C07-estadistica-bayesiana.md) |
<!-- /nav -->
