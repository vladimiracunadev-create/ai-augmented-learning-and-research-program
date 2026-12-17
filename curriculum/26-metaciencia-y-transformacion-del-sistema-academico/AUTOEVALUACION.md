# Autoevaluación · Bloque 26 · Metaciencia y transformación del sistema académico

<!-- figura:inicio -->
![Qué clase repasar según la pregunta que falles, bloque 26](../../assets/diagramas/autoevaluaciones/B26.svg)
<!-- figura:fin -->

[← Volver al bloque](README.md) · [Índice de clases](../INDEX.md)

Diez preguntas, unos 15 minutos. Contesta sin mirar las clases y abre cada respuesta solo después de decidir. Si fallas una, el enlace te dice qué repasar.

## 1. «Lo repliqué»

Descargas el CSV original de un artículo, lo analizas en otro lenguaje y obtienes las mismas cifras. ¿Por qué no es una replicación?

- **A.** Porque usaste otro lenguaje de programación
- **B.** Porque no hay datos nuevos
- **C.** Porque no contactaste a los autores
- **D.** Porque los resultados coincidieron

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Replicar es someter la misma afirmación a observaciones independientes. Con los mismos datos estás reproduciendo o verificando, y la dependencia de la muestra queda sin probar.

📖 Repasa: [B26C01 · Estudio de la ciencia y reproducibilidad](B26C01-estudio-de-la-ciencia-y-reproducibilidad.md)

</details>

## 2. Alfa de 0,05

Un colega afirma: «Como usamos alfa = 0,05, solo el 5 % de los hallazgos positivos de esta literatura puede ser falso». ¿Qué falla?

- **A.** Nada: es la definición del nivel alfa
- **B.** Falla únicamente porque para poder afirmar eso sobre una literatura completa el alfa debería haber sido 0,01
- **C.** Falla en que esa proporción depende también de la tasa base y de la potencia
- **D.** Falla solo si algún autor cometió fraude

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Alfa condiciona en que la hipótesis es falsa. La proporción de positivos que corresponden a efectos reales depende además de cuántas hipótesis probadas eran verdaderas y con qué potencia se probaron.

📖 Repasa: [B26C01 · Estudio de la ciencia y reproducibilidad](B26C01-estudio-de-la-ciencia-y-reproducibilidad.md)

</details>

## 3. Contar estudios publicados

Encuentras 18 artículos a favor de una intervención y 2 en contra, y concluyes que funciona. ¿Qué amenaza esa inferencia?

- **A.** La probabilidad de que un estudio se publique puede depender de su resultado
- **B.** Veinte artículos son siempre suficientes si son revisados por pares
- **C.** Solo la amenaza que alguno de los autores haya fabricado datos
- **D.** Ninguna, siempre que los 18 compartan su código

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Es sesgo de publicación: desde la literatura publicada sola, el denominador es invisible, y no hace falta fraude para producirlo. Compartir código permite reejecutar, pero no recupera los nulos que nunca se escribieron.

📖 Repasa: [B26C01 · Estudio de la ciencia y reproducibilidad](B26C01-estudio-de-la-ciencia-y-reproducibilidad.md)

</details>

## 4. Diez veces más rápido

En un proyecto, la IA acelera por 10 una parte que ocupa el 40 % del trabajo. El resto no cambia. ¿Cuánto tiempo de trabajo se ahorra en total?

- **A.** Un 90 %
- **B.** Un 40 %
- **C.** Un 10 %
- **D.** Un 36 %

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** El tiempo nuevo es (1 − 0,40) + 0,40/10 = 0,64 del original. Extrapolar el factor de la mejor tarea al proyecto entero es el error: incluso con aceleración infinita quedaría el 60 %.

📖 Repasa: [B26C02 · Disrupción, acceso y nuevas barreras](B26C02-disrupcion-acceso-y-nuevas-barreras.md)

</details>

## 5. Sin diferencias significativas

Un piloto con ocho estudiantes no encuentra diferencias significativas entre tutor humano y tutor con IA. El informe concluye «la IA no es peor». ¿Qué le falta?

- **A.** Nada: que no aparezca una diferencia estadísticamente significativa equivale a haber demostrado no inferioridad
- **B.** Un margen de no inferioridad fijado antes y capacidad de descartar una pérdida mayor
- **C.** Medir de nuevo, pero con la herramienta de IA encendida durante la prueba
- **D.** Dejar que cada estudiante elija su modalidad para que esté motivado

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Con ocho personas puede que simplemente no hubiera capacidad de ver una diferencia. No inferioridad exige margen previo y un intervalo que no lo cruce.

