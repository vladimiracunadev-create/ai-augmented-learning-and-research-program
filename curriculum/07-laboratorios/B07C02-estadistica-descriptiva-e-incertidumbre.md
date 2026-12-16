<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C01 · Entorno reproducible](B07C01-entorno-reproducible.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B07C03 · Simulación y experimentos controlados →](B07C03-simulacion-y-experimentos-controlados.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B07C02 — Estadística descriptiva e incertidumbre

Bloque: Laboratorios · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Interpretar variabilidad sin exagerar.

## Concepto y glosario
La media es suma dividida por observaciones; una muestra variable exige presentar dispersión y tamaño.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Calcula media, desviación estándar muestral y n del CSV; grafica en una herramienta opcional.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Dos talleres ficticios con la misma media de 80 puntos y dispersión muy distinta, con sus notas individuales sobre una misma escala](../../assets/diagramas/clases/B07C02.svg)

## Caso de apertura

Una coordinadora debe elegir entre dos talleres de programación para el próximo semestre. El informe que recibe dice que ambos terminaron con un promedio de 80 puntos en la prueba final y recomienda el más barato, «dado que los resultados son equivalentes». Antes de firmar pide las notas. En el taller A fueron 78, 79, 80, 81 y 82. En el taller B fueron 60, 70, 80, 90 y 100 (datos ficticios).

Los promedios son efectivamente iguales y la conclusión no se sostiene. Si el curso siguiente exige 75 puntos como base, en A todas las personas pueden continuar y en B dos de cinco no. Pero hay una segunda trampa, en sentido contrario: son cinco personas por taller. Declarar que B «produce desigualdad» a partir de cinco notas, sin saber cómo llegó cada grupo, sería exagerar tanto como declarar que son equivalentes. La decisión difícil es redactar un informe que muestre la diferencia que hay y no invente la que no se puede conocer.

> 💡 **Ejemplo breve.** Dos grupos con media 80 pueden tener dispersión muy distinta; la media sola oculta heterogeneidad.

## Conceptos clave en detalle

**Centro.** Valor que resume dónde se ubica un conjunto de observaciones; la media y la mediana son dos versiones. *Definición operacional:* media = suma dividida por n; mediana = valor central de los datos ordenados. *Contraejemplo:* en 50, 52, 54, 56 y 188 la media es 80 y la mediana es 54; decir que «la persona típica obtuvo 80» sería falso.

**Dispersión.** Magnitud con que las observaciones difieren entre sí. *Definición operacional:* la desviación estándar muestral s es la raíz de la suma de desviaciones cuadradas respecto de la media dividida por n − 1; está en las unidades originales. *Contraejemplo:* informar «rango de 0 a 100» porque esa es la escala de la prueba no describe la dispersión de tus datos, describe el instrumento.

**Error estándar de la media.** Estimación de cuánto variaría la media si se repitiera el muestreo en condiciones equivalentes. *Definición operacional:* bajo independencia de las observaciones, se estima como s/√n. *Contraejemplo:* calcularlo sobre treinta mediciones de la misma persona y presentarlo como si fueran treinta personas; las observaciones no son independientes y la precisión queda inflada.

**Sesgo.** Desviación sistemática entre lo que el procedimiento tiende a producir y lo que se quiere conocer. *Definición operacional:* no disminuye al aumentar n con el mismo procedimiento. *Contraejemplo:* una nota excepcionalmente baja por un resfrío no es sesgo, es variación de esa medición; corregir siempre con cinco puntos a favor de quien conoce al evaluador sí lo es.

## Desarrollo

### Qué pregunta contesta cada número

La mayoría de los errores de interpretación vienen de contestar una pregunta con el número que corresponde a otra.

| Quiero saber | Informo | No sirve |
|---|---|---|
| ¿Cómo le fue a una persona típica? | Mediana, y media si la distribución es razonablemente simétrica | El máximo o el mejor caso |
| ¿Cuánto se parecen entre sí? | Desviación estándar, rango intercuartílico, los puntos individuales | El error estándar |
| ¿Con qué precisión conozco la media? | Error estándar o intervalo, con n | La desviación estándar sola |
| ¿Cuántas personas superan un umbral? | Conteo y denominador | La media |
| ¿Funcionó la intervención? | Un diseño comparativo | Cualquier descriptivo por sí solo |

La última fila es la más importante: ningún resumen de datos responde por sí mismo una pregunta causal.

### Por qué se divide por n − 1

