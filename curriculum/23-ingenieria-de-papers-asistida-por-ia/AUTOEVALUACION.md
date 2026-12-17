# Autoevaluación · Bloque 23 · Ingeniería de papers asistida por IA

<!-- figura:inicio -->
![Qué clase repasar según la pregunta que falles, bloque 23](../../assets/diagramas/autoevaluaciones/B23.svg)
<!-- figura:fin -->

[← Volver al bloque](README.md) · [Índice de clases](../INDEX.md)

Diez preguntas, unos 15 minutos. Contesta sin mirar las clases y abre cada respuesta solo después de decidir. Si fallas una, el enlace te dice qué repasar.

## 1. Una frase en Resultados

En la sección de resultados lees: «El buscador nuevo acertó en 34 de 40 consultas porque entiende mejor la intención del usuario». ¿Qué problema tiene?

- **A.** Da el denominador, que debería reservarse para la discusión
- **B.** Debería ir completa en la sección de métodos
- **C.** Ninguno: todo resultado debe incluir su causa
- **D.** Mezcla un conteo observado con una explicación no contrastada

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Un resultado seguiría siendo verdadero aunque tu teoría fuera falsa. El conteo lo es; el «porque» es interpretación y corresponde a la discusión, junto con explicaciones rivales.

📖 Repasa: [B23C01 · Arquitectura del manuscrito e IMRaD](B23C01-arquitectura-del-manuscrito-e-imrad.md)

</details>

## 2. Pedir ayuda para Métodos

Te falta la sección de métodos y no tienes anotados los parámetros usados. ¿Qué encargo a la IA es seguro?

- **A.** Ordenar en prosa lo que sí está registrado y marcar cada hueco como pendiente
- **B.** Completar la sección con los parámetros habituales en estudios parecidos
- **C.** Inferir los parámetros a partir de los resultados obtenidos
- **D.** Redactar «se evaluó con métricas estándar» para no comprometerse

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** El modelo no puede conocer lo que hiciste: si se le pide rellenar, escribirá lo habitual en el género. El estado `pendiente` convierte el hueco en una tarea visible.

📖 Repasa: [B23C01 · Arquitectura del manuscrito e IMRaD](B23C01-arquitectura-del-manuscrito-e-imrad.md)

</details>

## 3. El DOI abre

Una referencia sugerida por un asistente tiene un DOI que resuelve a un artículo real. ¿Qué falta para darla por verificada?

- **A.** Nada: si resuelve, la referencia está verificada
- **B.** Solo comprobar que la revista esté en primer cuartil
- **C.** Cotejar los metadatos y leer el pasaje que debe sostener tu frase
- **D.** Pedirle al mismo asistente que confirme que es correcta

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Verificar son tres actos: resolver, cotejar y leer. Un DOI puede abrir un artículo sobre otro tema, o uno correcto que no dice lo que le atribuyes.

📖 Repasa: [B23C02 · LaTeX, Markdown, Word y referencias](B23C02-latex-markdown-word-y-referencias.md)

</details>

## 4. Comentarios en el Word

Tu fuente canónica está en Markdown. Tu coautora te devuelve el DOCX exportado con veinte correcciones. ¿Qué haces?

- **A.** Sigues editando el DOCX y el Markdown en paralelo, sincronizándolos a mano
- **B.** Incorporas las correcciones en el Markdown y vuelves a generar los derivados
- **C.** Corriges directamente el PDF final, que es lo que verá la revista
- **D.** Conviertes el PDF a Markdown y lo tomas como nueva fuente

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Las conversiones van en una sola dirección, de la fuente canónica a los derivados. Dos fuentes sincronizadas a mano divergen en cuanto alguien tiene prisa.

📖 Repasa: [B23C02 · LaTeX, Markdown, Word y referencias](B23C02-latex-markdown-word-y-referencias.md)

</details>

## 5. Doce comentarios de revisión

Recibes doce comentarios. El número 1 pide mejorar la redacción de la discusión y el 9 señala que la tabla principal está mal calculada. ¿Por dónde empiezas?

- **A.** Por el 1, porque conviene responder a cada comentario en el mismo orden en que lo envió la revista
- **B.** Por los de estilo, para mostrar avances rápidos al editor
- **C.** Por el que esté redactado en el tono más duro
- **D.** Por el 9, porque corregir un resultado puede invalidar el resto del trabajo

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** El triaje ordena por lo que cada observación amenaza: primero errores en resultados, después insuficiencias, sobreinterpretación, claridad y preferencias. Pulir la discusión antes de recalcular puede ser trabajo perdido.

📖 Repasa: [B23C03 · Revisión editorial, defensa y respuesta a pares](B23C03-revision-editorial-defensa-y-respuesta-a-pares.md)

