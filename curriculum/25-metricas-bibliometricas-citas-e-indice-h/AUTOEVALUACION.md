# Autoevaluación · Bloque 25 · Métricas bibliométricas, citas e índice h

<!-- figura:inicio -->
![Qué clase repasar según la pregunta que falles, bloque 25](../../assets/diagramas/autoevaluaciones/B25.svg)
<!-- figura:fin -->

[← Volver al bloque](README.md) · [Índice de clases](../INDEX.md)

Diez preguntas, unos 15 minutos. Contesta sin mirar las clases y abre cada respuesta solo después de decidir. Si fallas una, el enlace te dice qué repasar.

## 1. Calcular h

Una persona tiene cinco trabajos con estas citas: 12, 8, 4, 3 y 1. ¿Cuál es su índice h?

- **A.** 5
- **B.** 4
- **C.** 12
- **D.** 3

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Se ordena de más a menos y se busca la última posición cuyo conteo es mayor o igual que la posición: el tercero tiene 4 (≥ 3) y el cuarto tiene 3 (< 4). Responder 4 es el tropiezo habitual, pero no hay cuatro trabajos con al menos 4 citas.

📖 Repasa: [B25C01 · Citas, índice h y métricas básicas](B25C01-citas-indice-h-y-metricas-basicas.md)

</details>

## 2. Media de 196

Un perfil sintético tiene trabajos con 900, 60, 12, 7 y 5 citas. Alguien escribe: «su trabajo típico recibe unas 197 citas». ¿Qué corriges?

- **A.** Nada: la media es la medida correcta de lo típico en cualquier distribución
- **B.** La media está dominada por un trabajo; para describir lo típico se reporta la mediana, 12
- **C.** Hay que reportar en su lugar el índice h, que sí refleja adecuadamente el peso del trabajo con 900 citas
- **D.** Hay que eliminar el trabajo de 900 citas por ser un error

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** En distribuciones asimétricas la media describe sobre todo al trabajo más citado. El h no arregla esto: es insensible a que un trabajo tenga 30 o 3.000 citas.

📖 Repasa: [B25C01 · Citas, índice h y métricas básicas](B25C01-citas-indice-h-y-metricas-basicas.md)

</details>

## 3. Comparar dos cifras

Un informe dice: «A tiene 140 citas y B tiene 85, luego A ha tenido más influencia». A es de 2012, B de 2022 y cada cifra viene de una base distinta. ¿Qué objeción es la central?

- **A.** La comparación mezcla antigüedad, ventana de citación y cobertura de bases distintas
- **B.** Ninguna: las citas son directamente comparables entre bases
- **C.** Habría que dividir cada una de las dos cifras por el factor de impacto de la revista donde salió el artículo
- **D.** Habría que comparar el índice h de cada artículo

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Un conteo lleva fuente y fecha, y se comparan trabajos con ventanas iguales. Dividir por el factor de impacto introduce otra unidad, y el h se calcula sobre conjuntos de trabajos.

📖 Repasa: [B25C01 · Citas, índice h y métricas básicas](B25C01-citas-indice-h-y-metricas-basicas.md)

</details>

## 4. «Factor de impacto 12»

En un concurso, una candidata escribe: «mi artículo tiene factor de impacto 12». ¿Qué error comete?

- **A.** Debería haber usado el factor de impacto de cinco años
- **B.** Debería haber sumado el factor de impacto de todos sus artículos
- **C.** Atribuye al artículo un indicador calculado sobre la revista
- **D.** Ninguno, si la revista mantiene ese valor este año

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Es una falacia ecológica: la medición es sobre la revista y la conclusión sobre un documento. Como las citas se reparten de forma muy desigual dentro de una revista, su media predice mal las de un artículo concreto.

📖 Repasa: [B25C02 · Evaluación responsable y métricas editoriales](B25C02-evaluacion-responsable-y-metricas-editoriales.md)

</details>

## 5. Diseñar un concurso

Tienes que escribir el procedimiento para seleccionar a una investigadora. ¿Cuál se acerca a la evaluación responsable?

- **A.** Ordenar por factor de impacto y añadir que se valorará cualitativamente
- **B.** Fijar antes los criterios, leer de 3 a 5 productos por separado y luego deliberar
- **C.** Reemplazar el factor de impacto por un puntaje agregado de altmetría
- **D.** Deliberar primero en grupo y definir los criterios según quiénes postulen

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Propósito y criterios se escriben antes de ver a los candidatos, y la lectura independiente evita que la primera opinión ancle al resto. Cambiar una métrica por otra reproduce el problema.

