# Autoevaluación · Bloque 37 · Herramientas de análisis

<!-- figura:inicio -->
![Qué clase repasar según la pregunta que falles, bloque 37](../../assets/diagramas/autoevaluaciones/B37.svg)
<!-- figura:fin -->

[← Volver al bloque](README.md) · [Índice de clases](../INDEX.md)

Diez preguntas, unos 15 minutos. Contesta sin mirar las clases y abre cada respuesta solo después de decidir. Si fallas una, el enlace te dice qué repasar.

## 1. Diez filas que eran catorce

Tienes una encuesta con una fila por persona y la unes, por carrera, con un catálogo que debería decir a qué facultad pertenece cada una. Pasas de 10 filas a 14, sin ningún mensaje de error. ¿Qué corresponde hacer?

- **A.** Aplicar `drop_duplicates()` sobre el resultado hasta que vuelvan a quedar diez filas, y seguir con el análisis.
- **B.** Cambiar la unión a `how="outer"`, para asegurar que ninguna persona ni ninguna carrera quede fuera.
- **C.** Encontrar la clave repetida en el catálogo, decidir cuál fila vale y unir con `validate="many_to_one"`.
- **D.** Seguir adelante, porque pandas habría lanzado un error si la unión estuviera mal hecha.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Una clave repetida a la derecha multiplica personas, y `validate="many_to_one"` detiene la unión cuando eso ocurre. La A hace cuadrar el número sin resolver la causa, y la D confunde que el código corra con que sea correcto.

📖 Repasa: [B37C01 · Python para analizar: pandas y Jupyter](B37C01-pandas-y-jupyter.md)

</details>

## 2. En mi sesión funciona

Tu cuaderno de Jupyter muestra todas las cifras de la tesis y las celdas aparecen numeradas `[7]`, `[3]`, `[12]`. ¿Qué comprobación hace falta antes de entregarlo?

- **A.** Reiniciar el kernel, ejecutar todas las celdas de arriba abajo y verificar que termina y da las mismas cifras.
- **B.** Guardar el cuaderno con las salidas visibles, que son la prueba de que el código produjo esos resultados.
- **C.** Reordenar a mano los números de ejecución para que se lean en secuencia.
- **D.** Volver a ejecutar solo la última celda, que es la que contiene la tabla de resultados.

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Los números salteados delatan estado oculto: lo que se ve pudo no producirse leyendo de arriba abajo. Las salidas guardadas y la última celda pueden depender de variables que solo existen en tu memoria.

📖 Repasa: [B37C01 · Python para analizar: pandas y Jupyter](B37C01-pandas-y-jupyter.md)

</details>

## 3. El −99

La secretaría te entrega un CSV de notas y avisa que −99 significa «no rindió». Vas a analizarlo en R. ¿Cuál es el tratamiento correcto?

- **A.** Reemplazar cada −99 por 0, para que ninguna función devuelva `NA`.
- **B.** Cargar el archivo tal cual y escribir `na.rm = TRUE` en cada llamada a `mean()`.
- **C.** Borrar esas filas en una planilla antes de cargar y guardar el resultado como `datos_corregidos.csv`.
- **D.** Declarar `"-99"` en `na.strings` al cargar y contar cuántos ausentes quedan.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Un −99 es un número hasta que declares lo contrario, así que la B lo promediaría igual: `na.rm` solo omite lo que ya es `NA`. La A inventa notas y la C deja una edición manual sin rastro.

📖 Repasa: [B37C02 · R para investigar](B37C02-r-para-investigar.md)

</details>

## 4. El n del modelo

Ajustas `lm(puntaje ~ horas + ingreso, data = d)` con una tabla de 250 personas. `ingreso` tiene 60 ausentes y las otras variables, ninguno. Con el comportamiento habitual, ¿qué informas?

- **A.** n = 250, porque es el número de personas que participaron y están en la tabla.
- **B.** n = 190, con una descripción de las 60 personas excluidas y del sesgo que eso puede introducir.
- **C.** n = 250 para `horas` y n = 190 para `ingreso`, porque cada coeficiente usa los datos que tiene disponibles.
- **D.** Ningún n, porque `lm` no puede ajustarse mientras una de las variables tenga valores `NA`.

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** `lm` excluye las filas con `NA` en cualquier variable del modelo, lo que se comprueba con `nobs(modelo)`. La A informa el n de la tabla en vez del n del modelo.

📖 Repasa: [B37C02 · R para investigar](B37C02-r-para-investigar.md)

</details>

## 5. Ana y Luis

Ana tiene un 7 y fue a tres tutorías; Luis tiene un 4 y fue a una. Unes la tabla de estudiantes con la de sesiones mediante un `JOIN` y pides `AVG(nota)`. ¿Qué obtienes y qué significa?

- **A.** 5,5: la nota media de las dos personas, porque `AVG` reconoce que la nota de Ana es una sola.
- **B.** 7: la nota de quien más asistió, que es la primera coincidencia que encuentra la unión.
- **C.** 6,25: un promedio en que cada persona pesa según sus sesiones, y no la media por estudiante.
- **D.** Un error, porque SQL no permite calcular promedios después de unir tablas de distinto grano.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Después de unir, el grano es la sesión: (7 + 7 + 7 + 4) / 4 = 6,25. Para la media por persona, que es 5,5, hay que trabajar con una fila por estudiante. No hay error ni aviso, y por eso es peligroso.

📖 Repasa: [B37C03 · SQL para investigar](B37C03-sql-para-investigar.md)

</details>

## 6. Noventa y tres declarados

