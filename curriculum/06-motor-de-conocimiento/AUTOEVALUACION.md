# Autoevaluación · Bloque 06 · Motor de conocimiento

<!-- figura:inicio -->
![Qué clase repasar según la pregunta que falles, bloque 06](../../assets/diagramas/autoevaluaciones/B06.svg)
<!-- figura:fin -->

[← Volver al bloque](README.md) · [Índice de clases](../INDEX.md)

Diez preguntas, unos 15 minutos. Contesta sin mirar las clases y abre cada respuesta solo después de decidir. Si fallas una, el enlace te dice qué repasar.

## 1. La búsqueda que se ve bien

Los diez primeros resultados de tu ecuación de búsqueda son pertinentes. ¿Qué te dice eso?

- **A.** Que ya no hace falta guardar la ecuación ni la fecha de ejecución.
- **B.** Que la exhaustividad es alta, porque lo relevante aparece en primer lugar.
- **C.** Que todos esos trabajos son sólidos, porque están publicados y son pertinentes para la pregunta.
- **D.** Algo sobre la precisión, pero nada sobre cuántos trabajos pertinentes quedaron fuera.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** La exhaustividad se aproxima comprobando cuántos artículos conocidos de antemano aparecen. La B confunde ambas medidas, y la C confunde estar publicado con ser sólido.

📖 Repasa: [B06C01 · Búsqueda bibliográfica y fuentes](B06C01-busqueda-bibliografica-y-fuentes.md)

</details>

## 2. El preprint de hace tres años

Vas a citar un resultado que tienes en un PDF de prepublicación descargado hace tres años. ¿Qué haces antes?

- **A.** Lo cito tal cual, porque estar en un repositorio conocido implica revisión por pares.
- **B.** Elimino de mi base cualquier fe de erratas con título parecido, para no duplicar.
- **C.** Compruebo si hay versión de registro y si el resultado cambió o fue corregido.
- **D.** Lo descarto, porque una prepublicación nunca puede citarse en un trabajo.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Se puede terminar atribuyendo a los autores algo que ellos mismos corrigieron. La B es peligrosa: deduplicar por parecido de títulos puede borrar justamente la corrección.

📖 Repasa: [B06C01 · Búsqueda bibliográfica y fuentes](B06C01-busqueda-bibliografica-y-fuentes.md)

</details>

## 3. La excepción

Un asistente con RAG responde que «la prórroga se concede siempre». El reglamento dice eso en un párrafo y añade la excepción en el siguiente, pero el corte por caracteres los dejó en fragmentos distintos. ¿Dónde está la causa principal?

- **A.** En el MRR, que por definición obliga a recuperar un solo fragmento.
- **B.** En la fragmentación, que separó una regla de su excepción.
- **C.** En la falta de permisos, que impide leer documentos derogados.
- **D.** En la redacción de la respuesta final, que debería ser más fluida.

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Ningún fragmento contenía la norma completa, y por eso en textos normativos no conviene cortar por caracteres. La D es engañosa: una respuesta fluida puede ocultar que el pasaje correcto nunca llegó.

📖 Repasa: [B06C02 · RAG y fragmentación](B06C02-rag-y-fragmentacion.md)

</details>

## 4. Cómo sé que mejoró

Cambiaste la base vectorial de tu sistema RAG y quieres saber si recupera mejor. ¿Qué necesitas?

- **A.** Una tabla de consultas con sus fragmentos relevantes, marcada sin mirar lo que devuelve el sistema.
- **B.** Leer varias respuestas finales del sistema nuevo y decidir si se ven mejor que antes.
- **C.** Marcar como relevantes los tres primeros resultados del nuevo buscador y calcular recall@3.
- **D.** Comparar únicamente la media global, porque si sube ninguna consulta pudo empeorar.

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Sin juicios de relevancia independientes no hay forma de calcular recall, precisión o MRR con sentido. La C hace circular la evaluación: el sistema se califica con sus propias respuestas.

📖 Repasa: [B06C02 · RAG y fragmentación](B06C02-rag-y-fragmentacion.md)

</details>

## 5. ¿Se contradicen?

Tu grafo contiene dos enunciados: «la técnica mejora la retención en principiantes» y «la técnica empeora la retención en expertos». ¿Qué haces?

- **A.** Encadenarlos para inferir que la técnica no tiene ningún efecto.
- **B.** Conservar ambos con su calificador de población, porque son compatibles.
- **C.** Borrar el que tenga la muestra más pequeña, porque se contradicen de forma directa.
- **D.** Fusionarlos en una sola arista que diga «la evidencia es mixta».

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Hay contradicción solo si ambos hablan de lo mismo bajo las mismas condiciones. La D es tentadora, pero elimina los calificadores, que aquí son lo más informativo.

📖 Repasa: [B06C03 · Grafos y gestión de contradicciones](B06C03-grafos-y-gestion-de-contradicciones.md)

