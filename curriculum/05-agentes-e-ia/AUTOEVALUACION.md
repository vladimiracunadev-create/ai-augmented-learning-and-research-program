# Autoevaluación · Bloque 05 · Agentes e IA

<!-- figura:inicio -->
![Qué clase repasar según la pregunta que falles, bloque 05](../../assets/diagramas/autoevaluaciones/B05.svg)
<!-- figura:fin -->

[← Volver al bloque](README.md) · [Índice de clases](../INDEX.md)

Diez preguntas, unos 15 minutos. Contesta sin mirar las clases y abre cada respuesta solo después de decidir. Si fallas una, el enlace te dice qué repasar.

## 1. El verificador sin fuentes

En un flujo con agentes, el perfil llamado «verificador» no tiene acceso a documentos ni a herramientas, y devuelve «todo comprobado». ¿Cómo debe leerse esa salida?

- **A.** A lo sumo como una evaluación de plausibilidad; el nombre del rol no le da capacidad de comprobar.
- **B.** Como una verificación válida, porque el rol fue definido expresamente con esa función.
- **C.** Como una puerta humana cumplida, porque hubo un paso de revisión antes de publicar.
- **D.** Como una verificación válida si otros dos perfiles sin acceso coinciden con su respuesta.

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Sin herramienta ni documento, el perfil solo puede juzgar si el texto parece plausible o consistente. La D es tentadora, pero la consistencia entre pasos puede ser la de una cadena que arrastra el mismo error.

📖 Repasa: [B05C01 · Roles y orquestación humana](B05C01-roles-y-orquestacion-humana.md)

</details>

## 2. Dónde poner la puerta

Un equipo genera informes en seis pasos automatizados y añade una casilla «revisado por humano» que alguien marca por lotes cada viernes. ¿Qué mejora corresponde?

- **A.** Atribuir la responsabilidad del informe al comité de agentes que participó en redactarlo.
- **B.** Sobrescribir cada entrega con la versión más reciente, para que solo exista la definitiva.
- **C.** Situar puertas en los pasos decisivos, registrando quién revisó, qué miró y qué decidió.
- **D.** Prohibir que los agentes respondan «no pude comprobarlo», para que no queden huecos.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Una puerta humana es una decisión registrada sin la cual el flujo no avanza, y ponerla solo al final llega tarde. La D empeora el sistema: si abstenerse no está permitido, el flujo rellena el hueco con algo verosímil.

📖 Repasa: [B05C01 · Roles y orquestación humana](B05C01-roles-y-orquestacion-humana.md)

</details>

## 3. No alucines

Tu asistente inventa plazos cuando el reglamento aportado no los menciona. ¿Qué cambio tiene más probabilidades de poder comprobarse?

- **A.** Cambiar a la vez el modelo, el formato de salida y el prompt, y ver si el resultado mejora.
- **B.** Definir que responda «no consta» en esos casos y añadir a la batería preguntas sin respuesta en el texto.
- **C.** Pegar en el contexto todos los documentos de la universidad, por si alguno menciona plazos.
- **D.** Añadir al final del prompt, en mayúsculas y repetida tres veces, la instrucción «NO ALUCINES».

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Define una conducta alternativa y un caso de rechazo con el que medirla. La D no especifica ni conducta ni comprobación, y la A impide saber qué produjo el cambio.

📖 Repasa: [B05C02 · Prompts, contexto y trazabilidad](B05C02-prompts-contexto-y-trazabilidad.md)

</details>

## 4. La versión 4

Modificaste un prompt para que maneje mejor las preguntas sobre becas. Ahora responde bien a esas, pero falla en tres preguntas sobre matrícula que antes acertaba. ¿Qué ocurrió?

- **A.** Nada relevante, porque dos respuestas distintas siempre son equivalentes.
- **B.** Un contrato de salida, porque cambió la estructura que debía cumplir la respuesta.
- **C.** Una contaminación, porque las preguntas de matrícula estaban en el contexto.
- **D.** Una regresión, detectable al correr ambas versiones sobre la misma batería.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Una regresión es el empeoramiento de un caso que antes funcionaba por un cambio pensado para otro. La A solo valdría si la diferencia fuera de redacción, y aquí cambió la corrección.

📖 Repasa: [B05C02 · Prompts, contexto y trazabilidad](B05C02-prompts-contexto-y-trazabilidad.md)

</details>

## 5. Tres modelos de acuerdo

Preguntas a tres modelos de lenguaje el año de una norma y los tres dan el mismo. ¿Qué corresponde hacer?

- **A.** Presionarlos para que cambien de respuesta y aceptar la fecha si ninguno cede.
- **B.** Darla por verificada, porque tres respuestas coincidentes equivalen a tres testigos independientes.
- **C.** Preguntar a uno de ellos si está seguro y aceptar la fecha si la mantiene.
- **D.** Abrir el texto oficial de la norma, porque los modelos pueden compartir la causa del error.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Sus errores pueden estar correlacionados, así que sus votos no se suman; verificar es comparar con algo capaz de desmentir. La A mide la docilidad del modelo, no la verdad de la fecha.

