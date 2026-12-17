<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B36C04 · Adaptar una escala a otro idioma o población](../36-construir-y-validar-instrumentos/B36C04-adaptar-una-escala.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C02 · R para investigar →](B37C02-r-para-investigar.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B37C01 — Python para analizar: pandas y Jupyter

Bloque: Herramientas de análisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Cargar, revisar, unir y resumir los datos de una tesis con pandas y entregar un cuaderno de Jupyter que otra persona pueda ejecutar de principio a fin.

## Concepto y glosario
pandas es una biblioteca de Python para trabajar con tablas: su objeto principal, el `DataFrame`, tiene filas y columnas con nombre. Jupyter es un entorno de **cuadernos**: documentos que mezclan celdas de texto, celdas de código y los resultados de ejecutarlas.

Glosario mínimo: **biblioteca** (código de otras personas que instalas y usas), **columna** o `Series` (una variable de la tabla), **kernel** (el proceso de Python que ejecuta las celdas y guarda en memoria lo que definiste), **unión** o `merge` (juntar dos tablas usando una columna común, llamada **clave**), **NaN** (la marca con que pandas representa un número ausente).

**En palabras sencillas:** explica a alguien que solo ha usado planillas qué gana al escribir «borra los valores mayores que 24» en vez de borrarlos con el mouse. Anota tu respuesta y contrástala con una fuente pertinente.

## Laboratorio guiado
Antes de ejecutar el ejemplo, mira los datos escritos en el script y predice cuántas filas tendrá la tabla después de unirla con el catálogo de carreras. Ejecútalo, compara con tu predicción y luego pásalo a un cuaderno y córrelo de cero.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Una encuesta ficticia de diez filas se une con un catálogo que repite una carrera y pasa a tener catorce; con la comprobación validate, la unión se detiene antes de calcular](../../assets/diagramas/clases/B37C01.svg)

## Caso de apertura

Antonia, estudiante de magíster ficticia, encuestó a estudiantes de tres carreras sobre sus horas de sueño. Antes de comparar por facultad, une sus respuestas con una planilla que dice a qué facultad pertenece cada carrera. El código corre sin errores, la tabla se ve bien y el promedio sale razonable. Lo escribe en su capítulo de resultados.

En la planilla de facultades, Enfermería figuraba dos veces, con dos nombres distintos de la misma facultad. pandas hizo lo que se le pidió: emparejó cada estudiante de Enfermería con las dos filas. Esas personas entraron dos veces al promedio. No hubo ningún mensaje rojo, porque desde el punto de vista del programa no había ningún error.

> 💡 **Ejemplo breve.** Tienes 10 respuestas, 4 de Enfermería. Si el catálogo trae Enfermería dos veces, después de unir tendrás 14 filas: las 6 de otras carreras más 4 × 2. Contar filas antes y después habría bastado para verlo.

## Conceptos clave en detalle

**DataFrame.** Tabla en memoria con columnas con nombre y tipo. *Definición operacional:* al cargar revisas `shape`, `dtypes` y algunas filas. *Contraejemplo:* una columna de notas cargada como texto porque una celda decía «no rindió».

**Valor ausente.** Celda sin dato. *Definición operacional:* se cuenta con `isna().sum()` y todo resumen lleva su n. *Contraejemplo:* «promedio de 10 estudiantes» cuando `mean()` omitió dos NaN y promedió ocho.

**Unión validada.** `merge` con la relación esperada declarada. *Definición operacional:* `validate="many_to_one"` exige clave única en la tabla de la derecha y lanza `MergeError` si no la hay. *Contraejemplo:* unir, ver que sobran filas y aplicar `drop_duplicates()` hasta que el número cuadre.

**Ejecución de cero.** Correr el cuaderno entero con un kernel nuevo. *Definición operacional:* «Restart Kernel and Run All Cells» termina sin errores y da las mismas cifras. *Contraejemplo:* un cuaderno que funciona porque en memoria queda una variable de una celda que borraste ayer.

## Desarrollo

### Instalar