Tu script consulta una API, corre sin errores y deja una tabla de 40 filas. La respuesta del servicio declara `total-results: 93`. ¿Qué haces?

- **A.** Recorrer las páginas siguientes, con pausa y tope, y comprobar que descargados e identificadores únicos cuadran con lo declarado.
- **B.** Informar 40 registros, que es lo que la API decidió entregar para esos filtros.
- **C.** Lanzar todas las peticiones en paralelo y sin pausa, para terminar antes de que cambie el total.
- **D.** Pasar a raspar el buscador del sitio, porque una respuesta incompleta muestra que la API no sirve.

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** La API entrega por páginas: la primera respuesta no es el universo. La C ignora los límites del servicio y la D salta a un peldaño peor cuando el actual funciona.

📖 Repasa: [B37C04 · Obtener datos: APIs y web scraping](B37C04-apis-y-web-scraping.md)

</details>

## 7. No lo prohíbe

Quieres raspar comentarios de un foro. Su `robots.txt` no excluye esas rutas, pero sus términos de uso prohíben el acceso automatizado y muchas personas escriben con su nombre. ¿Qué es correcto?

- **A.** Puedes hacerlo, porque lo que `robots.txt` no prohíbe queda autorizado.
- **B.** Puedes hacerlo si pones una pausa larga entre peticiones, de modo que no cargues el servidor.
- **C.** Puedes hacerlo, porque los comentarios están a la vista y por eso dejan de ser datos personales.
- **D.** No corresponde así: hay que pedir autorización, usar otra fuente o cambiar de método, y pasar por ética.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** El propio RFC 9309 dice que sus reglas no son una autorización de acceso. Ir despacio reduce la carga, pero no da el permiso, y los comentarios con nombre siguen siendo datos personales aunque sean visibles.

📖 Repasa: [B37C04 · Obtener datos: APIs y web scraping](B37C04-apis-y-web-scraping.md)

</details>

## 8. Seis y seis

En 12 respuestas, una persona marca 6 como «problema con quien dirige» y tu diccionario también marca 6. Al cruzar caso por caso, coinciden en 3 de esos 6. ¿Qué puedes concluir?

- **A.** El método queda validado, porque reproduce exactamente la proporción obtenida por lectura.
- **B.** Precisión y exhaustividad son 0,50: falsos positivos y falsos negativos se cancelaron en el total.
- **C.** La precisión es 1,00, puesto que el diccionario no marcó más respuestas que la persona.
- **D.** Basta agregar palabras sacadas de los falsos negativos e informar el nuevo acierto sobre estas mismas 12.

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Hay 3 verdaderos positivos, 3 falsos positivos y 3 falsos negativos, así que ambas medidas dan 3/6. Comparar totales oculta esos errores, y la D evalúa la regla con los mismos textos con que se eligió.

📖 Repasa: [B37C05 · Análisis de texto](B37C05-analisis-de-texto.md)

</details>

## 9. La capital casi negra

Coloreas comunas por número de casos de una enfermedad y la capital regional sale como la más oscura: tiene 533 casos y 410.000 habitantes. Quieres comparar el riesgo entre comunas. ¿Qué corresponde?

- **A.** Mantener los casos absolutos y concluir que la capital es el foco, porque ahí está la mayor cantidad.
- **B.** Probar varios métodos de clasificación y publicar, sin mencionar los demás, el que haga más visible el hallazgo.
- **C.** Mapear casos por habitante, declarar método y cortes, y mostrar el numerador en las comunas pequeñas.
- **D.** Proyectar la capa en EPSG:3857, que corrige el efecto del tamaño de cada comuna sobre el color.

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Un mapa de casos absolutos repite en buena parte el mapa de población; para riesgo se usa una tasa, y con poca población esa tasa puede moverse mucho por pocos casos. La D no normaliza nada, y EPSG:3857 además distorsiona áreas.

📖 Repasa: [B37C06 · Mapas y datos espaciales](B37C06-mapas-y-datos-espaciales.md)

</details>

## 10. El taller fue mejor

Tu informe en Quarto calcula la diferencia de medias con código en línea y, a continuación, dice en texto escrito por ti: «El grupo del taller obtuvo mejores notas». Corriges los datos y ahora el grupo control tiene la media más alta. ¿Qué pasa al renderizar?

- **A.** El render falla, porque Quarto detecta que la frase contradice el resultado calculado.
- **B.** Quarto reescribe la frase para que coincida con el nuevo signo de la diferencia.
- **C.** La diferencia conserva el valor anterior hasta que edites a mano el bloque de código, aunque no uses `cache` ni `freeze`.
- **D.** El informe se genera con la diferencia negativa y la frase vieja; un `assert dif > 0` lo habría detenido.

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Quarto actualiza lo que se calcula y no revisa lo que escribiste. Una interpretación que depende del signo se protege generándola desde el dato o con un `assert` que obligue a releer.

📖 Repasa: [B37C07 · Informes reproducibles con Quarto](B37C07-informes-reproducibles-con-quarto.md)

</details>

## Cómo leer tu resultado

| Aciertos | Qué hacer |
|:--:|---|
| 9–10 | Buen dominio del bloque. Repasa solo lo que fallaste y sigue adelante. |
| 6–8 | Relee las clases enlazadas en tus fallos, rehace su laboratorio o sus ejercicios y vuelve a intentar esas preguntas otro día. |
| 0–5 | Vuelve al [README del bloque](README.md) y recorre las clases en orden, con sus ejercicios. Repite la autoevaluación después de unos días. |
