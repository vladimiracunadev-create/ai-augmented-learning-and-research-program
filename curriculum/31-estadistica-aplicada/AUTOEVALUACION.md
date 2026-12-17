# Autoevaluación · Bloque 31 · Estadística aplicada

<!-- figura:inicio -->
![Qué clase repasar según la pregunta que falles, bloque 31](../../assets/diagramas/autoevaluaciones/B31.svg)
<!-- figura:fin -->

[← Volver al bloque](README.md) · [Índice de clases](../INDEX.md)

Diez preguntas, unos 15 minutos. Contesta sin mirar las clases y abre cada respuesta solo después de decidir. Si fallas una, el enlace te dice qué repasar.

## 1. El coeficiente que cambió

En una universidad ficticia, ir a tutoría tiene un coeficiente de −0,1 sobre la nota final. Al agregar el puntaje de ingreso, pasa a 1,6. A tutoría van sobre todo quienes entraron con peor puntaje. ¿Qué lectura es correcta?

- **A.** El segundo modelo demuestra que las tutorías causan 1,6 puntos, porque ya se ajustó por el ingreso.
- **B.** A igual puntaje de ingreso, cada tutoría se asocia con 1,6 puntos más; puede quedar confusión no medida.
- **C.** Hay que quedarse con el primer modelo, porque agregar variables altera la relación que estaba en los datos.
- **D.** Ninguno de los dos modelos sirve, porque un coeficiente que cambia de signo indica un error de cálculo.

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Sin ajustar se compara a quienes necesitan ayuda con quienes no la necesitan. La A es la tentadora, pero solo se ajusta por lo que se midió: la motivación no medida sigue dentro del coeficiente.

📖 Repasa: [B31C01 · Regresión lineal](B31C01-regresion-lineal.md)

</details>

## 2. Ajustar de más

Quieres saber si un taller de escritura mejora la nota de la tesina. Alguien propone ajustar por «número de borradores entregados después del taller». ¿Qué respondes?

- **A.** Que conviene incluirla, porque mientras más variables de control tenga el modelo, menos sesgo queda.
- **B.** Que se decida corriendo el modelo con y sin ella, y conservando la versión con el mejor valor p.
- **C.** Que se incluya solo si sube el R², porque un ajuste mejor implica un coeficiente menos sesgado.
- **D.** Que no: puede ser el camino por el que actúa el taller, y ajustar por ella descontaría parte del efecto.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Los borradores pueden ser un mediador, y no se ajusta por variables que la intervención modifica. La C confunde ajuste con ausencia de sesgo: un R² alto puede convivir con un coeficiente sesgado.

📖 Repasa: [B31C01 · Regresión lineal](B31C01-regresion-lineal.md)

</details>

## 3. «2,4 veces más probable»

Una regresión logística da OR = 2,40 para «trabaja». Los riesgos estandarizados de reprobar son 30,2% sin trabajar y 47,6% trabajando. ¿Qué frase es correcta?

- **A.** El riesgo es 17,4 puntos porcentuales mayor al trabajar, y la razón de riesgos es 1,58.
- **B.** Quienes trabajan tienen 2,4 veces más probabilidad de reprobar, porque eso indica la OR.
- **C.** Trabajar aumenta la probabilidad de reprobar en un 17,4%.
- **D.** La OR está mal calculada, porque debería coincidir con la razón de riesgos de 1,58.

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Con un desenlace frecuente, la OR se aleja del 1 más que la razón de riesgos, sin que ninguna esté mal calculada. La C confunde puntos porcentuales con por ciento.

📖 Repasa: [B31C02 · Regresión logística](B31C02-regresion-logistica.md)

</details>

## 4. Seiscientos o veinticuatro

Se sorteó un método de enseñanza entre 24 cursos de 25 estudiantes. Una regresión con los 600 estudiantes como independientes da p < 0,0001. ¿Cuál es el problema principal?

- **A.** El coeficiente está necesariamente sesgado, y el modelo multinivel lo corregiría hasta el valor verdadero.
- **B.** No hay problema si la correlación intraclase no resulta significativa en una prueba previa.
- **C.** La asignación fue por curso: los compañeros se parecen y el error estándar sale demasiado pequeño.
- **D.** La muestra es chica, y se arregla encuestando a 50 estudiantes en cada uno de los mismos 24 cursos.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** En un diseño balanceado el coeficiente puede ser idéntico; lo que cambia es el error estándar. La D es tentadora, pero con una CCI apreciable el tamaño efectivo crece sobre todo agregando cursos.

📖 Repasa: [B31C03 · Modelos multinivel](B31C03-modelos-multinivel.md)

</details>

## 5. La columna con huecos

El 40 % no contestó la escala de bienestar, y faltan más entre los más estresados. Una IA propone rellenar los huecos con la media de quienes contestaron. ¿Qué es cierto?

- **A.** Es adecuado, porque la media es el valor más probable y por eso no introduce sesgo.
- **B.** Corrige el sesgo de los casos completos, a cambio de un error estándar más grande.
- **C.** Equivale a una imputación múltiple, siempre que se informe en la tesis cuántos valores se rellenaron.
- **D.** Conserva el sesgo de los casos completos y además encoge artificialmente el error estándar.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** La media de quienes contestaron queda igual, con su sesgo, y se agregan valores sin dispersión mientras sube el n. La B invierte lo que ocurre con la precisión.

📖 Repasa: [B31C04 · Datos faltantes](B31C04-datos-faltantes.md)

</details>

## 6. Los colegios que ya venían subiendo