📖 Repasa: [B05C03 · Verificación y colaboración crítica](B05C03-verificacion-y-colaboracion-critica.md)

</details>

## 6. No aparece

Buscaste durante una tarde el informe que respalda una cifra y no lo encontraste. ¿Qué estado le asignas a la afirmación?

- **A.** No comprobada, anotando qué se buscó y por qué no se pudo completar.
- **B.** Verificada, porque nada de lo encontrado la contradice de forma directa.
- **C.** Refutada, porque si el informe existiera la búsqueda lo habría encontrado.
- **D.** Resuelta con evidencia, porque se hizo el esfuerzo documentado de buscar.

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** La ausencia en una búsqueda autoriza el estado «no comprobado». La C es el error simétrico a creerla sin más: no encontrar la fuente no demuestra que la cifra sea falsa.

📖 Repasa: [B05C03 · Verificación y colaboración crítica](B05C03-verificacion-y-colaboracion-critica.md)

</details>

## 7. El DOI abre

Un borrador cita un artículo real, con DOI que resuelve, para sostener que «la técnica mejora la retención a seis meses». Al leerlo, el estudio solo midió a una semana. ¿Qué es esto?

- **A.** Una referencia híbrida.
- **B.** Un error tipográfico menor.
- **C.** Una referencia inexistente.
- **D.** Una atribución falsa.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** La obra existe y está bien identificada, pero se le asigna una afirmación que no contiene. La A describiría campos reales que no van juntos, como un autor real con un título inventado.

📖 Repasa: [B05C04 · Alucinaciones y citas fabricadas](B05C04-alucinaciones-y-citas-fabricadas.md)

</details>

## 8. Qué dice el documento

Le das a un modelo un acta que indica «el comité se reunió el 4 de mayo» y su resumen afirma que se reunió el 14 de mayo. ¿Cómo se clasifica?

- **A.** Referencia híbrida, porque mezcla elementos reales de dos obras.
- **B.** Alucinación intrínseca, porque contradice la fuente aportada.
- **C.** Alucinación extrínseca, porque introduce un dato que venía de fuera.
- **D.** Anclaje, porque la respuesta se generó a partir de un documento.

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Puedes señalar el pasaje de la fuente que dice otra cosa. La C es la tentadora, pero es extrínseca la salida que la fuente ni sostiene ni contradice.

📖 Repasa: [B05C04 · Alucinaciones y citas fabricadas](B05C04-alucinaciones-y-citas-fabricadas.md)

</details>

## 9. El 90 %

Un modelo clasifica correctamente el 90 % de los correos de una secretaría. El 90 % de esos correos son administrativos. ¿Qué falta antes de celebrarlo?

- **A.** Sumar los errores de formato y los errores graves en una única tasa más estable.
- **B.** Nada, porque una tasa del 90 % es suficiente con independencia de la distribución.
- **C.** Compararlo con la línea base de contestar siempre «administrativo» y mirar los errores críticos.
- **D.** Ajustar el prompt sobre esos mismos correos hasta que la tasa supere el 95 %.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Con clases desbalanceadas, una regla trivial alcanza ese mismo 90 %. La D produce contaminación, y la A oculta justamente los fallos de mayor coste.

📖 Repasa: [B05C05 · Evaluar un modelo para tu tarea](B05C05-evaluar-un-modelo-para-tu-tarea.md)

</details>

## 10. Treinta de treinta

Corregiste un prompt, iteración tras iteración, hasta que acertó tus 30 casos de prueba, y quieres reportar «100 % de acierto». ¿Qué objeción es la correcta?

- **A.** Ninguna, porque los casos estaban escritos con conducta esperada y regla de calificación.
- **B.** Debe evaluarse una vez más con los mismos 30 casos y darse por válida para siempre.
- **C.** Esos casos se usaron para ajustar; la evaluación requiere un subconjunto reservado y reportar n.
- **D.** La única objeción es que habría que generar 200 variantes del caso que mejor funcionó.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** El resultado mide cuánto insististe y no cómo generaliza. La D aumenta el número sin aumentar la cobertura, porque repite la misma situación.

📖 Repasa: [B05C05 · Evaluar un modelo para tu tarea](B05C05-evaluar-un-modelo-para-tu-tarea.md)

</details>

## Cómo leer tu resultado

| Aciertos | Qué hacer |
|:--:|---|
| 9–10 | Buen dominio del bloque. Repasa solo lo que fallaste y sigue adelante. |
| 6–8 | Relee las clases enlazadas en tus fallos, rehace su laboratorio o sus ejercicios y vuelve a intentar esas preguntas otro día. |
| 0–5 | Vuelve al [README del bloque](README.md) y recorre las clases en orden, con sus ejercicios. Repite la autoevaluación después de unos días. |