📖 Repasa: [B25C02 · Evaluación responsable y métricas editoriales](B25C02-evaluacion-responsable-y-metricas-editoriales.md)

</details>

## 6. Dos artículos citados juntos

Los artículos A y B no se citan entre sí, pero doce artículos posteriores incluyen a ambos en su bibliografía. ¿Qué relación hay entre A y B?

- **A.** Acoplamiento bibliográfico
- **B.** Coautoría
- **C.** Cita directa
- **D.** Cocitación

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Dos documentos están cocitados cuando un tercero los cita conjuntamente. El acoplamiento es la relación inversa: A y B comparten referencias en sus propias bibliografías, y queda fijado al publicarse.

📖 Repasa: [B25C03 · Bibliometría, redes y sesgos](B25C03-bibliometria-redes-y-sesgos.md)

</details>

## 7. Grado 59

En una red de coautoría sin ponderar, una investigadora aparece con grado 59. Revisas y todo proviene de un único artículo con 60 firmantes. ¿Qué haces?

- **A.** Excluir o ponderar por tamaño de equipo y reportar cómo cambia el resultado
- **B.** Concluir que es la persona que lidera la comunidad
- **C.** Interpretarlo como 59 colaboraciones estrechas y sostenidas con personas distintas a lo largo de su carrera
- **D.** Fusionar a los 60 firmantes en un solo nodo

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Un documento con k autores genera k(k−1)/2 aristas, así que la firma masiva puede dominar la estructura. Leer centralidad como liderazgo confunde un efecto del procesamiento con un hecho social.

📖 Repasa: [B25C03 · Bibliometría, redes y sesgos](B25C03-bibliometria-redes-y-sesgos.md)

</details>

## 8. Muchas autocitas

Una auditoría encuentra un 40 % de autocitas en el perfil de una persona que trabaja en una subespecialidad diminuta. ¿Cuál es la conclusión correcta?

- **A.** Hay manipulación, porque supera un umbral aceptable universal
- **B.** Conviene publicar la sospecha para proteger al resto del campo
- **C.** Es una anomalía que justifica leer las citas; no establece intención
- **D.** No hay nada que mirar, porque autocitarse siempre es legítimo

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Cada huella tiene explicaciones inocentes, como un campo pequeño o una línea acumulativa. La pregunta decisiva, si cada cita es necesaria, solo se contesta leyendo, y no existe un umbral universal.

📖 Repasa: [B25C04 · Manipulación de métricas](B25C04-manipulacion-de-metricas.md)

</details>

## 9. Peticiones de un revisor

¿Cuál de estas peticiones tiene la forma de una cita coercitiva?

- **A.** «Falta discutir a X (2019), que obtuvo el resultado contrario en la misma cohorte»
- **B.** «La afirmación del párrafo 3 sobre prevalencia no tiene ninguna fuente que la apoye»
- **C.** «El instrumento que usa fue validado en otro trabajo; cite esa validación»
- **D.** «Añada cinco referencias de esta revista antes de que consideremos aceptar el artículo»

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** La cita coercitiva se exige sin decir qué afirmación necesita apoyo ni qué aporta la obra, como condición para aceptar. Las otras tres identifican una necesidad científica concreta.

📖 Repasa: [B25C04 · Manipulación de métricas](B25C04-manipulacion-de-metricas.md)

</details>

## 10. Qué recomendar

Una facultad exige h ≥ 10 para promover y sospecha que la regla incentiva la manipulación. ¿Qué medida ataca mejor la causa?

- **A.** Subir el umbral a 15, que es más difícil de alcanzar
- **B.** Quitar el umbral de h y pedir un número fijo de trabajos para leer
- **C.** Añadir un segundo indicador objetivo con su propio umbral
- **D.** Publicar una lista de personas con perfiles sospechosos

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Cuando se cuelga una decisión de un número, se crea el premio por moverlo (ley de Goodhart). Subir el umbral o añadir otro indicador conserva o multiplica ese incentivo.

📖 Repasa: [B25C04 · Manipulación de métricas](B25C04-manipulacion-de-metricas.md)

</details>

## Cómo leer tu resultado

| Aciertos | Qué hacer |
|:--:|---|
| 9–10 | Dominas lo central del bloque. Lee la explicación de la que hayas fallado o dudado y sigue adelante. |
| 6–8 | Repasa las clases enlazadas en tus fallos, rehaz uno de sus ejercicios y vuelve a contestar esas preguntas en unos días. |
| 0–5 | Vuelve a recorrer el bloque en orden, empezando por el [README](README.md), haz los ejercicios sin mirar las soluciones y repite la autoevaluación completa después. |
