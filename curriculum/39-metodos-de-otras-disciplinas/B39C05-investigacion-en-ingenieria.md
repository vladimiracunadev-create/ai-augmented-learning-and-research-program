<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B39C04 · Ciencia del diseño](B39C04-ciencia-del-diseno.md) | [Bloque 39](README.md) · [Índice](../INDEX.md) | [B39C06 · Investigación en salud →](B39C06-investigacion-en-salud.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B39C05 — Investigación en ingeniería

Bloque: Métodos de otras disciplinas · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Planificar un ensayo o un benchmark e informar su resultado con condiciones, incertidumbre y límites suficientes para que otra persona pueda juzgarlo.

## Concepto y glosario
Investigar en ingeniería es averiguar cómo se comporta un material, un dispositivo o un programa, con mediciones que otra persona podría rehacer. El resultado típico no es «funciona», sino «rinde tanto, medido así, en estas condiciones, con esta incertidumbre».

Seis términos:

- **Ensayo:** procedimiento definido para someter algo a una condición y observar su respuesta (romper una probeta, calentar un motor).
- **Mensurando:** la magnitud concreta que quieres medir, con las condiciones que la definen.
- **Calibración:** comparación de un instrumento con un patrón de referencia, que dice cuánto se desvían sus lecturas y con qué incertidumbre.
- **Incertidumbre de medición:** parámetro que caracteriza la dispersión de los valores que razonablemente podrían atribuirse al mensurando.
- **Norma técnica:** documento acordado que fija cómo se ensaya, se mide o se especifica algo.
- **Benchmark:** prueba estandarizada o declarada para comparar el desempeño de sistemas sobre un mismo conjunto de tareas.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Cronometra diez veces cuánto tarda tu computador en comprimir la misma carpeta. Predice antes cuánto variarán los tiempos y después marca qué fuentes de variación controlaste, cuáles registraste y cuáles ignoraste.

Documenta insumos, decisiones, método, resultados y una limitación. Los ensayos con presión, corriente, calor o químicos se hacen en laboratorio y con supervisión. Cuando uses una IA, recalcula sus números y registra el aporte humano.

![Presupuesto de incertidumbre de un ensayo de compresión ficticio: la fuerza de la prensa aporta 95,1 por ciento de la varianza y el diámetro 4,9 por ciento; el resultado se informa como 29,98 MPa con incertidumbre expandida de 0,31 MPa](../../assets/diagramas/clases/B39C05.svg)

## Caso de apertura

Rodrigo hace su memoria de ingeniería civil sobre hormigón con vidrio reciclado. Rompe un cilindro del hormigón habitual y otro con vidrio. La pantalla de la prensa le da, después de dividir por el área, 29,98 MPa y 30,21 MPa (un megapascal, MPa, es una unidad de presión o tensión: un newton por milímetro cuadrado). Escribe en el resumen: «La incorporación de vidrio aumenta la resistencia a compresión» (persona, ensayo y cifras ficticios).

El encargado del laboratorio le hace dos preguntas. «¿Cuándo calibraron esa prensa y con qué incertidumbre?». Y: «Si rompes mañana otro cilindro del hormigón habitual, ¿cuánto esperas que dé?». La diferencia que Rodrigo celebra es de 0,23 MPa. Más adelante verás que la incertidumbre expandida de una sola de esas mediciones es de 0,31 MPa, y eso sin contar que dos cilindros de la misma mezcla nunca son iguales.

> 💡 **Ejemplo breve.** Si la pesa de tu baño marca 70,2 kg hoy y 70,0 mañana, no escribirías «bajé 200 gramos». Sabes, sin llamarlo así, que la diferencia es menor que la incertidumbre del instrumento.

## Conceptos clave en detalle

**Mensurando.** *Definición operacional:* magnitud, objeto y condiciones en una frase: «resistencia a compresión a los 28 días, en cilindros de 150 mm de diámetro». *Contraejemplo:* «medí la calidad del hormigón».

**Evaluación de tipo A y de tipo B.** La *Guía para la expresión de la incertidumbre de medida*, o GUM (JCGM, 2008), llama **tipo A** a evaluar la incertidumbre por análisis estadístico de series de observaciones y **tipo B** a evaluarla por otros medios: certificados, especificaciones, resolución. *Contraejemplo:* creer que tipo B significa inventado; la clasificación es del método de evaluación.

**Incertidumbre combinada y expandida.** La combinada reúne los componentes en una desviación estándar del resultado; la expandida la multiplica por un **factor de cobertura** k, que según la GUM suele estar entre 2 y 3. *Contraejemplo:* escribir «± 0,31 MPa» sin decir si es estándar o expandida.

**Repetición y réplica.** Volver a medir el mismo objeto informa sobre tu sistema de medición; fabricar y medir objetos nuevos informa sobre el material. *Contraejemplo:* medir veinte veces un cilindro y decir que tienes n = 20 para hablar de una mezcla.

## Desarrollo

### Antes del ensayo: la norma

Si existe un método normalizado, úsalo: la resistencia depende de la forma de la probeta, de su edad, de la velocidad de carga. En Chile, el [Instituto Nacional de Normalización (INN)](https://www.inn.cl) estudia las Normas Chilenas (NCh) y mantiene un directorio de organismos acreditados. Averigua qué norma aplica, léela y cítala con número y año; que una IA diga «según la NCh tal» no prueba que diga eso. Si te apartas de ella, declara qué cambiaste.

### El plan del ensayo

Escrito antes de encender nada, en una página:

| Elemento | Pregunta | En la memoria de Rodrigo |
|---|---|---|
| Mensurando | ¿Qué magnitud, en qué condiciones? | Resistencia a compresión a 28 días |
| Factor | ¿Qué varías? | Porcentaje de vidrio: 0% y 10% |
| Controles | ¿Qué mantienes fijo? | Cemento, razón agua/cemento, curado |
| Unidad independiente | ¿Qué cuenta como n? | La amasada, es decir, cada preparación separada |
| Orden | ¿Qué podría confundirse con el factor? | Se aleatoriza el orden de rotura y se alternan días |
| Criterio | ¿Qué diferencia importaría? | 2 MPa, fijada antes |
| Exclusiones | ¿Qué invalida un dato? | Probeta con defecto visible registrado antes de romperla |

La fila que más se olvida es la de la unidad independiente. Seis cilindros de una misma amasada comparten todos los accidentes de esa amasada. Si el factor se aplica por amasada, para comparar mezclas necesitas varias amasadas de cada una ([B31C03](../31-estadistica-aplicada/B31C03-modelos-multinivel.md)).

### El presupuesto de incertidumbre

Es una tabla con cada fuente relevante de incertidumbre, cómo la evaluaste y cuánto aporta. Se arma en cinco pasos:

1. **Escribe la ecuación de medición.** Para compresión: σ = 4F / (π d²), con F la carga máxima y d el diámetro.
2. **Lista las fuentes.** Fuerza indicada por la prensa; diámetro (repetición de lecturas y resolución del pie de metro).
3. **Lleva cada una a incertidumbre estándar.** De un certificado que declara incertidumbre expandida con k = 2, divides por 2. De una serie de n lecturas, usas s/√n para la media. De un intervalo de semiancho a en el que todos los valores se suponen igual de probables (distribución rectangular), usas a/√3.
4. **Propágalas.** Si las entradas son independientes y la fórmula es un producto de potencias, las incertidumbres relativas se suman en cuadratura, cada una multiplicada por su exponente. Como d está al cuadrado, su incertidumbre relativa pesa el doble.
5. **Mira quién domina.** Ahí conviene gastar tiempo y dinero. Comprar un pie de metro diez veces mejor no sirve de nada si el 95% viene de la prensa.

El presupuesto habla de **esta medición**. No incluye la variación entre probetas, amasadas, operadores o laboratorios, salvo que la incorpores expresamente: puedes medir muy bien un objeto y no saber nada del material.

### El benchmark honesto

En software, control, redes o modelos, el ensayo suele ser un benchmark, y las trampas cambian de forma. Hoefler y Belli (2015) revisaron una muestra estratificada de 120 artículos de tres conferencias importantes de computación paralela y encontraron prácticas de informe deficientes; por ejemplo, a menudo no quedaba claro si las mejoras informadas eran deterministas o fruto del azar.

Una trampa que se puede ver con cuatro números. Dos programas, dos tareas, tiempos en segundos (ficticios):

| | Tarea 1 | Tarea 2 |
|---|---:|---:|
| Programa A | 10 | 100 |
| Programa B | 20 | 50 |

Si normalizas por A, B tarda 2,0 y 0,5 veces: promedio aritmético **1,25**, «B es 25% más lento». Si normalizas por B, A tarda 0,5 y 2,0 veces: promedio aritmético **1,25**, «A es 25% más lento». Los mismos datos coronan a cualquiera según la referencia. Fleming y Wallace (1986) muestran este problema y recomiendan la **media geométrica** para resumir resultados normalizados: aquí, √(2,0 × 0,5) = 1,0 en ambos sentidos. Aun así, publica siempre los tiempos por tarea: ningún resumen te dice que A es mejor si tu trabajo se parece a la tarea 1.

Lista mínima para un benchmark que se deje creer:

- Hardware, versiones, parámetros y datos de entrada declarados.
- Varias ejecuciones, con dispersión y no solo la mejor.
- La línea base ajustada con el mismo esfuerzo que tu propuesta.
- Las tareas elegidas antes de ver los resultados, incluidas aquellas donde pierdes.
- Código y datos disponibles cuando se pueda ([B11C02](../11-publicacion-cientifica/B11C02-replicacion-y-artefactos-abiertos.md)).

## Ejemplo trabajado paso a paso

Calculemos la incertidumbre del primer cilindro de Rodrigo. Todos los datos son **ficticios**.

1. **Reunir las entradas.** Carga máxima: 530.000 N. El certificado de la prensa declara una incertidumbre expandida de 1,0% con k = 2. Seis lecturas de diámetro en distintas posiciones. Pie de metro con paso de 0,02 mm, es decir, semiancho de 0,01 mm.
2. **Predecir.** Antes de calcular, anota quién crees que domina: ¿la prensa o el diámetro?
3. **Ejecutar.** Guarda esto como `incertidumbre.py`. Solo usa la biblioteca estándar; se ejecutó con Python 3.13 y debería correr igual desde 3.11.

   ```python
   import math
   import statistics as st

   # Ensayo ficticio: un cilindro de hormigón comprimido hasta romper
   F = 530_000.0            # N, carga máxima leída en la prensa
   U_F = 0.010 * F          # N, incertidumbre expandida del certificado, con k = 2
   diametros = [150.12, 149.86, 150.31, 149.94, 150.22, 149.79]  # mm, seis lecturas
   resolucion = 0.02        # mm, paso del pie de metro digital

   d = st.mean(diametros)
   u_rep = st.stdev(diametros) / math.sqrt(len(diametros))   # tipo A
   u_res = (resolucion / 2) / math.sqrt(3)                   # tipo B, rectangular
   u_d = math.hypot(u_rep, u_res)
   u_F = U_F / 2                                             # tipo B, certificado

   sigma = 4 * F / (math.pi * d**2)                          # N/mm2 = MPa
   # sigma depende de F (exponente 1) y de d (exponente -2)
   rel_F, rel_d = u_F / F, 2 * u_d / d
   rel_c = math.hypot(rel_F, rel_d)
   u_c = sigma * rel_c

   print(f"diámetro: {d:.3f} mm")
   print(f"u(d): repetición {u_rep:.4f}  resolución {u_res:.4f}  combinada {u_d:.4f} mm")
   print(f"resistencia: {sigma:.2f} MPa")
   print(f"aporte de la fuerza:   {100 * rel_F**2 / rel_c**2:5.1f} % de la varianza")
   print(f"aporte del diámetro:   {100 * rel_d**2 / rel_c**2:5.1f} % de la varianza")
   print(f"incertidumbre estándar combinada: {u_c:.3f} MPa")
   print(f"incertidumbre expandida (k = 2):  {2 * u_c:.2f} MPa")
   ```

4. **Leer la salida.** `python3 incertidumbre.py` imprimió:

   ```text
   diámetro: 150.040 mm
   u(d): repetición 0.0850  resolución 0.0058  combinada 0.0852 mm
   resistencia: 29.98 MPa
   aporte de la fuerza:    95.1 % de la varianza
   aporte del diámetro:     4.9 % de la varianza
   incertidumbre estándar combinada: 0.154 MPa
   incertidumbre expandida (k = 2):  0.31 MPa
   ```

5. **Interpretar el presupuesto.** Domina la prensa. Dentro del diámetro domina la repetición (la probeta no es un cilindro perfecto) y la resolución es irrelevante.
6. **Declarar los supuestos.** Entradas independientes; sin corrección por excentricidad de la carga, velocidad, humedad ni geometría de los extremos. Si alguno importa, falta en la tabla.
7. **Redactar el resultado.** «Resistencia a compresión del cilindro 1: 29,98 MPa, U = 0,31 MPa (k = 2), considerando la calibración de la prensa y la medición del diámetro; no incluye variabilidad entre probetas ni entre amasadas».
8. **Volver a la afirmación.** «El vidrio aumenta la resistencia» no se sostiene: hay una probeta por mezcla y la diferencia, 0,23 MPa, es menor que la incertidumbre expandida de una sola medición.
9. **Rediseñar.** Cinco amasadas por mezcla, tres cilindros por amasada, orden de rotura aleatorizado y comparación sobre los promedios por amasada, frente a los 2 MPa fijados como diferencia relevante.

## Qué sostiene la evidencia y qué no

Las definiciones y la regla para la distribución rectangular son de la GUM. La media geométrica de Fleming y Wallace (1986) vale para resumir **razones normalizadas**, no cualquier dato. El diagnóstico de Hoefler y Belli se refiere a la muestra y al campo que estudiaron. Esta clase usa propagación simple, insuficiente con entradas correlacionadas o modelos muy no lineales. El hormigón de Rodrigo es inventado y nada aquí sirve para diseñar una estructura.

## Ejercicios graduados

**Básico.** Un informe ficticio dice: «El sensor nuevo es más preciso: midió 21,437 °C». ¿Qué falta para poder evaluar la frase?

<details><summary>Solución</summary>

Casi todo: la incertidumbre, la referencia contra la que se comparó, cuántas lecturas hubo, el estado de calibración y las condiciones. Tres decimales en la pantalla indican resolución, y resolución no es exactitud: un sensor puede mostrar milésimas y estar desviado dos grados.

</details>

**Intermedio.** En el script, supón que consigues un pie de metro con paso de 0,002 mm y luego, por separado, que calibras la prensa con incertidumbre expandida de 0,5% (k = 2). Predice cuál cambio reduce más la incertidumbre combinada y verifícalo.

<details><summary>Solución</summary>

El pie de metro no mueve el resultado de forma apreciable: la resolución ya era una parte mínima de u(d), que a su vez aportaba 4,9% de la varianza. Bajar la incertidumbre de la prensa a la mitad reduce a la cuarta parte el componente dominante en varianza, y la incertidumbre combinada cae de 0,154 a cerca de 0,08 MPa. Cámbialo en el script (`U_F = 0.005 * F`) para ver la cifra exacta.

</details>

**Avanzado.** Una tesista ficticia compara su algoritmo de rutas con uno publicado. Informa: «30% más rápido», calculado como promedio aritmético de razones de tiempo en 8 mapas, tomando la mejor de 10 ejecuciones de su algoritmo y la primera ejecución del otro, con los parámetros por defecto de este. Haz la revisión.

<details><summary>Solución</summary>

Cuatro problemas. Compara la mejor ejecución propia con una cualquiera ajena: el procedimiento favorece a su algoritmo aunque fueran idénticos. La línea base no fue ajustada con el mismo esfuerzo. El promedio aritmético de razones depende de la referencia; corresponde media geométrica, con los tiempos por mapa a la vista. Y falta dispersión y el criterio con que se eligieron los 8 mapas. La corrección es repetir ambos con el mismo protocolo, informar mediana y dispersión por mapa y mostrar dónde pierde.

</details>

## Errores frecuentes

1. **Informar un número sin incertidumbre.** Sin ella, nadie puede decidir si dos resultados difieren.
2. **Confundir repeticiones con réplicas.** Medir mucho el mismo objeto no te enseña cuánto varían los objetos.
3. **Elegir la norma, el umbral o las tareas después de ver los datos.** Es la versión de laboratorio de disparar y luego dibujar el blanco.
4. **Publicar la mejor corrida.** El máximo de varias ejecuciones mide también la suerte, y crece con el número de intentos.

## Prueba de autonomía
Una estudiante ficticia de ingeniería eléctrica mide la eficiencia de dos cargadores de baterías, una vez cada uno, con un multímetro prestado, y obtiene 87,4% y 88,1%. Concluye que el segundo es mejor. Sin IA, escribe: el mensurando bien definido, tres fuentes de incertidumbre con su tipo (A o B), cuál es la unidad independiente, qué plan de ensayo propondrías y cómo redactarías hoy el resultado con lo que ella tiene.

## Producto evaluable
Ficha de ensayo o de benchmark de dos páginas, sobre datos propios o sintéticos: mensurando, plan previo, presupuesto de incertidumbre o protocolo de ejecuciones, resultado informado completo y lista de lo que ese resultado no incluye.

## Verificación
- ¿El producto cumple el objetivo «informar un resultado con condiciones, incertidumbre y límites suficientes para que otra persona pueda juzgarlo»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Abre la GUM en el sitio del BIPM y lee las definiciones de la sección 2 y el apartado 7.2 sobre cómo informar resultados. Luego toma un artículo experimental de tu especialidad y audita un solo resultado numérico: qué declara y qué falta. Si estás en ruta avanzada, pide a otra persona que reproduzca tu medición con tu ficha y sin hablar contigo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Mensurando | Un adjetivo | Magnitud con condiciones | Vinculado a una norma leída y citada |
| Diseño | Un ejemplar por condición | Unidades independientes identificadas | Orden aleatorizado y diferencia relevante fijada antes |
| Incertidumbre | Ausente | Presupuesto con tipos A y B | Identifica el componente dominante y lo que quedó fuera |
| Comparación | La mejor corrida | Mismo protocolo para todos | Resultados por tarea, dispersión y casos adversos |
| Informe | Decimales de pantalla | Valor, unidad, U y k | Otra persona puede rehacer el cálculo |

## Fuentes de apoyo

- Joint Committee for Guides in Metrology (2008). *JCGM 100:2008. Evaluation of measurement data — Guide to the expression of uncertainty in measurement*. BIPM. [Texto en el BIPM](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf) — Definiciones en 2.2 y 2.3; distribución rectangular en 4.3.7; cómo informar en 7.2.
- Fleming, P. J. y Wallace, J. J. (1986). *How not to lie with statistics: the correct way to summarize benchmark results*. Communications of the ACM, 29(3), 218-221. [https://doi.org/10.1145/5666.5673](https://doi.org/10.1145/5666.5673) — Por qué media geométrica para resultados normalizados.
- Hoefler, T. y Belli, R. (2015). *Scientific benchmarking of parallel computing systems*. Proceedings of the International Conference for High Performance Computing, Networking, Storage and Analysis (SC15). [https://doi.org/10.1145/2807591.2807644](https://doi.org/10.1145/2807591.2807644) — Cómo medir e informar desempeño computacional.
- Instituto Nacional de Normalización (s. f.). *Sitio oficial del INN*. [https://www.inn.cl](https://www.inn.cl) — Normas Chilenas y directorio de organismos acreditados.

## Para seguir

- [B39C04 — Ciencia del diseño](B39C04-ciencia-del-diseno.md): cuando, además de medir, construyes la solución.
- [B07C02 — Estadística descriptiva e incertidumbre](../07-laboratorios/B07C02-estadistica-descriptiva-e-incertidumbre.md): dispersión, desviación estándar y error estándar.
- [B07C01 — Entorno reproducible](../07-laboratorios/B07C01-entorno-reproducible.md): que tu benchmark corra igual en otra máquina.
- [Solución orientativa de esta clase](../../solutions/B39C05.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B39C04 · Ciencia del diseño](B39C04-ciencia-del-diseno.md) | [Bloque 39](README.md) · [Índice](../INDEX.md) | [B39C06 · Investigación en salud →](B39C06-investigacion-en-salud.md) |
<!-- /nav -->
