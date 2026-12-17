<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C01 · Python para analizar: pandas y Jupyter](B37C01-pandas-y-jupyter.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C03 · SQL para investigar →](B37C03-sql-para-investigar.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B37C02 — R para investigar

Bloque: Herramientas de análisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Escribir en R un análisis corto, desde la carga hasta la comparación de dos grupos, y entregarlo de modo que otra persona pueda ejecutarlo y auditarlo.

## Concepto y glosario
R es un lenguaje de programación y un entorno para computación estadística y gráficos, libre y gratuito. Se trabaja escribiendo instrucciones en un **script** (un archivo `.R`) que R ejecuta línea por línea.

Glosario mínimo: **data frame** (una tabla: columnas con nombre, una fila por observación), **vector** (una serie de valores del mismo tipo; cada columna lo es), **factor** (una variable categórica con niveles definidos, como `presencial` y `distancia`), **NA** (la marca de valor ausente), **paquete** (extensión que instalas para agregar funciones), **CRAN** (el repositorio oficial de paquetes), **RStudio** (un programa para escribir y ejecutar R con comodidad; R es el lenguaje, RStudio la ventana).

**En palabras sencillas:** explica a alguien que usa SPSS con menús qué diferencia hay entre hacer clic en «prueba t» y dejar escrita la línea que la calcula. Anota qué puede revisar su profesora guía en cada caso.

## Laboratorio guiado
Antes de ejecutar el ejemplo, predice qué promedio de notas obtendrías si el código −99 («no rindió») entrara como una nota más. Ejecuta el script, compara con tu predicción y cambia la línea de carga para provocar el error a propósito.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Cuatro pasos de un análisis en R: declarar los códigos de ausencia al cargar, revisar la tabla, comparar los grupos con t de Welch y registrar versiones con sessionInfo](../../assets/diagramas/clases/B37C02.svg)

## Caso de apertura

Camilo, tesista ficticio de educación, compara la nota final de una asignatura dictada en modalidad presencial y a distancia. La secretaría le entregó un CSV con doce estudiantes y le advirtió por correo, de pasada, que «los −99 son los que no rindieron». Camilo pide el promedio general en R y obtiene un número negativo, en una escala que va de 1,0 a 7,0.

Esta vez tuvo suerte: el error era tan grande que se veía. Si el código de ausencia hubiera sido un 1 o un 0 en una muestra grande, el promedio habría bajado unas décimas y habría llegado a la defensa. Aprender R para una tesis es, en buena parte, aprender a decirle qué significan tus datos antes de pedirle un resultado.

> 💡 **Ejemplo breve.** Once notas válidas promedian 5,53. Agrega un solo −99 como si fuera una nota y el promedio de los doce valores pasa a −3,18. El cálculo está bien hecho; la carga estaba mal.

## Conceptos clave en detalle

**Asignación.** Guardar un valor con un nombre. *Definición operacional:* `notas <- c(5.8, 6.1)` crea un vector; `<-` se lee «recibe». *Contraejemplo:* escribir `c(5,8, 6,1)` con coma decimal; en R eso son cuatro números.

**NA y códigos de ausencia.** `NA` es «no hay valor»; un −99 es un número hasta que declares lo contrario. *Definición operacional:* los códigos se declaran al cargar con `na.strings`; `mean()` con algún `NA` devuelve `NA` hasta que escribes `na.rm = TRUE`. *Contraejemplo:* reemplazar los ausentes por 0 para que «no moleste el NA».

**Fórmula.** La notación `y ~ x`, «y en función de x». *Definición operacional:* `t.test(nota ~ modalidad, data = datos)` compara la nota entre modalidades. *Contraejemplo:* leer la virgulilla como «causa»: es sintaxis, no diseño.

**Sesión limpia.** Ejecutar el script en un R recién abierto. *Definición operacional:* `Rscript analisis.R` corre de principio a fin. *Contraejemplo:* un script que funciona porque RStudio restauró un objeto que creaste ayer en la consola.

## Desarrollo

### Instalar y ubicarse