Cuando calculas desviaciones respecto de la media **de la propia muestra**, esa media ya se acomodó a los datos: es el valor que hace mínima la suma de cuadrados. Las desviaciones resultan, en promedio, algo menores que las que obtendrías respecto de la media verdadera. Dividir por n − 1 compensa ese efecto en la estimación de la varianza. Dicho de otro modo: con una sola observación no tienes ninguna información sobre cuánto varían los datos, y la fórmula lo refleja quedando indefinida.

En Python, `statistics.stdev` divide por n − 1 y `statistics.pstdev` divide por n. Si dos personas informan desviaciones distintas sobre los mismos datos, esta es la primera hipótesis que conviene revisar.

### Dispersión y error se mueven de manera distinta

Supón que agregas más personas a un taller cuya variabilidad real no cambia. La desviación estándar seguirá rondando el mismo valor, porque describe cuánto difieren las personas. El error estándar irá bajando, porque describe cuánto ignoras de la media. Como depende de la raíz de n, para reducirlo a la mitad hay que cuadruplicar la muestra: de 25 a 100 personas, no de 25 a 50. Esta asimetría explica por qué un gráfico con barras de error estándar puede hacer parecer muy homogéneo a un grupo que no lo es. Toda barra de error debe decir qué representa.

## Ejemplo trabajado paso a paso

Volvamos a los dos talleres ficticios del caso de apertura.

1. **Listar.** A: 78, 79, 80, 81, 82. B: 60, 70, 80, 90, 100. n = 5 en ambos.
2. **Media.** A: 400/5 = 80. B: 400/5 = 80.
3. **Desviaciones cuadradas.** A: 4 + 1 + 0 + 1 + 4 = 10. B: 400 + 100 + 0 + 100 + 400 = 1.000.
4. **Varianza muestral.** A: 10/4 = 2,5. B: 1.000/4 = 250.
5. **Desviación estándar.** A: √2,5 ≈ 1,58. B: √250 ≈ 15,81. B es diez veces más disperso.
6. **Error estándar.** A: 1,58/√5 ≈ 0,71. B: 15,81/√5 ≈ 7,07. La media de B se conoce con mucha menos precisión.
7. **Comprobar con código.**

   ```python
   import statistics as st
   for g in ([78, 79, 80, 81, 82], [60, 70, 80, 90, 100]):
       s = st.stdev(g)
       print(st.mean(g), round(s, 2), round(s / len(g) ** 0.5, 2))
   ```

   La salida es `80 1.58 0.71` y `80 15.81 7.07`.
8. **Traducir a la decisión.** Con umbral 75: en A, 5 de 5 lo alcanzan; en B, 3 de 5.
9. **Redactar.** «En dos grupos ficticios de cinco personas, ambos con media 80, la desviación estándar fue 1,6 en A y 15,8 en B. Alcanzaron el umbral de 75 puntos 5/5 y 3/5 personas, respectivamente. Sin información sobre el nivel inicial ni la asignación a cada taller, estos datos no permiten atribuir la diferencia de dispersión al taller».

Observa que la última oración forma parte del resultado. Si se elimina, el lector completará la causa por su cuenta.

## Qué sostiene la evidencia y qué no

Las definiciones y propiedades usadas aquí (media, varianza muestral, comportamiento del error estándar con n bajo independencia) son matemática estándar. Que los resúmenes numéricos pueden ocultar estructura está demostrado por construcción en el trabajo de Anscombe. Y existe una posición institucional explícita contra reducir la inferencia a un umbral: la declaración de la American Statistical Association sobre valores p (Wasserstein y Lazar, 2016) advierte que un valor p no mide el tamaño ni la importancia de un efecto.

Sigue siendo materia de criterio y de debate qué resumen elegir en cada caso, cuándo una muestra es «suficiente», cómo tratar atípicos y qué combinación de intervalos, tamaños de efecto o enfoques bayesianos conviene. Y ninguna técnica descriptiva repara un muestreo sesgado ni convierte datos sintéticos en evidencia sobre personas: el CSV del laboratorio sirve para practicar cálculos, no para concluir nada sobre aprender con IA.

## Ejercicios graduados

**Básico.** Cinco tiempos ficticios de resolución, en minutos: 12, 14, 15, 17, 62. Calcula media y mediana y decide cuál pondrías en el titular del informe.

<details><summary>Solución</summary>

La suma es 120, así que la media es 24 minutos. La mediana es 15. Cuatro de las cinco personas tardaron 17 minutos o menos, de modo que «se tarda 24 minutos en promedio» sugiere una experiencia que casi nadie tuvo. El titular debería usar la mediana y mencionar el caso de 62 minutos, investigando su causa. No se elimina por ser grande.

