<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 7 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C06 · Mapas y datos espaciales](B37C06-mapas-y-datos-espaciales.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B38C01 · Fondecyt y otros fondos de ANID →](../38-conseguir-fondos-y-gestionar/B38C01-fondecyt-y-fondos-anid.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B37C07 — Informes reproducibles con Quarto

Bloque: Herramientas de análisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Escribir un informe cuyas cifras y tablas se calculan desde los datos cada vez que se genera, y comprobar que otra persona puede regenerarlo.

## Concepto y glosario
Un informe reproducible es un documento donde el texto y el análisis viven juntos: en vez de copiar un resultado, escribes la instrucción que lo calcula, y al generar el documento aparece el número. **Quarto** es un programa libre que hace eso. Un archivo **`.qmd`** es texto en Markdown (un formato de texto plano con marcas simples para títulos y listas) con bloques de código; **renderizar** es ejecutar ese código y producir el HTML, PDF o Word; un **bloque** o *chunk* es un trozo de código ejecutable; el **código en línea** es una expresión dentro de una frase que se reemplaza por su resultado.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Renderiza el informe del ejemplo, agrega una fila al CSV y predice qué frases cambiarán antes de volver a renderizar.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Un archivo de datos y un archivo qmd entran a quarto render, que ejecuta el código y produce el informe; si cambia un dato se regenera todo, y si algo falla no hay informe](../../assets/diagramas/clases/B37C07.svg)

## Caso de apertura

Tres días antes de entregar, una tesista descubre que un participante de su grupo control estaba duplicado (caso ficticio). Borrarlo toma diez segundos. Después tiene que rehacer el análisis, volver a copiar 4 tablas al procesador de texto, encontrar las 37 veces que escribió una media, un n o un porcentaje, y acordarse de que el resumen y la presentación también los citan.

Lo hace de noche. En la defensa, alguien le pregunta por qué el resumen dice n = 84 y la tabla 3 suma 83. No hubo mala fe ni un error de análisis: hubo dos copias del mismo número, y se actualizó una.

> 💡 **Ejemplo breve.** Escribir «participaron 84 personas» guarda un número. Escribir «participaron `` `{python} n` `` personas» guarda la forma de obtenerlo. Cuando cambian los datos, solo la segunda frase sigue siendo verdadera.

## Conceptos clave en detalle

**Fuente única.** Cada cifra se calcula en un solo lugar y el resto del documento la referencia. *Definición operacional:* puedes buscar cualquier número del informe y señalar la línea que lo produce. *Contraejemplo:* un `.qmd` que calcula la media en un bloque y la escribe a mano en la conclusión.

**Código en línea.** Una expresión incrustada en la prosa. Con Python se escribe `` `{python} expresión` ``. *Definición operacional:* la variable se calcula en un bloque anterior y la frase solo la muestra, ya formateada. *Contraejemplo:* meter veinte líneas de análisis dentro de una oración.

**Opciones de ejecución.** Instrucciones sobre qué se muestra y qué se ejecuta, para todo el documento o por bloque: `echo` decide si se ve el código, `output` cómo se trata la salida. *Definición operacional:* las globales van en el encabezado YAML (la cabecera entre `---`); las de un bloque, en líneas que empiezan con `#|`. *Contraejemplo:* ocultar el código de un paso que excluye participantes y no mencionar la exclusión en el texto.

**Sesión limpia.** El documento se ejecuta de arriba abajo, sin depender de lo que tenías en memoria. *Definición operacional:* renderiza hoy, en una carpeta recién clonada, y obtienes lo mismo. *Contraejemplo:* un resultado que depende de una celda que ejecutaste ayer en Jupyter y después borraste.

**Resultados guardados.** Quarto puede reutilizar resultados en vez de recalcularlos, con `cache` o con `freeze`. *Definición operacional:* sabes si el número que estás viendo se calculó ahora o antes. *Contraejemplo:* corregir el CSV con `cache: true` activado y entregar las cifras viejas, porque el código no cambió.

## Desarrollo

### Qué problema resuelve y cuál no

Peng (2011) propone la reproducibilidad como un estándar mínimo para evaluar afirmaciones científicas computacionales cuando no es posible replicar el estudio completo. Y entre las diez reglas de Sandve y colaboradores (2013) están evitar la manipulación manual de datos, registrar las versiones de los programas y conectar las afirmaciones del texto con los resultados que las sostienen. Quarto ayuda directamente con la última.

Conviene separar tres preguntas:

| Pregunta | ¿La contesta Quarto? |
|---|---|
| ¿Este número salió de estos datos y este código? | Sí, si no hay cifras escritas a mano |
| ¿Otra persona puede obtener lo mismo en su computador? | Solo si además entregas datos, versiones e instrucciones |
| ¿El análisis es correcto? | No. Un error se reproduce a la perfección |

### Instalarlo

Hay dos caminos. El habitual es el instalador oficial desde [quarto.org](https://quarto.org), más Python con Jupyter. Si ya usas uv, existe el paquete `quarto-cli`:

```bash
uvx --from quarto-cli quarto render informe.qmd --to html
```

Así se ejecutó todo lo de esta clase (Quarto 1.11.9, Linux). La primera vez descarga y compila bastante: en el equipo donde se escribió tardó más de tres minutos, y el primer intento de renderizar falló porque el kernel de Python (el proceso que ejecuta el código) no respondió en 60 segundos. Repetido, tardó unos 15 segundos.

### Cómo organizar la carpeta

```text
tesis/
├── README.md          cómo regenerar, en tres líneas
├── informe.qmd
├── datos/
│   ├── crudos/        no se editan nunca
│   └── limpios/       los produce un script
└── scripts/
    └── limpiar.py
```

El `.qmd`, los scripts y el README van a Git; el HTML o el PDF se pueden regenerar. Cómo llevar ese historial está en [B07C06 — Control de versiones para investigación](../07-laboratorios/B07C06-control-de-versiones-para-investigacion.md), y cómo documentar el paso de crudos a limpios, en [B07C04 — Limpieza y documentación de datos](../07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md). **Antes de subir nada, revisa que no haya datos personales**, ni en los CSV ni incrustados en un HTML ya renderizado.

Lo mismo vale para figuras ([B07C05 — Visualización honesta](../07-laboratorios/B07C05-visualizacion-honesta.md)) y, en un estudio cualitativo, para la tabla de códigos o el número de entrevistas por grupo ([B32C01 — Codificación de datos cualitativos](../32-investigacion-cualitativa/B32C01-codificacion-de-datos-cualitativos.md)).

### `cache` y `freeze`

Según la documentación de Quarto, `cache` reutiliza resultados mientras no cambie el código del bloque; si cambió un archivo externo, hay que pedir el recálculo con `--cache-refresh`. `freeze` actúa al renderizar un proyecto completo: con `true` no vuelve a ejecutar los documentos y con `auto` los ejecuta cuando cambia su archivo fuente. En ambos casos, **cambiar los datos no basta para invalidar lo guardado**. Para una tesis de tamaño normal, no actives ninguno hasta que la espera te moleste, y haz siempre una ejecución completa antes de entregar.

Si tu universidad exige Word, el mismo archivo se renderiza con `--to docx`; los comentarios de tu guía se incorporan en el `.qmd`, porque el siguiente render reemplaza el Word.

Y si le pides a un asistente de IA que redacte los resultados, revisa después una cosa: que no te haya devuelto **cifras escritas a mano**, correctas hoy y desconectadas de los datos.

## Ejemplo trabajado paso a paso

Comparar las notas de dos grupos ficticios e informar la diferencia sin escribir ningún número.

1. **Los datos.** Guarda esto como `notas.csv` en una carpeta nueva:

   ```text
   grupo,nota
   taller,5.8
   taller,6.1
   taller,4.9
   taller,5.5
   taller,6.3
   taller,5.2
   control,5.0
   control,4.6
   control,5.7
   control,4.2
   control,5.3
   control,4.8
   ```

2. **El informe.** En la misma carpeta, guarda esto como `informe.qmd`. Solo usa la biblioteca estándar de Python. Busca algún resultado escrito a mano: no hay.

   ````markdown
   ---
   title: "Taller de escritura (datos ficticios)"
   jupyter: python3
   execute:
     echo: false
   ---

   ```{python}
   import csv
   import statistics as st

   grupos = {}
   with open("notas.csv", encoding="utf-8") as f:
       for fila in csv.DictReader(f):
           grupos.setdefault(fila["grupo"], []).append(float(fila["nota"]))

   def coma(x):
       return f"{x:.2f}".replace(".", ",")

   n = sum(len(x) for x in grupos.values())
   dif = st.mean(grupos["taller"]) - st.mean(grupos["control"])
   ```

   ## Resultados

   Se analizaron `{python} n` estudiantes. La diferencia de medias entre
   el taller y el control fue de `{python} coma(dif)` puntos.

   ```{python}
   #| output: asis
   print("| Grupo | n | Media | DE |")
   print("|:--|--:|--:|--:|")
   for g, x in grupos.items():
       print(f"| {g} | {len(x)} | {coma(st.mean(x))} | {coma(st.stdev(x))} |")
   ```
   ````

3. **Predecir.** Anota qué frase esperas leer en «Resultados».
4. **Renderizar.** Para ver el resultado como texto se pide Markdown de GitHub (`gfm`):

   ```bash
   uvx --from quarto-cli quarto render informe.qmd --to gfm
   ```

   Esto produjo, al escribir la clase, un `informe.md` con este contenido:

   ```text
   # Taller de escritura (datos ficticios)


   ## Resultados

   Se analizaron 12 estudiantes. La diferencia de medias entre el taller y
   el control fue de 0,70 puntos.

   | Grupo   |   n | Media |   DE |
   |:--------|----:|------:|-----:|
   | taller  |   6 |  5,63 | 0,54 |
   | control |   6 |  4,93 | 0,53 |
   ```

   Con `--to html -M embed-resources:true` se obtuvo un HTML de un solo archivo, y con `--to typst`, un PDF, sin instalar LaTeX.

5. **Cambiar los datos.** Agrega al final del CSV la línea `control,2.1` y vuelve a renderizar, sin tocar el `.qmd`. La salida real pasó a decir:

   ```text
   Se analizaron 13 estudiantes. La diferencia de medias entre el taller y
   el control fue de 1,10 puntos.
   ```

   Cambiaron el n, la diferencia y la fila del control en la tabla (7 personas, media 4,53, DE 1,17). Y fíjate en lo que Quarto **no** hizo: preguntarse si un 2,1 es un error de digitación. Esa fila movió la diferencia de 0,70 a 1,10 y el informe la publicó con total tranquilidad.

6. **Romperlo a propósito.** Cambia el encabezado `nota` por `calificacion` y renderiza. El proceso se detuvo, terminó con código de salida 1 y mostró, entre otras líneas:

   ```text
   An error occurred while executing the following cell:
   KeyError: 'nota'
   WARN: Error encountered when rendering files
   ```

   Es el comportamiento que quieres: es preferible no tener informe a tener uno con cifras de otra versión de los datos. Ojo con un detalle: el `informe.md` anterior puede seguir en la carpeta. Que exista un archivo de salida no prueba que el último render haya funcionado.

7. **Escribir el README.** «Para regenerar: instalar uv y ejecutar `uvx --from quarto-cli==1.11.9 quarto render informe.qmd --to html`. Datos ficticios en `notas.csv`». La versión fijada es parte del método.

## Qué sostiene la evidencia y qué no

Que calcular las cifras desde los datos elimina los errores de copiado hacia esas cifras se sigue del mecanismo, y lo viste funcionar. La idea tiene historia: Knuth (1984) propuso la *programación literaria*, que combina en una misma fuente el programa y su explicación para personas.

No se sigue que un informe en Quarto sea correcto, ni que vaya a ejecutarse dentro de cinco años: dependencias, versiones y servicios externos cambian. Esta clase tampoco aporta evidencia de que usar Quarto mejore la calidad de una tesis. Es una práctica de trabajo con un costo de aprendizaje que tienes que sopesar contra tu plazo.

## Ejercicios graduados

**Básico.** ¿Qué tiene de malo este fragmento de un `.qmd`? «La muestra incluyó `` `{python} n` `` estudiantes, de los cuales 7 (58%) eran mujeres».

<details><summary>Solución</summary>

El n se calcula, pero el 7 y el 58% están escritos a mano. Si cambia la muestra, la frase mezclará un n nuevo con un porcentaje viejo, que es peor que tener todo desactualizado porque parece vivo. Las tres cifras deben calcularse desde los mismos datos.

</details>

**Intermedio.** Agrega al informe del ejemplo una frase que diga cuál fue la nota más baja de toda la muestra, con coma decimal. Comprueba que se actualiza al agregar la fila `control,2.1`.

<details><summary>Solución</summary>

Al final del primer bloque: `minima = min(min(x) for x in grupos.values())`. En el texto: «La nota más baja fue `` `{python} coma(minima)` ``». Con el CSV original dirá 4,20; con la fila agregada, 2,10. Si dice lo mismo en ambos casos, revisa que hayas guardado el CSV y que estés abriendo la salida nueva.

</details>

**Avanzado.** Con el CSV original, agrega al informe la frase «El grupo del taller obtuvo mejores notas». Luego edita los datos para que el control tenga la media más alta y renderiza. ¿Qué ocurre y cómo lo evitas?

<details><summary>Solución</summary>

La diferencia aparece negativa y la frase sigue diciendo que el taller fue mejor: el render no falla, porque la interpretación estaba escrita a mano. Puedes generar la palabra desde el signo, o poner un `assert dif > 0` para que el render se detenga y te obligue a releer. Para conclusiones importantes suele ser mejor lo segundo: un cambio de signo merece que una persona reescriba el argumento. Y ninguno de los dos autoriza «mejores» en sentido causal ni dice si la diferencia es distinguible del azar.

</details>

## Errores frecuentes

1. **Mezclar cifras calculadas y cifras escritas.** El documento parece vivo y está parcialmente muerto.
2. **Editar el archivo generado.** Las correcciones se pierden en el siguiente render. Se edita el `.qmd`.
3. **Usar rutas de tu computador.** `C:/Users/yo/Escritorio/datos.csv` no existe en ningún otro. Usa rutas relativas a la carpeta del proyecto.
4. **Publicar el HTML sin revisar qué incluye.** Puede llevar código, nombres de archivos, salidas intermedias o filas con datos personales.

## Prueba de autonomía
Recibes la carpeta de una tesis ficticia: `analisis_FINAL2.ipynb`, `resultados.docx` con las tablas pegadas y `datos.xlsx`, que la autora «corrigió un poco a mano en octubre». El resumen dice n = 112 y el Excel tiene 109 filas. Sin IA, escribe el plan para convertir esto en un informe reproducible: qué haces primero, qué no tocas, qué preguntas a la autora y cómo comprobarías al final que lo lograste.

## Producto evaluable
Una carpeta con un `.qmd`, sus datos ficticios o públicos y un README, que produce un informe de dos páginas con una tabla, una figura o segunda tabla y tres cifras en línea. Debe renderizar en una copia limpia de la carpeta siguiendo solo el README.

## Verificación
- ¿El producto cumple el objetivo «escribir un informe cuyas cifras se calculan desde los datos y comprobar que otra persona puede regenerarlo»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Fuente única | Cifras copiadas a mano | Tablas y cifras calculadas | También protege las frases que dependen del signo o la magnitud |
| Ejecución limpia | Solo corre en su sesión | Renderiza de cero | Otra persona lo renderiza siguiendo el README |
| Datos | Crudos editados a mano | Crudos intactos | El paso a datos limpios es un script documentado |
| Entorno | No dice con qué corrió | Nombra programas | Fija versiones y da el comando exacto |
| Privacidad | Sube todo | Excluye datos personales | Revisa además qué quedó incrustado en la salida |

## Fuentes de apoyo

- Quarto. *Using Python*. Documentación oficial. [https://quarto.org/docs/computations/python.html](https://quarto.org/docs/computations/python.html) — Por dónde empezar si analizas con Python.
- Quarto. *Inline code*. Documentación oficial. [https://quarto.org/docs/computations/inline-code.html](https://quarto.org/docs/computations/inline-code.html) — Sintaxis de las cifras dentro del texto.
- Quarto. *Managing execution*. Documentación oficial. [https://quarto.org/docs/projects/code-execution.html](https://quarto.org/docs/projects/code-execution.html) — Qué hacen exactamente `freeze` y `cache`.
- Peng, R. D. (2011). *Reproducible research in computational science*. Science, 334(6060). [https://doi.org/10.1126/science.1213847](https://doi.org/10.1126/science.1213847) — La reproducibilidad como estándar mínimo.
- Sandve, G. K., Nekrutenko, A., Taylor, J. y Hovig, E. (2013). *Ten simple rules for reproducible computational research*. PLoS Computational Biology, 9(10). [https://doi.org/10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285) — Acceso abierto; úsala como lista de revisión. (La referencia a Knuth es *Literate programming*, The Computer Journal, 27(2), [https://doi.org/10.1093/comjnl/27.2.97](https://doi.org/10.1093/comjnl/27.2.97).)

## Para seguir

- [B07C06 — Control de versiones para investigación](../07-laboratorios/B07C06-control-de-versiones-para-investigacion.md): el historial del `.qmd` y de los scripts.
- [B37C01 — Python para analizar: pandas y Jupyter](B37C01-pandas-y-jupyter.md): el análisis que va dentro de los bloques.
- [B37C02 — R para investigar](B37C02-r-para-investigar.md): Quarto también ejecuta R.
- [B37C06 — Mapas y datos espaciales](B37C06-mapas-y-datos-espaciales.md): figuras que conviene poder regenerar.
- [Solución orientativa de esta clase](../../solutions/B37C07.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 7 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C06 · Mapas y datos espaciales](B37C06-mapas-y-datos-espaciales.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B38C01 · Fondecyt y otros fondos de ANID →](../38-conseguir-fondos-y-gestionar/B38C01-fondecyt-y-fondos-anid.md) |
<!-- /nav -->