[B07C01](../07-laboratorios/B07C01-entorno-reproducible.md) explica qué es un entorno reproducible. Con [uv](https://docs.astral.sh/uv/) instalado, ejecutas un script con `uv run --no-project --with pandas python sueno.py` y abres JupyterLab con `uv run --no-project --with jupyterlab --with pandas jupyter lab`. Para la tesis conviene un proyecto propio (`uv init`, `uv add pandas jupyterlab`), que fija versiones en `uv.lock`. Las salidas de esta clase se obtuvieron con Python 3.11 y pandas 3.1.2. Las salidas que muestra esta clase son de pandas 3: con pandas 2 verás los mismos resultados, pero algunas líneas se imprimen distinto.

### El vocabulario que cubre casi toda una tesis

| Quieres | En pandas | Comprueba después |
|---|---|---|
| Leer un CSV | `pd.read_csv("encuesta.csv")` | `shape`, `dtypes` |
| Contar ausentes | `df.isna().sum()` | Códigos como 999 disfrazados de dato |
| Quedarte con filas | `df[df["edad"] >= 18]` | Cuántas filas salieron |
| Resumir por grupo | `df.groupby("carrera")["horas"].agg(["count", "mean"])` | Que los n sumen |
| Unir tablas | `a.merge(b, on="id", how="left", validate="many_to_one")` | Filas antes y después |
| Pasar de ancho a largo | `df.melt(id_vars="id")` | Filas = personas × mediciones |

La última fila se apoya en la idea de **datos ordenados** de Wickham (2014): una variable por columna, una observación por fila.

### Tres hábitos

pandas no sabe que nadie duerme 99 horas ni que dos filas de catálogo son la misma facultad. Esas son decisiones de investigación, con la disciplina de [B07C04](../07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md): crudo intacto, reglas con nombre, bitácora. Para aplicarlas sin errores silenciosos:

1. **Trabaja sobre una copia**: `datos = crudo.copy()`.
2. **Escribe lo que esperas como código.** `assert len(bien) == len(crudo)` detiene el análisis si la unión cambió el número de personas.
3. **Lleva el n contigo.** En cada resumen pide `size` (filas) y `count` (valores no ausentes) junto a la media.

### Cuaderno o script

El cuaderno sirve para explorar y para contar un análisis. Su debilidad es el **estado oculto**: puedes ejecutar las celdas en cualquier orden, y unos números salteados a la izquierda (`[7]`, `[3]`, `[12]`) delatan que lo que ves no se produjo leyendo de arriba abajo. Deja la limpieza definitiva en un script, usa el cuaderno para explicar y, para el documento final, mira [B37C07](B37C07-informes-reproducibles-con-quarto.md). El paso de la exploración a un flujo que corre solo está en [B27C04](../27-laboratorio-autonomo-de-produccion-cientifica/B27C04-notebooks-y-pipelines-reproducibles.md).

Si le pides el código a una IA, dale nombres de columnas y tipos, nunca los datos de tus participantes, y pruébalo en cinco filas cuyo resultado puedas calcular a mano.

## Ejemplo trabajado paso a paso

Retomemos el caso de Antonia con diez respuestas ficticias.

1. **Escribir qué esperas.** Diez personas antes y después de unir. Horas de sueño entre 0 y 24. Cada carrera en una sola facultad.
2. **Predecir.** Anota cuántas filas tendrá la unión sin comprobar.
3. **Ejecutar.** Guarda esto como `sueno.py` y córrelo con `uv run --no-project --with pandas python sueno.py`. Los datos van dentro del script para que puedas copiarlo; en tu tesis estarán en `crudo/`.

   ```python
   import io

   import pandas as pd

   # Datos ficticios: diez respuestas a una encuesta de sueño
   encuesta_csv = """id,carrera,horas_sueno
   E01,ENF,6.5
   E02,ENF,5.0
   E03,ENF,
   E04,ENF,6.0
   E05,PSI,7.5
   E06,PSI,8.0
   E07,PSI,7.0
   E08,ING,6.0
   E09,ING,99
   E10,ING,7.0
   """
   # Catálogo ficticio de carreras: ENF aparece dos veces
   carreras_csv = """carrera,facultad
   ENF,Salud
   ENF,Ciencias de la Salud
   PSI,Ciencias Sociales
   ING,Ingeniería
   """

   crudo = pd.read_csv(io.StringIO(encuesta_csv))
   catalogo = pd.read_csv(io.StringIO(carreras_csv))

   print("--- 1. Mirar antes de calcular")
   print(crudo.shape)
   print(crudo["horas_sueno"].describe().round(2))

   print("--- 2. Aplicar reglas declaradas sobre una copia")
   datos = crudo.copy()
   imposible = datos["horas_sueno"] > 24
   print(datos[imposible].to_string(index=False))
   datos.loc[imposible, "horas_sueno"] = float("nan")
   print("válidas:", datos["horas_sueno"].count(), "de", len(datos))

   print("--- 3. Unir sin comprobar")
   mal = datos.merge(catalogo, on="carrera", how="left")
   print("filas antes:", len(datos), "| filas después:", len(mal))
   print("media antes:", round(datos["horas_sueno"].mean(), 2),
         "| media después:", round(mal["horas_sueno"].mean(), 2))

   print("--- 4. Unir declarando qué esperas")
   try:
       datos.merge(catalogo, on="carrera", how="left", validate="many_to_one")
   except pd.errors.MergeError as error:
       print("MergeError:", error)

   print("--- 5. Decidir, registrar y volver a unir")
   catalogo_ok = catalogo[catalogo["facultad"] != "Salud"]
   bien = datos.merge(catalogo_ok, on="carrera", how="left", validate="many_to_one")
   assert len(bien) == len(crudo), "la unión cambió el número de personas"

   print("--- 6. Resumir con el n a la vista")
   tabla = bien.groupby("facultad")["horas_sueno"].agg(
       personas="size", n="count", media="mean", de="std"
   )
   print(tabla.round(2))
   ```

4. **Leer la salida.** Imprimió esto:

   ```text
   --- 1. Mirar antes de calcular
   (10, 3)
   count     9.00
   mean     16.89
   std      30.80
   min       5.00
   25%       6.00
   50%       7.00
   75%       7.50
   max      99.00
   Name: horas_sueno, dtype: float64
   --- 2. Aplicar reglas declaradas sobre una copia
    id carrera  horas_sueno
   E09     ING         99.0
   válidas: 8 de 10
   --- 3. Unir sin comprobar
   filas antes: 10 | filas después: 14
   media antes: 6.62 | media después: 6.41
   --- 4. Unir declarando qué esperas
   MergeError: Merge keys are not unique in right dataset; not a many-to-one merge

   Duplicates in right:
    carrera
       ENF ...
   --- 5. Decidir, registrar y volver a unir
   --- 6. Resumir con el n a la vista
                         personas  n  media    de
   facultad                                      
   Ciencias Sociales            3  3   7.50  0.50
   Ciencias de la Salud         4  3   5.83  0.76
   Ingeniería                   3  2   6.50  0.71
   ```

5. **Mirar.** Una media de 16,89 horas con máximo 99 avisa antes de cualquier análisis. Y `count` es 9, no 10: E03 no contestó.
6. **Aplicar la regla.** El 99 pasa a ausente, a la vista. En un estudio real irías antes al cuestionario: quizá 99 era «no sabe».
7. **Unir.** La unión ingenua creó cuatro filas y movió la media de 6,62 a 6,41, porque Enfermería, que duerme menos, pasó a pesar el doble. Con `validate`, el mismo error nombra la carrera culpable.
8. **Decidir.** Se conservó «Ciencias de la Salud». Esa decisión es de Antonia, con el organigrama a la vista, y va a la bitácora.
9. **Comprobar en un cuaderno.** Copia el script a una celda de un cuaderno nuevo, guárdalo como `sueno.ipynb` y ejecútalo de cero desde la terminal:

   ```bash
   uv run --no-project --with pandas --with jupyterlab \
     jupyter nbconvert --to notebook --execute sueno.ipynb --output comprobado.ipynb
   ```

   Si termina escribiendo `comprobado.ipynb`, el cuaderno no depende de nada que hubiera en tu memoria.
10. **Redactar.** «De 10 respuestas (datos ficticios), 8 tenían horas de sueño utilizables: una estaba en blanco y una registraba 99 horas y se trató como ausente. Tras resolver una clave duplicada en el catálogo de carreras, la media fue 5,83 horas en Ciencias de la Salud (n = 3), 7,50 en Ciencias Sociales (n = 3) y 6,50 en Ingeniería (n = 2)».

## Qué sostiene la evidencia y qué no

El propósito de pandas está documentado por su autor (McKinney, 2010); el comportamiento de `validate` está en la documentación oficial y lo acabas de reproducir. Pimentel y colaboradores (2019) estudiaron 1,4 millones de cuadernos de GitHub para analizar qué características afectan su reproducibilidad. Las diez reglas de Rule y colaboradores (2019) son recomendaciones de personas con experiencia, no el resultado de un experimento.

No se sigue que Python sea mejor que R, Stata o SPSS para tu tesis. Tampoco que un cuaderno que corre de cero sea correcto: la unión ingenua también corría.

## Ejercicios graduados

**Básico.** Una columna `ingreso` de 200 filas tiene 30 valores ausentes. `df["ingreso"].mean()` devuelve 812.000 (ficticio). ¿Sobre cuántas personas está calculado y qué escribirías en la tesis?

<details><summary>Solución</summary>

Sobre 170: `mean()` omite los NaN por defecto. En la tesis: «ingreso medio de $812.000 entre las 170 personas que respondieron la pregunta; 30 (15%) no la respondieron». Ver [B31C04](../31-estadistica-aplicada/B31C04-datos-faltantes.md).

</details>

**Intermedio.** Tienes `personas` (300 filas, una por participante) y `mediciones` (900 filas, tres por participante). Escribes `personas.merge(mediciones, on="id", validate="many_to_one")` y obtienes `MergeError`. ¿Qué pasó? ¿Cómo se corrige? ¿Cuántas filas esperas?

<details><summary>Solución</summary>

`many_to_one` exige clave única en la tabla de la **derecha**, y `mediciones` tiene tres filas por `id`. La relación real es uno a muchos: `validate="one_to_many"`. Se esperan 900 filas si todas las personas tienen sus tres mediciones y todos los ids coinciden.

</details>

**Avanzado.** En `sueno.py`, cambia el catálogo para que `ING` no aparezca (borra esa línea). Predice qué pasa con el paso 5 y con la tabla final, ejecútalo y agrega una comprobación que habría detectado el problema.

<details><summary>Solución</summary>

La unión es `left`, así que las tres personas de Ingeniería se conservan con `facultad` ausente: el número de filas sigue siendo 10 y el `assert` de filas **pasa**. Pero `groupby` excluye por defecto las claves ausentes, de modo que Ingeniería desaparece de la tabla y el resumen queda con 7 personas sin ningún aviso. Dos arreglos posibles: `assert bien["facultad"].notna().all(), "hay carreras sin facultad"` antes de resumir, o `groupby("facultad", dropna=False)` para que el grupo sin facultad se vea.

</details>

## Errores frecuentes

1. **Unir sin contar filas.** Una clave repetida multiplica personas y cambia medias y valores p.
2. **Informar una media sin su n real.** pandas omite los ausentes por defecto.
3. **Entregar un cuaderno que nunca se corrió de cero.**
4. **Pegar datos de participantes en un chat de IA para depurar.** Reproduce el error con cinco filas inventadas.

## Prueba de autonomía
Te entregan dos tablas ficticias: `asistencia`, con 180 filas y columnas `rut_anonimo` y `porcentaje`, y `notas`, con 176 filas y columnas `rut_anonimo` y `nota_final`. Se te pide la nota media de quienes asistieron a 75% o más y de quienes asistieron menos. Sin IA, escribe en orden las comprobaciones que harías antes de unir, la unión con su `validate`, qué harías con las personas sin pareja y la línea que resume por grupo con su n.

## Producto evaluable
Un cuaderno de Jupyter sobre datos sintéticos o públicos de tu área que cargue dos tablas, aplique al menos dos reglas de limpieza declaradas, las una con `validate`, incluya dos `assert` y termine en una tabla por grupo con n. Se entrega con los comandos para ejecutarlo de cero.

## Verificación
- ¿El producto cumple el objetivo «cargar, revisar, unir y resumir con pandas y entregar un cuaderno que otra persona pueda ejecutar»?
- ¿Otra persona lo ejecutó de cero, en otro computador, y obtuvo tus cifras?
- ¿Puedes aplicar la unión validada a un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Lee la guía oficial de pandas sobre uniones y construye dos tablas de cuatro filas en las que `left`, `inner` y `outer` den un número de filas distinto. Predícelo antes de ejecutar y registra versión y sección consultada. En ruta avanzada, pide a otra persona que ejecute tu cuaderno sin tu ayuda.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Carga y revisión | Calcula sin mirar la tabla | Revisa forma, tipos, rangos y ausentes | Detecta y documenta un código disfrazado de dato |
| Unión | Une sin contar filas | Usa `validate` y compara filas | Comprueba además claves sin pareja |
| Resumen | Medias sin n | Media y n por grupo | Distingue personas del grupo y valores utilizables |
| Reproducibilidad | Solo corre en su sesión | Corre de cero con un comando | Fija versiones e incluye comprobaciones que fallan a tiempo |
| Decisiones | Implícitas en el código | Reglas con nombre y motivo | Muestra cuánto cambia el resultado con la decisión alternativa |

## Fuentes de apoyo

- McKinney, W. (2010). *Data structures for statistical computing in Python*. Proceedings of the 9th Python in Science Conference. [https://doi.org/10.25080/Majora-92bf1922-00a](https://doi.org/10.25080/Majora-92bf1922-00a) — El artículo en que su autor presenta pandas.
- Wickham, H. (2014). *Tidy data*. Journal of Statistical Software, 59(10). [https://doi.org/10.18637/jss.v059.i10](https://doi.org/10.18637/jss.v059.i10) — Cómo debe estar dispuesta una tabla para que analizarla sea fácil.
- Pimentel, J. F., Murta, L., Braganholo, V. y Freire, J. (2019). *A large-scale study about quality and reproducibility of Jupyter notebooks*. 2019 IEEE/ACM 16th International Conference on Mining Software Repositories. [https://doi.org/10.1109/MSR.2019.00077](https://doi.org/10.1109/MSR.2019.00077) — Estudio empírico sobre cuadernos publicados.
- Rule, A. et al. (2019). *Ten simple rules for writing and sharing computational analyses in Jupyter Notebooks*. PLOS Computational Biology, 15(7). [https://doi.org/10.1371/journal.pcbi.1007007](https://doi.org/10.1371/journal.pcbi.1007007) — De acceso abierto; empieza por las reglas 1 y 2.
- pandas development team. *Merge, join, concatenate and compare*. Guía de usuario de pandas. [https://pandas.pydata.org/docs/user_guide/merging.html](https://pandas.pydata.org/docs/user_guide/merging.html) — Referencia de trabajo para las uniones (consultada en diciembre de 2026).

## Para seguir

- [B07C04 — Limpieza y documentación de datos](../07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md): las decisiones que aquí ejecutas con código.
- [B37C02 — R para investigar](B37C02-r-para-investigar.md): el mismo trabajo en el otro lenguaje habitual.
- [B37C03 — SQL para investigar](B37C03-sql-para-investigar.md): uniones cuando tus datos viven en una base.
- [B37C07 — Informes reproducibles con Quarto](B37C07-informes-reproducibles-con-quarto.md): del cuaderno al documento.
- [Solución orientativa de esta clase](../../solutions/B37C01.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B36C04 · Adaptar una escala a otro idioma o población](../36-construir-y-validar-instrumentos/B36C04-adaptar-una-escala.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C02 · R para investigar →](B37C02-r-para-investigar.md) |
<!-- /nav -->
