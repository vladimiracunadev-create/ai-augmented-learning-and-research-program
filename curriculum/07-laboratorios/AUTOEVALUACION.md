# Autoevaluación · Bloque 07 · Laboratorios

<!-- figura:inicio -->
![Qué clase repasar según la pregunta que falles, bloque 07](../../assets/diagramas/autoevaluaciones/B07.svg)
<!-- figura:fin -->

[← Volver al bloque](README.md) · [Índice de clases](../INDEX.md)

Diez preguntas, unos 15 minutos. Contesta sin mirar las clases y abre cada respuesta solo después de decidir. Si fallas una, el enlace te dice qué repasar.

## 1. En mi máquina funciona

Entregas tu análisis a una colega. El script le corre sin errores, pero obtiene 6,8 donde tú reportaste 7,4. ¿Qué afirmación es correcta?

- **A.** Basta con enviarle una captura de pantalla de tu gráfico para que confirme que coincide.
- **B.** El análisis se reprodujo, porque el criterio de reproducción es que el código termine sin errores de ejecución.
- **C.** El análisis corrió, pero no se reprodujo; hay que comparar entorno, insumos y resultado de referencia.
- **D.** Hay que editar los datos crudos hasta que a ella le salga 7,4 y documentarlo al final.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Un script puede terminar bien y producir otro número. La B es la confusión más habitual, y la A no permite decidir si dos resultados coinciden.

📖 Repasa: [B07C01 · Entorno reproducible](B07C01-entorno-reproducible.md)

</details>

## 2. La persona típica

Cinco personas obtuvieron 50, 52, 54, 56 y 188. ¿Qué resumen describe mejor a la persona típica?

- **A.** El rango posible de la escala, porque contiene a todas las personas.
- **B.** El error estándar de la media, porque mide la dispersión entre personas.
- **C.** La media, 80, porque utiliza la información de las cinco observaciones.
- **D.** La mediana, 54, informando también n y la presencia del valor extremo.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Un valor extremo arrastra la media hasta 80, un puntaje del que nadie está cerca por debajo. La B confunde precisión de la media con dispersión de los datos.

📖 Repasa: [B07C02 · Estadística descriptiva e incertidumbre](B07C02-estadistica-descriptiva-e-incertidumbre.md)

</details>

## 3. Mil estudiantes simulados

Programaste una simulación en la que la tutoría suma 5 puntos a la nota y, al correrla, observas que la tutoría mejora las notas. ¿Qué puedes concluir?

- **A.** Que falta mover parámetros hasta encontrar la combinación donde el efecto sea mayor y reportar esa.
- **B.** Que el modelo se comporta según sus reglas; no aprendiste nada empírico sobre personas.
- **C.** Que la tutoría mejora las notas, porque el patrón se observó en mil estudiantes.
- **D.** Que la conclusión es robusta, siempre que repitas mil veces ese mismo escenario.

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Los datos salieron de tus supuestos, así que no informan sobre el mundo. La D es tentadora, pero repetir el mismo escenario estima la variación por azar y no pone a prueba el supuesto.

📖 Repasa: [B07C03 · Simulación y experimentos controlados](B07C03-simulacion-y-experimentos-controlados.md)

</details>

## 4. El que no rindió

En una planilla de notas, quienes no se presentaron al examen figuran con 0. ¿Qué corresponde hacer?

- **A.** Codificarlos como faltantes mediante una regla en código, sobre una copia, anotando filas afectadas.
- **B.** Pedirle a la IA que devuelva la tabla ya limpia e imputar lo que le parezca evidente.
- **C.** Abrir el archivo crudo, borrar esos ceros a mano y guardar encima con el mismo nombre.
- **D.** Dejar el 0, porque así se conserva el tamaño de la muestra al calcular el promedio.

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Un faltante debe distinguirse de cualquier valor válido, y la transformación debe poder reconstruirse. La C arregla el síntoma destruyendo el dato crudo y la procedencia.

📖 Repasa: [B07C04 · Limpieza y documentación de datos](B07C04-limpieza-y-documentacion-de-datos.md)

</details>

## 5. Dos barras

Un gráfico de barras compara 50 y 55 con el eje vertical empezando en 45, de modo que la segunda barra mide el doble que la primera. ¿Qué problema tiene?

- **A.** Exagera la diferencia: en barras se comparan largos, así que la base debe ser cero.
- **B.** Ninguno, porque todo gráfico debe usar el eje que el programa elige por defecto.
- **C.** Ninguno, siempre que las dos barras se distingan con colores bien contrastados.
- **D.** Que ningún tipo de gráfico, tampoco uno de líneas o puntos, puede partir de un valor distinto de cero.

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Los datos difieren en un 10 % y el dibujo muestra un 100 % más. La D generaliza de más: los gráficos de puntos o de líneas codifican posición y pueden no partir de cero con la escala visible.