Una comuna puso tutorías en 20 colegios. Diferencias en diferencias estima 8 puntos con un intervalo estrecho, pero una intervención fingida en los años previos, cuando no había tutorías, da 2,4 puntos. ¿Qué concluyes?

- **A.** Que el efecto está bien establecido, porque un intervalo tan estrecho permite descartar los errores de diseño.
- **B.** Que hay razones para dudar de las tendencias paralelas, y la estimación puede incluir esa deriva.
- **C.** Que el placebo confirma el efecto, porque también arrojó una diferencia a favor de los tratados.
- **D.** Que basta con comprobar que ambos grupos de colegios tenían el mismo promedio antes de empezar.

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** El placebo se aplica donde no puede haber efecto y se espera algo cercano a cero. El intervalo mide ruido y no detecta un supuesto falso, y parecerse en nivel no dice que se movieran igual.

📖 Repasa: [B31C05 · Cuasiexperimentos](B31C05-cuasiexperimentos.md)

</details>

## 7. El pronóstico brillante

Un modelo para pronosticar préstamos mensuales de una biblioteca se evaluó separando al azar el 20 % de los meses y obtuvo un error muy bajo. ¿Qué pides?

- **A.** Que se repita la separación al azar con otras semillas y se informe el promedio de los errores.
- **B.** Que se informe la correlación en niveles entre los préstamos y alguna otra serie que también suba.
- **C.** Que se evalúe en meses posteriores a los de entrenamiento y se compare con el ingenuo estacional.
- **D.** Que se compare únicamente con repetir el último mes, que es la línea base más fácil de superar.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Con meses barajados el modelo conoce febrero y abril cuando le preguntan por marzo, y cambiar la semilla no lo arregla. La D elige a propósito una línea base débil, otra forma de inflar el resultado.

📖 Repasa: [B31C06 · Series de tiempo](B31C06-series-de-tiempo.md)

</details>

## 8. ¿Vale lo que cuesta?

Con 40 personas por grupo, la probabilidad posterior de que un recordatorio aporte más de 10 puntos es 0,66 con previa plana, 0,58 con una moderada y 0,16 con una muy informativa. ¿Cómo se informa?

- **A.** Con las tres previas, diciendo que la conclusión sobre el umbral es sensible a lo que se supuso.
- **B.** Solo con la previa plana, porque al ser no informativa entrega el resultado objetivo.
- **C.** Con la previa que dé la probabilidad más alta, elegida una vez vistos los tres resultados.
- **D.** Con un valor p en lugar de la posterior, porque este da la probabilidad de que el recordatorio ayude.

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Con pocos datos la previa pesa, y quien lee necesita saber cuánto de la conclusión se puso de antemano. La B confunde «no informativa» con «objetiva», y el valor p se calcula suponiendo que no hay efecto.

📖 Repasa: [B31C07 · Estadística bayesiana](B31C07-estadistica-bayesiana.md)

</details>

## 9. Noventa por ciento de exactitud

Con 120 estudiantes y 10 filas semanales por persona, un bosque aleatorio predice abandono con 90 % de exactitud en validación cruzada por filas. Abandona el 25 %. El modelo se usará con estudiantes nuevos. ¿Qué haces?

- **A.** Lo acepto, porque la validación cruzada impide el sobreajuste cualquiera sea la forma de partir.
- **B.** Pruebo veinte configuraciones con esos mismos pliegues e informo la que obtenga mejor resultado.
- **C.** Cambio la exactitud por el AUC y conservo los pliegues, porque el problema está en la métrica.
- **D.** Rehago los pliegues dejando a cada persona entera en un lado y comparo con la clase mayoritaria.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Repartir filas permite reconocer a la misma persona: en el ejemplo de la clase, sin ninguna señal, el AUC por filas llegó a 0,95. Por eso la C no basta, y la B agrega el sesgo de elegir mirando el resultado.

📖 Repasa: [B31C08 · Machine learning como método de investigación](B31C08-machine-learning-como-metodo.md)

</details>

## 10. Cinco mil columnas

Tienes 100 casos y 5.000 variables. Eliges las 20 más relacionadas con la respuesta usando los 100 casos y después evalúas una logística con validación cruzada: 86 % de aciertos. ¿Qué ocurrió?

- **A.** Nada irregular, porque en cada vuelta el modelo se evaluó en pliegues distintos de los que usó para ajustarse.
- **B.** Faltó estandarizar las variables con todos los datos antes de hacer la selección.
- **C.** Hubo fuga: la selección vio la respuesta de los casos de prueba y debía ir dentro de cada pliegue.
- **D.** El resultado es válido, ya que una regresión logística es demasiado simple para sobreajustar.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Todo paso que aprende de los datos va dentro del pliegue; con la selección dentro de un pipeline, el mismo ejercicio da 49 %. La A es la tentadora, porque la fuga ocurrió antes de que existieran los pliegues.

📖 Repasa: [B31C08 · Machine learning como método de investigación](B31C08-machine-learning-como-metodo.md)

</details>

## Cómo leer tu resultado

| Aciertos | Qué hacer |
|:--:|---|
| 9–10 | Buen dominio del bloque. Repasa solo lo que fallaste y sigue adelante. |
| 6–8 | Relee las clases enlazadas en tus fallos, rehace su laboratorio o sus ejercicios y vuelve a intentar esas preguntas otro día. |
| 0–5 | Vuelve al [README del bloque](README.md) y recorre las clases en orden, con sus ejercicios. Repite la autoevaluación después de unos días. |
