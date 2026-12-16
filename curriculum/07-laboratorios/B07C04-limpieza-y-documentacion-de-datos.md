<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C03 · Simulación y experimentos controlados](B07C03-simulacion-y-experimentos-controlados.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B07C05 · Visualización honesta →](B07C05-visualizacion-honesta.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B07C04 — Limpieza y documentación de datos

Bloque: Laboratorios · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Transformar datos sin perder procedencia.

## Concepto y glosario
Limpiar datos es transformar un insumo en una versión apta para un análisis determinado; documentar la procedencia es conservar lo necesario para saber de dónde salió cada valor y qué se le hizo.

**En palabras sencillas:** si alguien señala un número de tu tabla final y pregunta «¿y esto de dónde viene?», debes poder caminar hacia atrás hasta el archivo original sin depender de tu memoria.

![Flujo de seis filas crudas a cinco derivadas mediante tres reglas registradas en una bitácora](../../assets/diagramas/clases/B07C04.svg)

## Caso de apertura

Un asistente de investigación recibe las notas de un curso en una planilla y la «ordena» antes de analizarla: borra filas repetidas, rellena celdas vacías con el promedio, corrige un 840 que evidentemente era 84 y reemplaza los −1 por cero. Guarda encima del archivo original. El análisis sale limpio y el promedio se publica en un informe interno.

Meses después, una docente reclama que le faltan estudiantes. Algunas de las filas «repetidas» eran dos personas distintas con la misma nota el mismo día. Ya nadie puede saber cuántas. Lo grave es que esas decisiones fueron silenciosas e irreversibles. La pregunta de esta clase es cómo tomar esas mismas decisiones, porque hay que tomarlas, de modo que otra persona pueda verlas, discutirlas y deshacerlas.

## Conceptos clave en detalle

**Dato crudo.** La versión tal como fue recibida. *Definición operacional:* un archivo de solo lectura, con fecha de recepción, origen y huella anotados. *Contraejemplo:* `datos_originales_corregido.csv` no es crudo, por mucho que su nombre lo sugiera.

**Procedencia.** Cadena que une un valor final con su origen. *Definición operacional:* dado un valor de la tabla analítica, puedes identificar la fila de origen y las reglas que se le aplicaron. *Contraejemplo:* saber que «los datos vienen de secretaría» identifica una fuente y no permite reconstruir ningún valor.

**Regla de transformación.** Instrucción que convierte valores de entrada en valores de salida. *Definición operacional:* tiene identificador, condición, acción, justificación y número de filas afectadas. *Contraejemplo:* «se corrigieron errores evidentes»; no dice cuáles ni con qué criterio.

**Valor faltante.** Ausencia de un valor para una variable que debería o podría tenerlo. *Definición operacional:* se codifica de una forma única y distinguible de cualquier valor válido, con su motivo cuando se conoce. *Contraejemplo:* usar 0 para «no rindió»: el promedio lo tratará como una nota real.

## Desarrollo

### La regla de una sola dirección

El flujo seguro tiene tres capas y los datos solo avanzan.

```mermaid
flowchart LR
    A[crudo/ solo lectura] -->|script con reglas R1..Rn| B[derivado/ se puede borrar]
    B -->|script de análisis| C[resultados/]
    A -.-> D[diccionario de datos]
    B -.-> E[bitácora: regla, fila, motivo]
```

Nunca se edita hacia la izquierda. Si una regla estaba mal, se corrige el script y se regenera la capa derivada entera. Esto da una prueba simple de que el sistema funciona: debes poder borrar `derivado/` y `resultados/` sin perder nada.

### Cuatro acciones que no son equivalentes

| Acción | Ejemplo | Qué presupone | Qué debes registrar |
|---|---|---|---|
| Normalizar forma | Quitar espacios alrededor de `" 50 "` | Que el espacio no significa nada | La regla |
| Excluir | Quitar un duplicado exacto | Que es el mismo registro dos veces | Filas y evidencia de identidad |
| Marcar faltante | `-1` en minutos pasa a vacío | Que −1 era un código de ausencia | Fuente que lo confirma |
| Sustituir | `840` pasa a `84` | Que sabes cuál era el valor real | Documento contra el cual se verificó |

El riesgo crece hacia abajo. Normalizar rara vez cambia una conclusión; sustituir introduce en los datos una afirmación tuya. La regla práctica: si no puedes verificar el valor correcto contra una fuente, márcalo para revisión y no lo adivines. «Evidentemente era 84» es una hipótesis: también podría ser 40 mal tecleado.

### Forma ordenada

Wickham (2014) propone una convención que ahorra muchos errores: cada variable en una columna, cada observación en una fila y cada tipo de unidad observacional en su propia tabla. Una planilla con columnas `nota_marzo`, `nota_abril`, `nota_mayo` esconde la variable *mes* dentro de los encabezados. Broman y Woo (2018) dan la versión para quien trabaja en hojas de cálculo: fechas en un formato único, una sola cosa por celda, nada de información codificada solo con colores y sin cálculos en el archivo de datos crudos. El color merece atención especial: desaparece al exportar a CSV y con él desaparece el dato.

### Documentar para quien no estuvo

Además del diccionario, un conjunto de datos necesita contestar por qué existe, quién lo produjo, a quiénes incluye y excluye, con qué consentimiento o permiso, y para qué usos no sirve. Gebru et al. (2021) proponen una ficha de este tipo para conjuntos de datos usados en aprendizaje automático, y sus preguntas se trasladan bien a un estudio pequeño. Si hay personas involucradas, conservar el crudo no significa conservarlo en cualquier parte: el acceso, el plazo de retención y la eliminación se rigen por el consentimiento y la normativa aplicable, que debes comprobar en su versión vigente.

## Ejemplo trabajado paso a paso

Datos sintéticos: seis filas con `id`, `fecha`, `minutos` y `nota` (0–100).

1. **Mirar antes de tocar.** Hay espacios en ` 50 `, dos filas idénticas con id `E03`, un `-1` en minutos y una nota de `840`.
2. **Escribir las reglas antes del código.** R0: quitar espacios. R1: excluir filas idénticas en todas las columnas, incluido `id`. R2: `minutos = -1` significa sin registro (según el instructivo ficticio de captura) y pasa a vacío. R3: nota fuera de 0–100 pasa a vacío y va a revisión; no se adivina.
3. **Implementar con biblioteca estándar:**

   ```python
   import csv, io
   crudo = """id,fecha,minutos,nota
   E01,2026-03-02,45,78
   E02,2026-03-02, 50 ,82
   E03,2026-03-03,,91
   E03,2026-03-03,,91
   E04,2026-03-03,-1,66
   E05,2026-03-04,40,840
   """
   filas, bitacora, vistas = [], [], set()
   for f in csv.DictReader(io.StringIO(crudo)):
       f = {k: v.strip() for k, v in f.items()}
       clave = tuple(f.values())
       if clave in vistas:
           bitacora.append((f["id"], "R1 duplicado exacto: se excluye"))
           continue
       vistas.add(clave)
       if f["minutos"] == "-1":
           f["minutos"] = ""
           bitacora.append((f["id"], "R2 minutos -1 = sin registro: a vacío"))
       if not 0 <= float(f["nota"]) <= 100:
           bitacora.append((f["id"], f"R3 nota {f['nota']} fuera de rango: a revisión"))
           f["nota"] = ""
       filas.append(f)
   notas = [float(f["nota"]) for f in filas if f["nota"]]
   print(len(filas), len(notas), sum(notas) / len(notas))
   for b in bitacora: print(*b)
   ```

4. **Leer la salida.** Imprime `5 4 79.25` y tres líneas de bitácora: E03 por R1, E04 por R2, E05 por R3.
5. **Cuadrar las filas.** 6 recibidas − 1 excluida = 5 derivadas. De esas 5, 4 tienen nota utilizable y 1 espera revisión. Si la cuenta no cierra, hay una transformación no registrada.
6. **Medir el efecto de limpiar.** El promedio ingenuo de las seis notas crudas es 1.248/6 = 208, imposible en la escala. El de la tabla derivada es 79,25 con n = 4.
7. **Redactar la nota de datos.** «Se recibieron 6 filas; se excluyó 1 duplicado exacto; 1 nota fuera de rango quedó pendiente de verificación. El promedio, 79,25, se calcula sobre 4 notas».

## Qué sostiene la evidencia y qué no

Las convenciones de datos ordenados (Wickham, 2014) y las recomendaciones para hojas de cálculo (Broman y Woo, 2018) son guías metodológicas publicadas y ampliamente usadas; la documentación estructurada de conjuntos de datos cuenta con propuestas concretas como la de Gebru et al. (2021). Que una transformación registrada en código pueda auditarse y repetirse es, además, comprobable por construcción.

No se sigue que exista una limpieza neutral. Excluir, imputar o conservar un caso dudoso puede cambiar una conclusión, y personas competentes pueden decidir distinto. Tampoco hay un método de imputación correcto en general: depende de por qué faltan los datos, algo que a menudo no puede establecerse solo mirándolos. La documentación no resuelve esas decisiones; las vuelve discutibles.

## Ejercicios graduados

**Básico.** Escribe la entrada de diccionario de datos para una columna llamada `t` que contiene los valores 12, 45, 999, 30.

<details><summary>Solución</summary>

No puede escribirse completa con esa información, y darse cuenta es la mitad del ejercicio. Plantilla: nombre `t` (renombrable a `tiempo_tarea_min` en la capa derivada); significado y unidad **por confirmar**; tipo entero; valores permitidos por confirmar; `999` posible código de faltante, **no confirmado**; origen: archivo y fecha. La acción siguiente es preguntar a quien capturó los datos. Declarar que son minutos sin verificarlo sería inventar metadatos.

</details>

**Intermedio.** En una encuesta, 12 de 80 personas dejaron en blanco «horas de estudio». Un colega propone rellenar con el promedio de las otras 68. Explica qué le ocurre a la media y a la dispersión, y propone qué informar.

<details><summary>Solución</summary>

La media queda igual a la de las 68 observadas, por construcción. La dispersión calculada disminuye artificialmente, porque se agregan 12 valores con desviación cero, y n parece 80 cuando hay 68 mediciones. Informar: resultado sobre 68 casos observados, 12 ausentes (15%), y una comparación de quienes respondieron y quienes no en otras variables disponibles. Si quienes estudian poco prefirieron no contestar, la media observada está sesgada y rellenarla lo oculta.

</details>

**Avanzado.** Recibes dos archivos para unir por `id`: inscripciones con 120 filas y notas con 118. Tras unirlos obtienes 131 filas. Enumera hipótesis y diseña las comprobaciones que dejarías permanentemente en el script.

<details><summary>Solución</summary>

Más filas que en cualquiera de los archivos indica ids repetidos en al menos uno (cada repetición multiplica coincidencias) o, según el tipo de unión, también filas sin pareja que se conservan. Comprobaciones: (1) contar ids únicos en cada archivo y fallar si se esperaba unicidad; (2) listar ids de un lado sin pareja en el otro; (3) normalizar espacios y ceros a la izquierda **antes** de comparar, registrando la regla; (4) afirmar el número esperado de filas después de unir; (5) escribir los casos problemáticos en un archivo de revisión. Aplicar «eliminar duplicados» al resultado hasta que dé 120 es la respuesta incorrecta: hace cuadrar la cifra sin entenderla.

</details>

## Errores frecuentes

1. **Guardar encima del crudo.** Convierte cualquier error de limpieza en permanente.
2. **Usar cero como faltante.** Desplaza medias y proporciones sin dar ninguna señal.
3. **Deduplicar por parecido.** Dos filas iguales en nota y fecha pueden ser dos personas. La identidad se decide con una clave.
4. **Corregir valores «evidentes» sin fuente.** Introduce una suposición con apariencia de dato.
5. **Pedirle a la IA la tabla ya limpia.** Se pierde la procedencia en el mismo paso que debía garantizarla.

## Laboratorio guiado
Copia `datasets/synthetic_learning.csv` a una carpeta de trabajo tuya y altera la copia a propósito: un duplicado exacto, un puntaje de 105 y una celda vacía. Intercambia el archivo con otra persona o déjalo reposar un día. Escribe las reglas, luego el script, y produce tabla derivada, bitácora y diccionario de datos. Verifica que puedes borrar lo derivado y regenerarlo idéntico. Cuando uses una IA, pídele comprobaciones que se te estén escapando antes que código terminado, y registra el aporte humano.

## Autonomía y transferencia
Sin IA: te entregan una planilla de asistencia donde la ausencia se marcó unas veces con celda roja, otras con «A», otras con 0 y otras dejando en blanco. Escribe las reglas de limpieza, di cuáles no puedes decidir sin preguntar y a quién le preguntarías.

## Producto evaluable
Carpeta con crudo intacto, script de limpieza, bitácora con conteos por regla y diccionario de datos.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Conservación del crudo | Modificado | Intacto y separado | Con huella verificada antes de procesar |
| Reglas | Narradas después | Escritas, numeradas y en código | Con justificación y fuente por regla |
| Faltantes | Ceros o mezcla de códigos | Codificación única | Motivos distinguidos y efecto discutido |
| Trazabilidad | No se puede volver atrás | Bitácora con conteos que cuadran | Cualquier valor final se rastrea a su fila |
| Documentación | Solo encabezados | Diccionario completo | Incluye población, permisos y usos no adecuados |

## Fuentes de apoyo

- Wickham, H. (2014). *Tidy data*. Journal of Statistical Software, 59(10). [https://doi.org/10.18637/jss.v059.i10](https://doi.org/10.18637/jss.v059.i10) — Sostiene la forma ordenada de una tabla; lee la definición y los problemas típicos.
- Broman, K. W. y Woo, K. H. (2018). *Data organization in spreadsheets*. The American Statistician, 72(1). [https://doi.org/10.1080/00031305.2017.1375989](https://doi.org/10.1080/00031305.2017.1375989) — Recomendaciones para capturar datos en planillas; útil entero antes del laboratorio.
- Gebru, T. et al. (2021). *Datasheets for datasets*. Communications of the ACM, 64(12). [https://doi.org/10.1145/3458723](https://doi.org/10.1145/3458723) — Base para documentar origen, composición y usos; lee las preguntas de la ficha.

## Para seguir

- [B07C05 — Visualización honesta](B07C05-visualizacion-honesta.md): qué mostrar una vez que la tabla derivada es confiable.
- [B07C01 — Entorno reproducible](B07C01-entorno-reproducible.md): la huella del insumo crudo y el comando que regenera lo derivado.
- [B29C02 — Licencias, derechos, privacidad y permisos](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C02-licencias-derechos-privacidad-y-permisos.md): qué puedes conservar y compartir.
- [Solución orientativa de esta clase](../../solutions/B07C04.md): ábrela solo después de haber intentado por tu cuenta la pregunta de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C03 · Simulación y experimentos controlados](B07C03-simulacion-y-experimentos-controlados.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B07C05 · Visualización honesta →](B07C05-visualizacion-honesta.md) |
<!-- /nav -->