R se descarga de [r-project.org](https://www.r-project.org/), que enlaza a CRAN, con versiones para Windows, macOS y Linux. RStudio se instala después y es opcional. El ejemplo de esta clase usa solo funciones que vienen con R: no necesitas paquetes. Guárdalo como `analisis.R` y ejecútalo con `Rscript analisis.R` o, en RStudio, con el botón *Source*.

> **Nota sobre este material.** En el computador donde se escribió esta clase no había R instalado, así que **el código R de esta página no se ejecutó al escribirla** y no se muestra ninguna salida de R. Las cifras con que debes comparar se calcularon por separado con Python (numpy y scipy) sobre los mismos datos.

### Dos maneras de escribir lo mismo

**R base** es lo que trae la instalación. El **tidyverse** es una familia de paquetes con una gramática común, presentada por Wickham y colaboradores (2019). Encontrarás ambos en internet y en lo que te responda una IA.

| Quieres | R base | tidyverse |
|---|---|---|
| Leer un CSV | `read.csv("notas.csv")` | `readr::read_csv("notas.csv")` |
| Filtrar filas | `subset(d, horas > 5)` | `dplyr::filter(d, horas > 5)` |
| Media por grupo | `aggregate(nota ~ g, d, mean)` | `dplyr::summarise(d, m = mean(nota), .by = g)` |
| Unir tablas | `merge(a, b, by = "id")` | `dplyr::left_join(a, b, by = "id")` |

Elige uno y sé consistente. Ojo con la última fila: `merge` sin más argumentos conserva solo las filas con pareja en ambas tablas, y `left_join` conserva todas las de la primera. Cuenta filas antes y después, como en [B37C01](B37C01-pandas-y-jupyter.md).

### Del método a la función

Qué prueba corresponde se decide con [B07C07](../07-laboratorios/B07C07-estadistica-inferencial.md) y el bloque 31; R solo la ejecuta. Dos medias: `t.test(y ~ g)`, que por defecto hace la versión de Welch. Regresión lineal: `lm(y ~ x1 + x2)` ([B31C01](../31-estadistica-aplicada/B31C01-regresion-lineal.md)). Logística: `glm(y ~ x, family = binomial)` ([B31C02](../31-estadistica-aplicada/B31C02-regresion-logistica.md)). Antes de informar, abre `?t.test` o la ayuda que corresponda: en los valores por defecto se esconden decisiones que no sabías que tomaste.

Si le preguntas a una IA, dale el error, tu versión de R y cinco filas inventadas. Y un paquete que ella nombre puede no existir: búscalo en CRAN antes de instalar nada.

### Versiones: lo que otra persona necesita

Termina siempre tu script con `sessionInfo()`, que imprime la versión de R y de los paquetes cargados. Si usas paquetes externos, `renv` registra sus versiones en un archivo `renv.lock` desde el que otra persona puede restaurarlas.

## Ejemplo trabajado paso a paso

El caso de Camilo, con doce estudiantes ficticios.

1. **Escribir lo que esperas.** Doce filas, once notas válidas entre 1,0 y 7,0, dos modalidades.
2. **Predecir.** Anota qué grupo crees que tendrá mayor promedio mirando los datos.
3. **Escribir el script.** Guarda esto como `analisis.R` (recuerda: no se ejecutó al escribir la clase).

   ```r
   # Datos ficticios. -99 significa "no rindió", según la secretaría.
   texto <- "id,modalidad,nota
   E01,presencial,5.8
   E02,presencial,6.1
   E03,presencial,5.2
   E04,presencial,6.4
   E05,presencial,5.6
   E06,presencial,5.9
   E07,distancia,4.9
   E08,distancia,5.4
   E09,distancia,4.6
   E10,distancia,5.8
   E11,distancia,5.1
   E12,distancia,-99"

   # 1. Cargar declarando el código de ausencia
   datos <- read.csv(text = texto, na.strings = c("", "-99"))
   datos$modalidad <- factor(datos$modalidad)

   # 2. Revisar antes de calcular; si algo no se cumple, el script se detiene
   str(datos)
   stopifnot(
     nrow(datos) == 12,
     !anyDuplicated(datos$id),
     sum(is.na(datos$nota)) == 1,
     all(datos$nota >= 1 & datos$nota <= 7, na.rm = TRUE)
   )

   # 3. Ver qué hace un NA
   print(mean(datos$nota))
   print(mean(datos$nota, na.rm = TRUE))

   # 4. Describir por grupo, con n
   validos <- subset(datos, !is.na(nota))
   resumen <- aggregate(
     nota ~ modalidad, data = validos,
     FUN = function(x) c(n = length(x), media = mean(x), de = sd(x))
   )
   print(resumen)

   # 5. Comparar (Welch es el comportamiento por defecto de t.test)
   prueba <- t.test(nota ~ modalidad, data = validos)
   print(prueba)

   # 6. Dejar registrado con qué se hizo
   print(sessionInfo())
   ```

4. **Ejecutar.** `Rscript analisis.R`. Si `stopifnot` detiene el script, lee qué condición falló antes de tocar nada.
5. **Cotejar.** Estas son las cifras calculadas con Python sobre los mismos datos; tu salida de R debería coincidir salvo redondeo y formato.

   | Cantidad | Valor esperado |
   |---|---|
   | `mean(datos$nota)` | `NA` (por definición, hay un ausente) |
   | Media con `na.rm = TRUE` | 5,527 |
   | Presencial | n = 6, media 5,833, DE 0,413 |
   | Distancia | n = 5, media 5,160, DE 0,462 |
   | Diferencia, distancia menos presencial | −0,673 |
   | t de Welch | −2,526, con 8,20 grados de libertad |
   | Valor p bilateral | 0,035 |
   | IC 95% de la diferencia | −1,285 a −0,061 |

6. **Fijarse en la dirección.** R ordena los niveles de un factor alfabéticamente, así que `distancia` va primero y la diferencia que prueba es distancia menos presencial. Por eso t es negativo. Si quieres otro orden, decláralo con `factor(x, levels = c("presencial", "distancia"))`; el signo se invierte y la conclusión no.
7. **Provocar el error.** Quita `"-99"` de `na.strings` y vuelve a ejecutar. El script debe detenerse en `stopifnot`, porque ya no hay ningún NA y hay una nota fuera de escala. Sin esa comprobación, el promedio general habría sido −3,18.
8. **Redactar.** «De 12 estudiantes (datos ficticios), 11 rindieron. Quienes cursaron a distancia promediaron 5,16 (n = 5; DE = 0,46) y quienes cursaron en modalidad presencial, 5,83 (n = 6; DE = 0,41); diferencia −0,67 (IC 95%: −1,29 a −0,06; t de Welch = −2,53, gl = 8,2, p = 0,035). La modalidad no fue asignada al azar y una persona de la modalidad a distancia no rindió».

## Qué sostiene la evidencia y qué no

Qué hace cada función está establecido por la documentación de R y es comprobable ejecutándola. Dejar el análisis escrito y hacer explícitas las dependencias forma parte de las buenas prácticas que proponen Wilson y colaboradores (2017).

No se sigue que un análisis sea correcto por estar en R. Tampoco que `renv` garantice reproducir un resultado: registra paquetes, no tu sistema operativo ni tus datos. Y el ejemplo no dice nada sobre la educación a distancia: las notas fueron inventadas.

## Ejercicios graduados

**Básico.** Un script contiene `edad <- c(21, 23, NA, 25)` y luego `mean(edad)`. ¿Qué devuelve, por qué, y qué escribirías para obtener la media de quienes informaron su edad sin ocultar el ausente?

<details><summary>Solución</summary>

Devuelve `NA`: con un valor desconocido, la media de los cuatro es desconocida. Se escribe `sum(is.na(edad))` para ver cuántos faltan (1) y `mean(edad, na.rm = TRUE)` para la media de los tres que hay, que es 23. En el informe: «edad media 23 años (n = 3; un caso sin dato)».

</details>

**Intermedio.** Una compañera ajustó `lm(puntaje ~ horas + ingreso, data = d)` con 250 personas e informa n = 250. La variable `ingreso` tiene 60 ausentes y las otras ninguno. ¿Qué está mal y cómo lo comprueba?

<details><summary>Solución</summary>

Con el comportamiento habitual, `lm` excluye las filas con NA en cualquier variable del modelo: se ajustó con 190. Lo comprueba con `nobs(modelo)`, y en `summary(modelo)` aparece un aviso de observaciones eliminadas. Debe informar 190 y describir a las 60 personas excluidas; si no responder el ingreso se relaciona con el puntaje, el coeficiente puede estar sesgado. Ver [B31C04](../31-estadistica-aplicada/B31C04-datos-faltantes.md).

</details>

**Avanzado.** Recibes este script de una tesis anterior: empieza con `setwd("C:/Users/yo/Desktop/tesis final")`, llama a `install.packages("dplyr")` en la línea 2, lee `datos_corregidos2.csv` y no termina con `sessionInfo()`. Enumera qué impediría que lo ejecutes tú hoy y qué cambiarías.

<details><summary>Solución</summary>

(1) `setwd` con una ruta personal falla en cualquier otro computador: se usan rutas relativas a la carpeta del proyecto. (2) `install.packages` dentro del script instala cada vez y decide por ti la versión: la instalación va en las instrucciones o en `renv.lock`. (3) `datos_corregidos2.csv` sugiere ediciones manuales sin rastro: pide el crudo y las reglas que lo convirtieron en ese archivo. (4) Sin `sessionInfo()` ni `renv.lock`, no sabes con qué versiones se obtuvieron las cifras: si no coinciden, no podrás distinguir un cambio de paquete de un error. Antes de modificar nada, guarda una copia tal como llegó.

</details>

## Errores frecuentes

1. **Cargar sin declarar los códigos de ausencia.** Un −99 o un 999 entra a todos los promedios.
2. **Poner `na.rm = TRUE` sin contar** cuántos faltan y por qué.
3. **Informar el n de la tabla en vez del n del modelo.** `lm` y `glm` descartan filas incompletas.
4. **Trabajar en la consola.** Lo que no está en el script no existe para quien revisa.

## Prueba de autonomía
Te entregan `bienestar.csv` (ficticio), con columnas `id`, `carrera` (tres carreras) y `puntaje` (10 a 50), donde 999 significa «no contestó». Sin IA, escribe en papel o en un archivo el script en R que lo carga, comprueba rango y duplicados, informa cuántas personas no contestaron y entrega n, media y desviación estándar por carrera. Junto a cada bloque de líneas, escribe qué resultado te haría detenerte.

## Producto evaluable
Un script `.R` sobre datos sintéticos o públicos de tu área que se ejecute con `Rscript` de principio a fin, con al menos tres comprobaciones en `stopifnot`, una comparación o modelo con su n efectivo y `sessionInfo()` al final. Acompáñalo de la salida obtenida y de un párrafo de resultados redactado.

## Verificación
- ¿El producto cumple el objetivo «escribir en R un análisis corto y entregarlo de modo que otra persona pueda ejecutarlo y auditarlo»?
- ¿Corre en una sesión limpia, o depende de objetos que quedaron en tu RStudio?
- ¿Puedes explicar sin IA por qué el signo de la diferencia salió como salió?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Trabaja los capítulos sobre transformación de datos de *R for Data Science* (en línea y gratuito, en inglés) y reescribe el ejemplo con dplyr. Comprueba que obtienes exactamente los mismos n, medias y desviaciones que con R base; si no, encuentra por qué. Registra versión de R, versiones de paquetes y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Carga | No declara códigos de ausencia | Los declara y los cuenta | Cita el documento que define cada código |
| Comprobaciones | Ninguna | Rango, duplicados y número de filas | El script se detiene con un mensaje comprensible |
| Análisis | Función copiada sin entender sus defectos | Sabe qué prueba se ejecutó y en qué dirección | Coteja la cifra principal por una segunda vía |
| Informe | Solo valor p | n efectivo, estimación, intervalo y p | Añade el límite que impone el diseño |
| Reproducibilidad | Depende de su computador | Corre con `Rscript` e incluye `sessionInfo()` | Entrega `renv.lock` y otra persona lo restauró |

## Fuentes de apoyo

- R Core Team. *An introduction to R*. CRAN. [https://cran.r-project.org/doc/manuals/r-release/R-intro.html](https://cran.r-project.org/doc/manuals/r-release/R-intro.html) — Manual oficial del lenguaje; en inglés.
- Wickham, H. et al. (2019). *Welcome to the tidyverse*. Journal of Open Source Software, 4(43). [https://doi.org/10.21105/joss.01686](https://doi.org/10.21105/joss.01686) — Qué es el tidyverse, contado por quienes lo mantienen.
- *R for Data Science* (2.ª edición). Libro en línea. [https://r4ds.hadley.nz/](https://r4ds.hadley.nz/) — Curso de análisis de datos con R y tidyverse, de acceso libre.
- *renv: project environments for R*. Documentación oficial. [https://rstudio.github.io/renv/](https://rstudio.github.io/renv/) — Cómo registrar y restaurar versiones de paquetes (consultada en diciembre de 2026).
- Wilson, G., Bryan, J., Cranston, K., Kitzes, J., Nederbragt, L. y Teal, T. K. (2017). *Good enough practices in scientific computing*. PLOS Computational Biology, 13(6). [https://doi.org/10.1371/journal.pcbi.1005510](https://doi.org/10.1371/journal.pcbi.1005510) — Prácticas mínimas para datos, código y organización de un proyecto.

## Para seguir

- [B07C07 — Estadística inferencial](../07-laboratorios/B07C07-estadistica-inferencial.md): cómo leer la prueba que aquí solo ejecutas.
- [B37C01 — Python para analizar: pandas y Jupyter](B37C01-pandas-y-jupyter.md): el mismo oficio en Python.
- [B37C07 — Informes reproducibles con Quarto](B37C07-informes-reproducibles-con-quarto.md): meter el script dentro del documento.
- [B31C01 — Regresión lineal](../31-estadistica-aplicada/B31C01-regresion-lineal.md): el paso siguiente a comparar dos medias.
- [Solución orientativa de esta clase](../../solutions/B37C02.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C01 · Python para analizar: pandas y Jupyter](B37C01-pandas-y-jupyter.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C03 · SQL para investigar →](B37C03-sql-para-investigar.md) |
<!-- /nav -->