</details>

**Intermedio.** Un grupo de 16 personas tiene media 70 y s = 12. Calcula el error estándar. ¿Cuántas personas necesitarías para que fuera 1,5 si s se mantuviera? ¿Qué ocurriría con s?

<details><summary>Solución</summary>

Error estándar actual: 12/√16 = 3. Para llegar a 1,5 se necesita √n = 12/1,5 = 8, es decir, n = 64: cuatro veces más personas para reducir el error a la mitad. Por hipótesis, s seguiría en torno a 12; aumentar la muestra no hace que las personas se parezcan más entre sí. Todo supone observaciones independientes.

</details>

**Avanzado.** Un informe dice: «El grupo 1 (n = 8) obtuvo 74 y el grupo 2 (n = 8) obtuvo 78; la nueva metodología mejora el aprendizaje en 4 puntos». La desviación estándar de ambos grupos, que aparece en un anexo, es 14. Reescribe la afirmación y justifica.

<details><summary>Solución</summary>

El error estándar de cada media es 14/√8 ≈ 4,95; con grupos independientes, el de la diferencia es √(4,95² + 4,95²) = 7. La diferencia observada, 4, es menor que su error estándar. Una redacción defendible: «Las medias observadas fueron 74 y 78 (n = 8 por grupo, s = 14); la diferencia de 4 puntos es pequeña frente a su incertidumbre (error estándar ≈ 7) y es compatible con ausencia de diferencia y también con diferencias apreciables en cualquier dirección». Incluso con una diferencia precisa, «la metodología mejora» exigiría además saber cómo se asignaron las personas.

</details>

## Errores frecuentes

1. **Publicar la media sola.** Oculta la heterogeneidad, que a menudo es lo que decide.
2. **Usar el error estándar como medida de dispersión.** Produce barras pequeñas que encogen con n y hace parecer homogéneo lo que no lo es.
3. **Omitir n.** Un 100% de éxito con dos personas y con doscientas son afirmaciones de naturaleza distinta.
4. **Leer «no se ve diferencia» como «no hay diferencia».** Con muestras pequeñas, diferencias importantes pueden quedar dentro de la incertidumbre.

## Prueba de autonomía
Calcula a mano la media de 60, 75 y 90 y explica la diferencia entre dispersión y error.

## Producto evaluable
Tabla de resultados y supuestos.

## Verificación
- ¿El producto cumple el objetivo «interpretar variabilidad sin exagerar»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Cálculo | Errores o fórmula no identificada | Media, s muestral y n correctos | Verificado a mano y con código |
| Distinción dispersión / error | Los usa como sinónimos | Explica qué responde cada uno | Predice cómo cambia cada uno al variar n |
| Presentación | Solo la media | Media, dispersión y n | Observaciones individuales y unidades |
| Alcance de la conclusión | Afirmación causal | Redacción descriptiva | Nombra qué diseño haría falta para afirmar más |
| Supuestos | No declarados | Declara origen de los datos | Discute independencia, atípicos y selección |

## Fuentes de apoyo

- Anscombe, F. J. (1973). *Graphs in statistical analysis*. The American Statistician, 27(1). [https://doi.org/10.1080/00031305.1973.10478966](https://doi.org/10.1080/00031305.1973.10478966) — Muestra por construcción que resúmenes iguales esconden formas distintas; mira los cuatro gráficos.
- Wasserstein, R. L. y Lazar, N. A. (2016). *The ASA statement on p-values: context, process, and purpose*. The American Statistician, 70(2). [https://doi.org/10.1080/00031305.2016.1154108](https://doi.org/10.1080/00031305.2016.1154108) — Fija límites a lo que autoriza un valor p; lee sus principios.

## Para seguir

- [B07C03 — Simulación y experimentos controlados](B07C03-simulacion-y-experimentos-controlados.md): cómo un mecanismo de selección puede mover una media sin que nadie aprenda más.
- [B08C03 — Validez y confiabilidad](../08-evaluacion/B08C03-validez-y-confiabilidad.md): qué pasa cuando la duda no es el promedio sino lo que mide el puntaje.
- [B13C01 — Métricas de progreso](../13-analitica-de-aprendizaje/B13C01-metricas-de-progreso.md): estos resúmenes aplicados al seguimiento del aprendizaje.
- [Solución orientativa de esta clase](../../solutions/B07C02.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C01 · Entorno reproducible](B07C01-entorno-reproducible.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B07C03 · Simulación y experimentos controlados →](B07C03-simulacion-y-experimentos-controlados.md) |
<!-- /nav -->