📖 Repasa: [B26C02 · Disrupción, acceso y nuevas barreras](B26C02-disrupcion-acceso-y-nuevas-barreras.md)

</details>

## 6. El cuello de botella

Con IA, tu grupo triplica los manuscritos que produce. La revisión interna sigue en manos de la misma persona. ¿Qué es esperable?

- **A.** Que el tiempo hasta publicar se divida por tres
- **B.** Que la barrera de verificación desaparezca
- **C.** Que las esperas por permisos se reduzcan en la misma proporción
- **D.** Que la revisión pase a limitar el conjunto

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Al abaratar una etapa, otra pasa a ser la limitante. La IA aumenta lo que hay que revisar sin aumentar por sí sola la capacidad de revisarlo.

📖 Repasa: [B26C02 · Disrupción, acceso y nuevas barreras](B26C02-disrupcion-acceso-y-nuevas-barreras.md)

</details>

## 7. ¿Es un escenario?

¿Cuál de estas frases está formulada como un escenario exploratorio?

- **A.** «En el año 2035 ya no se escribirán ni se defenderán tesis doctorales en ninguna universidad del mundo, en ningún campo»
- **B.** «Hay un 70 % de probabilidad de que el doctorado cambie por completo»
- **C.** «Si los tribunales aceptan auditorías reproducibles y hay horas para revisarlas, se expandiría la tesis por productos»
- **D.** «Los doctorados deberían abrirse a portafolios, porque sería más justo»

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Un escenario es condicional a supuestos explícitos y observables. La primera alternativa es una predicción puntual, la segunda pone una probabilidad sin método y la tercera es normativa.

📖 Repasa: [B26C03 · Escenarios de evolución del doctorado](B26C03-escenarios-de-evolucion-del-doctorado.md)

</details>

## 8. «La IA ya puede formar»

Un informe argumenta: «La IA puede dar la formación metodológica de un doctorado; luego el doctorado desaparecerá». ¿Cuál es el error principal?

- **A.** Toma una función del doctorado por el conjunto
- **B.** Usa escenarios en lugar de predicciones puntuales
- **C.** No incluye el nombre de la herramienta dominante
- **D.** Olvida que ninguna universidad acepta vías por obra publicada

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Un doctorado combina formación, contribución, evaluación, socialización, recursos y título. La IA puede afectar mucho a una función y muy poco a otra, como la señalización jurídica.

📖 Repasa: [B26C03 · Escenarios de evolución del doctorado](B26C03-escenarios-de-evolucion-del-doctorado.md)

</details>

## 9. Veinte modelos

Pides a un asistente veinte especificaciones de regresión sobre tus datos, una da p = 0,03 y es la única que informas. ¿Cómo se llama?

- **A.** HARKing
- **B.** Análisis multiverso
- **C.** Análisis confirmatorio
- **D.** P-hacking

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** La especificación se eligió por su valor p. Un multiverso haría lo contrario: informar la distribución completa. HARKing consiste en presentar como previa una hipótesis formulada tras ver los resultados.

📖 Repasa: [B26C04 · Prácticas cuestionables de investigación](B26C04-practicas-cuestionables-de-investigacion.md)

</details>

## 10. Un hallazgo inesperado

Explorando tus datos encuentras una interacción que no habías previsto y te parece valiosa. ¿Qué es lo correcto?

- **A.** Reescribir la introducción y el marco teórico para presentar la interacción como la hipótesis original del estudio
- **B.** Informarla como exploratoria y contrastarla con datos que no participaron en encontrarla
- **C.** Descartarla, porque explorar datos es una mala práctica
- **D.** Contrastarla de inmediato en los mismos datos y llamarla confirmatoria

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Explorar es legítimo si se etiqueta. Los datos que sugirieron la hipótesis ya están gastados para esa pregunta, y reescribir la cronología sería HARKing.

📖 Repasa: [B26C04 · Prácticas cuestionables de investigación](B26C04-practicas-cuestionables-de-investigacion.md)

</details>

## Cómo leer tu resultado

| Aciertos | Qué hacer |
|:--:|---|
| 9–10 | Dominas lo central del bloque. Lee la explicación de la que hayas fallado o dudado y sigue adelante. |
| 6–8 | Repasa las clases enlazadas en tus fallos, rehaz uno de sus ejercicios y vuelve a contestar esas preguntas en unos días. |
| 0–5 | Vuelve a recorrer el bloque en orden, empezando por el [README](README.md), haz los ejercicios sin mirar las soluciones y repite la autoevaluación completa después. |