📖 Repasa: [B07C05 · Visualización honesta](B07C05-visualizacion-honesta.md)

</details>

## 6. La barra de error

Recibes una figura con medias de dos grupos y barras de error sin ninguna leyenda. ¿Qué pides primero?

- **A.** Que se reemplacen por error estándar, porque siempre es la medida de dispersión.
- **B.** Que el pie diga qué representan esas barras y con cuántos casos se calcularon.
- **C.** Que el título declare que la intervención causó la diferencia entre los grupos.
- **D.** Que se recorte la serie para que comience en el mes de peor desempeño.

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Desviación estándar, error estándar e intervalo se ven igual y significan cosas distintas. La A es un error: el error estándar describe la precisión de la media y encoge con n.

📖 Repasa: [B07C05 · Visualización honesta](B07C05-visualizacion-honesta.md)

</details>

## 7. La contraseña

Incluiste por error una contraseña en un commit. Te das cuenta una semana después y agregas el archivo a `.gitignore`. ¿Qué es cierto?

- **A.** La contraseña desaparece cuando haces el siguiente commit con un mensaje descriptivo.
- **B.** La contraseña sigue en el historial; `.gitignore` solo afecta a archivos que aún no se siguen.
- **C.** La contraseña queda protegida si además renombras el archivo a `final_v3`.
- **D.** La contraseña quedó eliminada de todos los commits en el momento de agregar la regla.

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Un commit conserva el contenido que registró, y excluir después no lo borra. La D es la creencia peligrosa, porque da por resuelta una exposición que sigue vigente.

📖 Repasa: [B07C06 · Control de versiones para investigación](B07C06-control-de-versiones-para-investigacion.md)

</details>

## 8. Lo que se envió

Hoy envías un informe a una revista y sabes que en seis meses te pedirán reproducir sus cifras. ¿Qué conviene hacer?

- **A.** Crear una rama llamada `final` y seguir agregando en ella los cambios posteriores.
- **B.** Esperar a fin de mes y registrar todos los cambios juntos en un único commit.
- **C.** Guardar una copia llamada `informe_definitivo` en una carpeta sincronizada en la nube.
- **D.** Crear una etiqueta, como `informe-v1`, sobre el commit que produjo lo enviado.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** La etiqueta fija el estado exacto con el que se generó el documento. La A es la tentadora, pero una rama se mueve con cada commit nuevo.

📖 Repasa: [B07C06 · Control de versiones para investigación](B07C06-control-de-versiones-para-investigacion.md)

</details>

## 9. p = 0,30

Un estudio con 12 personas por grupo obtiene p = 0,30 y un intervalo de confianza del 95 % para la diferencia de −4 a 13 puntos. Diez puntos sería una mejora importante. ¿Qué concluyes?

- **A.** Que se demostró que la intervención no tiene efecto, porque p es mayor que 0,05.
- **B.** Que hay un 30 % de probabilidad de que la hipótesis nula sea verdadera.
- **C.** Que el estudio no permite decidir: es compatible con ningún efecto y con uno importante.
- **D.** Que el 95 % de las personas cambia su nota entre −4 y 13 puntos.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Un intervalo ancho que incluye el cero significa que no sabes. La A confunde ausencia de significación con ausencia de efecto, y la D atribuye a personas un intervalo que habla de la diferencia entre medias.

📖 Repasa: [B07C07 · Estadística inferencial](B07C07-estadistica-inferencial.md)

</details>

## 10. p = 0,0001

Con 50 000 participantes, una app mejora la nota en 0,4 puntos sobre 100, con p = 0,0001. El comunicado anuncia «un efecto enorme». ¿Qué respondes?

- **A.** Que hay una probabilidad de 0,0001 de que el resultado se deba únicamente al azar.
- **B.** Que se cometió con seguridad un error tipo II, porque la muestra es demasiado grande.
- **C.** Que p no mide magnitud: con muestras grandes, una diferencia mínima da un p diminuto.
- **D.** Que el comunicado acierta, porque cuanto menor es p, mayor es el tamaño del efecto.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** La magnitud se informa en unidades originales o con un tamaño de efecto. La A es tentadora, pero el cálculo de p ya supone que solo actúa el azar.

📖 Repasa: [B07C07 · Estadística inferencial](B07C07-estadistica-inferencial.md)

</details>

## Cómo leer tu resultado

| Aciertos | Qué hacer |
|:--:|---|
| 9–10 | Buen dominio del bloque. Repasa solo lo que fallaste y sigue adelante. |
| 6–8 | Relee las clases enlazadas en tus fallos, rehace su laboratorio o sus ejercicios y vuelve a intentar esas preguntas otro día. |
| 0–5 | Vuelve al [README del bloque](README.md) y recorre las clases en orden, con sus ejercicios. Repite la autoevaluación después de unos días. |