</details>

## 6. El análisis pedido sale mal

Un revisor pide un análisis adicional. Lo ejecutas y el efecto desaparece en la muestra completa, aunque se mantiene en un subgrupo. ¿Qué respondes?

- **A.** Informas solo el subgrupo, que responde favorablemente a la preocupación
- **B.** Informas el resultado adverso, acotas la conclusión e indicas dónde cambió el texto
- **C.** Escribes que has atendido cuidadosamente todos los comentarios de los revisores, sin entrar en el detalle de este
- **D.** Respondes que tu enfoque original te sigue pareciendo adecuado

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Un punto de respuesta incluye el resultado aunque sea adverso, y la ubicación del cambio. Mostrar solo el subgrupo favorable es selección de resultados, un problema de integridad.

📖 Repasa: [B23C03 · Revisión editorial, defensa y respuesta a pares](B23C03-revision-editorial-defensa-y-respuesta-a-pares.md)

</details>

## 7. Un título para un antes-después

Comparaste la asistencia a controles antes y después de enviar recordatorios por SMS en dos centros rurales, sin grupo de control. ¿Qué título es defendible?

- **A.** Recordatorios por SMS y asistencia a controles en dos centros rurales: estudio antes-después
- **B.** Los recordatorios enviados por SMS reducen de manera importante el ausentismo a controles en la salud rural
- **C.** La salud móvil resuelve el ausentismo
- **D.** Mensajes que curan distancias

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** El título debe ser encontrable sin afirmar más de lo que permite el diseño; el tipo de estudio es el calificador que impide leer causalidad. «Reducen» afirma un efecto que un antes-después sin control no sostiene.

📖 Repasa: [B23C04 · Título, resumen y palabras clave](B23C04-titulo-resumen-y-palabras-clave.md)

</details>

## 8. Recortar el resumen

Tu resumen supera el límite en 40 palabras. ¿Qué es admisible eliminar?

- **A.** El tamaño de la muestra
- **B.** La limitación que cambiaría la interpretación
- **C.** Detalle del procedimiento
- **D.** La magnitud del resultado principal

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Comprimir exige elegir pérdidas. Se puede perder detalle de procedimiento, pero no el diseño, el tamaño muestral, el resultado principal con su magnitud ni la limitación que cambia la lectura.

📖 Repasa: [B23C04 · Título, resumen y palabras clave](B23C04-titulo-resumen-y-palabras-clave.md)

</details>

## 9. Falta una respuesta

Preparas el envío y una coautora no ha contestado el formulario de conflictos de interés. El portal cierra hoy. ¿Qué corresponde?

- **A.** Dejar la declaración como pendiente y no enviar hasta que ella responda
- **B.** Escribir «los autores declaran no tener conflictos», que es la fórmula estándar
- **C.** Pedirle a la IA que lo complete según su perfil público
- **D.** Decidir tú que su consultoría no es relevante y omitirla

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Cada declaración se redacta a partir de una respuesta registrada de la persona que puede confirmarla; si no existe, el campo queda `PENDIENTE` y bloquea el envío. La fórmula estándar puede ser falsa en este caso.

📖 Repasa: [B23C05 · Preparar un envío editorial](B23C05-preparar-un-envio-editorial.md)

</details>

## 10. Después de la aprobación

Todos los coautores aprobaron el paquete ayer. Hoy se te ocurre reescribir dos párrafos de la discusión y subir esa versión. ¿Cuál es el problema?

- **A.** Ninguno, mientras no cambien las tablas
- **B.** Ninguno, si la carta de presentación menciona que escribes bien la discusión
- **C.** Que la discusión solo puede modificarse después de la revisión por pares
- **D.** La versión enviada dejaría de ser la que los coautores aprobaron

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** El paquete se congela, con manifiesto, para que lo enviado sea exactamente lo aprobado. Que las tablas no cambien no basta: una discusión reescrita puede cambiar lo que se concluye.

📖 Repasa: [B23C05 · Preparar un envío editorial](B23C05-preparar-un-envio-editorial.md)

</details>

## Cómo leer tu resultado

| Aciertos | Qué hacer |
|:--:|---|
| 9–10 | Dominas lo central del bloque. Lee la explicación de la que hayas fallado o dudado y sigue adelante. |
| 6–8 | Repasa las clases enlazadas en tus fallos, rehaz uno de sus ejercicios y vuelve a contestar esas preguntas en unos días. |
| 0–5 | Vuelve a recorrer el bloque en orden, empezando por el [README](README.md), haz los ejercicios sin mirar las soluciones y repite la autoevaluación completa después. |