</details>

## 6. La arista superada

Aparece un estudio mejor que obliga a retirar una arista de tu grafo. ¿Cómo se registra?

- **A.** Se cambia su verbo por uno de texto libre que suene menos categórico.
- **B.** Se sobrescribe con el resultado nuevo, manteniendo la fuente anterior como respaldo.
- **C.** Se marca como retirada, conservando su contenido, la fecha y el motivo.
- **D.** Se borra la fila, para que ninguna consulta futura pueda encontrarla.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** El registro de cambios permite saber por qué se cambió y revisarlo si llega un tercer estudio. La D pierde esa razón, y la B deja una afirmación atribuida a una fuente que no la contiene.

📖 Repasa: [B06C03 · Grafos y gestión de contradicciones](B06C03-grafos-y-gestion-de-contradicciones.md)

</details>

## 7. ¿Quién escribió esto?

Seis meses después abres la ficha de un artículo y encuentras un párrafo sin comillas ni marcas. Puede ser una cita, tu paráfrasis o un resumen generado por IA. ¿Qué habría evitado el problema?

- **A.** Distinguir en la nota cita, paráfrasis y comentario, y registrar quién o qué produjo el texto.
- **B.** Guardar el PDF en la biblioteca, porque lo que está ahí se da por leído.
- **C.** Escribir la bibliografía a mano en cada manuscrito, copiándola de otros artículos.
- **D.** Elegir un gestor de referencias con más funciones de importación automática.

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Sin esa distinción es imposible saber de quién es la frase, con riesgo de error o de plagio involuntario. La D mejora la entrada de obras, pero no resuelve la procedencia de una nota.

📖 Repasa: [B06C04 · Gestión de referencias y notas](B06C04-gestion-de-referencias-y-notas.md)

</details>

## 8. La frase que creció

Tu nota decía «mejoró la prueba a la semana en estudiantes de primer año». Tras tres reescrituras, el manuscrito dice «mejora el aprendizaje». ¿Qué error es?

- **A.** Se deduplicaron dos obras distintas por su título.
- **B.** Se perdieron las condiciones de población, medida y plazo.
- **C.** Se confundió una fuente secundaria con una primaria.
- **D.** Se perdió la clave de cita que resuelve a la entrada correcta.

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Cada reescritura quitó un calificador hasta dejar una afirmación más general que el estudio. La D puede ocurrir también, pero no explica que haya cambiado lo que se afirma.

📖 Repasa: [B06C04 · Gestión de referencias y notas](B06C04-gestion-de-referencias-y-notas.md)

</details>

## 9. Resultado o interpretación

Un artículo reporta que el grupo con la aplicación obtuvo 6 puntos más en una prueba de vocabulario (tabla 2) y concluye que «la aplicación motiva a los estudiantes». Nadie midió motivación. ¿Qué anotas en tu ficha?

- **A.** Ambas cosas como resultados, porque las dos aparecen en el artículo publicado.
- **B.** La motivación como afirmación principal, porque es la última frase de la discusión.
- **C.** Ninguna, porque basta con pedirle a un asistente el veredicto sobre el artículo.
- **D.** Los 6 puntos como resultado, y la motivación como interpretación de los autores.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** El resultado se puede señalar en una tabla; la interpretación podría ser falsa aunque los números sean correctos. La B trata el cierre de la discusión como si fuera un hallazgo.

📖 Repasa: [B06C05 · Cómo leer un artículo científico](B06C05-como-leer-un-articulo-cientifico.md)

</details>

## 10. La medida que salió bien

El registro previo de un ensayo fijaba como resultado principal la nota final, que no cambió. El resumen destaca una mejora en «satisfacción». ¿Cómo lo lees?

- **A.** La mejora en satisfacción demuestra un efecto grande, siempre que su valor p sea lo bastante bajo.
- **B.** El ensayo puede citarse desde el resumen como evidencia de que la intervención funciona.
- **C.** El resultado principal declarado fue nulo; la satisfacción es un resultado distinto que no lo reemplaza.
- **D.** El resultado principal es la satisfacción, porque es la medida que los autores destacan en el resumen del artículo.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** La medida principal es la fijada de antemano como criterio de éxito. La D acepta como principal la que salió mejor, y la A confunde significativo con grande.

📖 Repasa: [B06C05 · Cómo leer un artículo científico](B06C05-como-leer-un-articulo-cientifico.md)

</details>

## Cómo leer tu resultado

| Aciertos | Qué hacer |
|:--:|---|
| 9–10 | Buen dominio del bloque. Repasa solo lo que fallaste y sigue adelante. |
| 6–8 | Relee las clases enlazadas en tus fallos, rehace su laboratorio o sus ejercicios y vuelve a intentar esas preguntas otro día. |
| 0–5 | Vuelve al [README del bloque](README.md) y recorre las clases en orden, con sus ejercicios. Repite la autoevaluación después de unos días. |
