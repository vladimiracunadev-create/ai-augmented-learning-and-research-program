<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C05 · Análisis de texto](B37C05-analisis-de-texto.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C07 · Informes reproducibles con Quarto →](B37C07-informes-reproducibles-con-quarto.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B37C06 — Mapas y datos espaciales

Bloque: Herramientas de análisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Producir y auditar un mapa temático con el sistema de coordenadas, la variable y la clasificación declarados.

## Concepto y glosario
Un dato espacial junta dos cosas: un atributo (cuántos casos) y una ubicación (dónde); mapearlo obliga a decidir cómo aplanar la Tierra, qué cantidad pintar y dónde cortar los colores, y cada decisión puede cambiar la conclusión. Un **SIG** o GIS es un sistema de información geográfica, como QGIS; un **SRC** o CRS, el sistema de referencia de coordenadas que dice qué significan los números de una ubicación; un **código EPSG**, el número que identifica un SRC en un registro de uso común; un **mapa de coropletas**, uno que colorea polígonos según un valor.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Predice cuántas veces más grande se ve una celda de medio grado en Punta Arenas si la mides en la proyección de los mapas web. Ejecuta el script y compara.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Las mismas ocho comunas ficticias coloreadas con intervalos iguales y con cuartiles: en el primer mapa resalta solo una, en el segundo dos comparten el color más oscuro](../../assets/diagramas/clases/B37C06.svg)

## Caso de apertura

Un tesista de salud pública estudia una enfermedad en ocho comunas (datos ficticios). Colorea un mapa por número de casos y la capital regional sale casi negra: tiene 533. Su guía le pide tasas, y la capital pasa a ser la **más baja** (13,0 por 10.000 habitantes). Rehace el mapa, aparece una sola comuna oscura y escribe «foco en la comuna H». Pero H tiene 1.800 personas y 9 casos: con 3 menos, su tasa caería de 50,0 a 33,3. El software no le advirtió nada, porque todos esos mapas están técnicamente bien hechos.

> 💡 **Ejemplo breve.** Un mapa de «cantidad de farmacias por comuna» y uno de «cantidad de panaderías por comuna» se parecen muchísimo. Los dos son, sobre todo, mapas de dónde vive la gente.

## Conceptos clave en detalle

**Sistema de referencia de coordenadas.** Define origen, unidades y forma de aplanar. Los **geográficos** usan grados (EPSG:4326); los **proyectados**, un plano, normalmente en metros (EPSG:32719 es UTM zona 19 sur). *Definición operacional:* de cada capa sabes su código EPSG. *Contraejemplo:* pedir un «radio de 5» alrededor de un consultorio con la capa en grados.

**Proyección.** La operación que pasa de la superficie curva al plano. Siempre distorsiona ángulos, distancias o áreas. *Definición operacional:* se elige según lo que vas a medir. *Contraejemplo:* comparar superficies de bosque entre Arica y Magallanes en la proyección de los mapas web (EPSG:3857).

**Asignar frente a reproyectar.** Asignar dice cómo leer números que ya existen; reproyectar calcula números nuevos. *Definición operacional:* asignas solo si el SRC faltaba o estaba mal y conoces el correcto. *Contraejemplo:* tu capa en grados «no calza», le asignas UTM y tus puntos terminan en otro lugar del planeta.

**Normalización.** Dividir por personas, viviendas o hectáreas. *Definición operacional:* la leyenda dice numerador, denominador y año. *Contraejemplo:* una coropleta de casos absolutos, que repite el mapa de población.

**Clasificación.** La regla que agrupa valores en colores. *Definición operacional:* informas método, número de clases y cortes. *Contraejemplo:* probar cinco métodos y quedarte, sin decirlo, con el que hace más dramático tu hallazgo.

## Desarrollo

### El flujo en QGIS, contra su documentación

QGIS es un SIG libre y gratuito. Lo que sigue está contrastado con el manual oficial de la versión 3.44; los nombres de menús pueden cambiar en otras versiones, y esta clase **no ejecutó QGIS**: describe lo que dice la documentación. La parte ejecutable está en Python, más abajo.

1. **Cargar puntos desde un CSV.** Administrador de fuentes de datos (`Ctrl+L`), pestaña *Delimited Text*, *Point coordinates*: indicas columna X (longitud), columna Y (latitud) y el *Geometry CRS*.
2. **Revisar el SRC de cada capa.** Si falta, se asigna con *Layer ► Set CRS of layer(s)*. El manual advierte que esto no altera la fuente de datos: no reproyecta.
3. **Elegir el SRC del proyecto** en *Project ► Properties… ► CRS*. QGIS transforma las capas al vuelo para dibujarlas, así que **que dos capas calcen en pantalla no significa que estén en el mismo SRC**.
4. **Unir tu tabla a los polígonos** en la pestaña *Joins*. Los polígonos sin coincidencia quedan sin valores y, con claves repetidas, se usa solo la primera fila encontrada. Une por código territorial y cuenta los vacíos.
5. **Colorear** con la simbología *Graduated*, que ofrece entre otros *Equal Count (Quantile)*, *Equal Interval* y *Natural Breaks (Jenks)*.

Guarda datos, proyecto y esta secuencia en tu repositorio ([B07C06 — Control de versiones para investigación](../07-laboratorios/B07C06-control-de-versiones-para-investigacion.md)): un mapa que nadie puede rehacer es un resultado sin método.

### Qué SRC usar en Chile

Chile continental es largo y estrecho, y cae sobre todo en dos husos UTM: 18 sur (al oeste del meridiano 72° O) y 19 sur (al este). Como punto de partida:

| Tarea | Opción razonable |
|---|---|
| Guardar e intercambiar puntos | EPSG:4326 |
| Medir distancias en una ciudad o provincia | El UTM de la zona: EPSG:32718 o 32719 |
| Comparar superficies a escala nacional | Una proyección de igual área, como EPSG:6933 |
| Mostrar un mapa base en la web | EPSG:3857, sin medir sobre él |

Lee siempre los metadatos del dato. Isla de Pascua y el territorio antártico quedan fuera de esta tabla.

### Cómo engaña un mapa sin ninguna cifra falsa

- **Contar en vez de normalizar**, como en el caso.
- **Tasas de números pequeños.** Con poca población salen tasas extremas por puro azar. Muestra el numerador.
- **Elegir los cortes.** Brewer y Pickle (2002) compararon siete métodos con 56 personas leyendo mapas de mortalidad: los cuantiles estuvieron entre los mejores, y usar la misma leyenda en una serie mejoró las comparaciones.
- **Elegir la unidad.** Es el **problema de la unidad espacial modificable**: los resultados cambian con la escala y con cómo trazas los límites. Fotheringham y Wong (1991) lo muestran en coeficientes de regresión.
- **Pintar lo que falta como cero.** «Sin dato» necesita su propio color.

Son parientes de los problemas de ejes y escalas de [B07C05 — Visualización honesta](../07-laboratorios/B07C05-visualizacion-honesta.md). Y recuerda que un punto en la casa de cada participante identifica a la persona aunque borres su nombre ([B34C02 — Protección de datos personales en Chile](../34-investigar-con-personas-en-chile/B34C02-proteccion-de-datos-personales-en-chile.md)).

## Ejemplo trabajado paso a paso

Tres preguntas sobre datos ficticios o geométricos, sin descargar nada.

1. **Predecir.** ¿Miden lo mismo tres celdas de medio grado? ¿Cuántas comunas quedarán en el color más oscuro?
2. **Ejecutar.** Guarda esto como `mapas.py`. Necesita `pyproj`, que uv instala al vuelo con `--with pyproj` (con pip: `pip install pyproj`).

   ```python
   from pyproj import Geod, Transformer

   geod = Geod(ellps="WGS84")


   def area_km2(lon, lat, epsg=None):
       """Área en km² de una celda de medio grado por medio grado."""
       p = [i / 400 for i in range(200)]  # puntos a lo largo de cada lado
       xs = [lon + d for d in p] + [lon + 0.5] * 200 + [lon + 0.5 - d for d in p] + [lon] * 200
       ys = [lat] * 200 + [lat + d for d in p] + [lat + 0.5] * 200 + [lat + 0.5 - d for d in p]
       if epsg is None:  # sobre el elipsoide, sin proyectar
           return abs(geod.polygon_area_perimeter(xs, ys)[0]) / 1e6
       x, y = Transformer.from_crs(4326, epsg, always_xy=True).transform(xs, ys)
       s = sum(x[i - 1] * y[i] - x[i] * y[i - 1] for i in range(len(x)))
       return abs(s) / 2e6


   print("1. Área de la misma celda (km²)")
   print(f"{'':13}{'elipsoide':>10}{'EPSG:3857':>11}{'EPSG:6933':>11}")
   for nombre, lat in [("Arica", -18.75), ("Santiago", -33.75), ("Punta Arenas", -53.25)]:
       a, b, c = (area_km2(-71, lat, e) for e in (None, 3857, 6933))
       print(f"{nombre:13}{a:10.0f}{b:11.0f}{c:11.0f}")

   print("\n2. Distancia entre dos postas ficticias")
   a, b = (-72.60, -38.74), (-72.10, -38.74)
   for epsg in (4326, 3857, 32718):
       t = Transformer.from_crs(4326, epsg, always_xy=True)
       (x1, y1), (x2, y2) = t.transform(*a), t.transform(*b)
       d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
       print(f"EPSG:{epsg:<6}", f"{d:.1f} grados" if epsg == 4326 else f"{d / 1000:.1f} km")
   print(f"geodésica   {geod.inv(*a, *b)[2] / 1000:.1f} km")

   # comuna FICTICIA: (población, casos)
   comunas = {
       "A": (410_000, 533), "B": (265_000, 398), "C": (120_000, 204), "D": (64_000, 122),
       "E": (31_000, 65), "F": (15_000, 36), "G": (6_200, 17), "H": (1_800, 9),
   }
   tasa = {c: n / p * 10_000 for c, (p, n) in comunas.items()}
   lo, hi = min(tasa.values()), max(tasa.values())
   orden = sorted(tasa, key=tasa.get)
   print("\n3. Ocho comunas ficticias, cuatro colores (4 = el más oscuro)")
   print("comuna  casos  tasa  intervalos iguales  cuartiles")
   for i, c in enumerate(orden):
       iguales = min(int((tasa[c] - lo) / (hi - lo) * 4), 3) + 1
       print(f"{c:^6}{comunas[c][1]:>6}{tasa[c]:>7.1f}{iguales:>11}{i // 2 + 1:>15}")
   p, n = comunas["H"]
   print(f"\nH con 3 casos menos: {(n - 3) / p * 10_000:.1f} por 10.000")
   ```

3. **Leer la salida.** `uv run --no-project --with pyproj python mapas.py` imprimió, al escribir la clase:

   ```text
   1. Área de la misma celda (km²)
                 elipsoide  EPSG:3857  EPSG:6933
   Arica              2922       3267       2922
   Santiago           2577       3715       2577
   Punta Arenas       1868       5148       1868

   2. Distancia entre dos postas ficticias
   EPSG:4326   0.5 grados
   EPSG:3857   55.7 km
   EPSG:32718  43.5 km
   geodésica   43.5 km

   3. Ocho comunas ficticias, cuatro colores (4 = el más oscuro)
   comuna  casos  tasa  intervalos iguales  cuartiles
     A      533   13.0          1              1
     B      398   15.0          1              1
     C      204   17.0          1              2
     D      122   19.1          1              2
     E       65   21.0          1              3
     F       36   24.0          2              3
     G       17   27.4          2              4
     H        9   50.0          4              4

   H con 3 casos menos: 33.3 por 10.000
   ```

4. **Las áreas.** En EPSG:3857, Punta Arenas sale 2,8 veces más grande que sobre el elipsoide (la figura que aproxima a la Tierra) y Arica, 12%. La proyección de igual área devuelve las cifras correctas.
5. **La distancia.** «0,5 grados» no es una distancia. EPSG:3857 da 55,7 km; UTM 18S coincide con la geodésica: 43,5 km. Con el primer número habrías dejado una posta fuera de un radio de cobertura de 50 km.
6. **Los colores.** Con intervalos iguales H queda sola, porque la tasa extrema estiró la escala; con cuartiles, G y H comparten el color oscuro. Mismos datos, dos titulares.
7. **Redactar.** «Figura X. Casos por 10.000 habitantes en ocho comunas (datos ficticios), clasificados en cuartiles. La tasa más alta (50,0) corresponde a una comuna de 1.800 habitantes con 9 casos y es inestable: tres casos menos la reducirían a 33,3».

## Qué sostiene la evidencia y qué no

Que toda proyección plana distorsiona es geometría. La evidencia sobre clasificación de Brewer y Pickle está acotada a tareas de lectura de mapas epidemiológicos de Estados Unidos; no fija un método óptimo para tu pregunta.

Y un mapa no identifica causas. Que una tasa alta coincida con una faena minera es una hipótesis que compite con la edad de la población, el acceso al diagnóstico y el azar. Atribuir a personas una relación observada entre territorios es la **falacia ecológica**.

## Ejercicios graduados

**Básico.** Dos comunas ficticias: X tiene 240 accidentes y 300.000 habitantes; Z tiene 45 accidentes y 25.000 habitantes. ¿Cuál se ve más oscura en un mapa de casos y cuál en uno de accidentes por 10.000 habitantes?

<details><summary>Solución</summary>

En casos, X (240 contra 45). En tasas, Z: 18,0 por 10.000 contra 8,0. Para repartir ambulancias puede importar el número; para comparar riesgo, la tasa.

</details>

**Intermedio.** Recibes de una compañera un GeoPackage de humedales de Los Lagos en EPSG:4326 y te pide las hectáreas totales. Abre bien en QGIS, encima del mapa base. ¿Qué haces y qué no haces?

<details><summary>Solución</summary>

No mides en grados ni en la proyección del mapa base, y no le asignas UTM: sus números son grados. Reproyectas una copia a un SRC de igual área, calculas ahí y declaras el EPSG usado.

</details>

**Avanzado.** En `mapas.py`, cambia la comuna H a `(1_800, 6)`. Predice qué comunas cambian de color con cada método, ejecuta y explica por qué.

<details><summary>Solución</summary>

La tasa de H baja a 33,3 y sigue siendo la máxima, así que con cuartiles no cambia ningún color: solo importa el orden. Con intervalos iguales cambia el rango completo (de 13,0 a 33,3 en vez de 13,0 a 50,0) y se recolorean comunas cuyos datos no se tocaron. Tres casos en la comuna más pequeña modificaron el aspecto de la región entera.

</details>

## Errores frecuentes

1. **Medir en grados o en EPSG:3857.** El programa entrega un número, y es incorrecto.
2. **Asignar un SRC para que la capa «calce».** Si necesitas otro sistema, se reproyecta.
3. **Unir por nombre de comuna.** Tildes y mayúsculas dejan filas sin unir en silencio.
4. **Publicar sin leyenda completa.** Sin denominador, año, fuente y cortes, nadie puede auditar el mapa.

## Prueba de autonomía
Un informe ficticio muestra dos mapas lado a lado: «Deserción escolar por comuna, 2019» y «Deserción escolar por comuna, 2025». Ambos usan cinco colores con *Natural Breaks*, cada uno calculado con los datos de su año, la variable es «número de estudiantes que desertaron» y el texto concluye: «el mapa muestra que la deserción se desplazó hacia el sur». Sin IA, escribe qué problemas tiene, qué pedirías para poder evaluar la conclusión y cómo reharías la figura.

## Producto evaluable
Un mapa temático de una página con datos públicos o ficticios: variable normalizada, SRC, método y cortes, fuente y año, categoría «sin dato». Se entrega con el proyecto o script que lo rehace y un párrafo sobre qué conclusión cambiaría con otra clasificación.

## Verificación
- ¿El producto cumple el objetivo «producir y auditar un mapa temático con sistema de coordenadas, variable y clasificación declarados»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Coordenadas | No sabe en qué SRC está | Declara el EPSG y mide en uno adecuado | Comprueba una medición por otra vía |
| Variable | Casos absolutos como riesgo | Tasa con denominador y año | Discute si ese denominador es el pertinente |
| Clasificación | La que venía por defecto | Método y cortes declarados | Muestra qué cambia con otro método |
| Incertidumbre | Ignora números pequeños | Marca unidades con pocos casos | Separa faltantes de ceros y discute la unidad espacial |

## Fuentes de apoyo

- QGIS Project. *Working with Projections*, manual de usuario de QGIS 3.44. [https://docs.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html](https://docs.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html) — SRC de capa, SRC de proyecto y transformación al vuelo.
- QGIS Project. *Coordinate Reference Systems*, en *A Gentle Introduction to GIS*. [https://docs.qgis.org/3.44/en/docs/gentle_gis_introduction/coordinate_reference_systems.html](https://docs.qgis.org/3.44/en/docs/gentle_gis_introduction/coordinate_reference_systems.html) — La mejor primera lectura sobre proyecciones y husos UTM.
- QGIS Project. *Connecting and editing data across layers*, manual de usuario de QGIS 3.44. [https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/joins_relations.html](https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/joins_relations.html) — Uniones de tablas y qué pasa con claves repetidas.
- Brewer, C. A. y Pickle, L. (2002). *Evaluation of methods for classifying epidemiological data on choropleth maps in series*. Annals of the Association of American Geographers, 92(4). [https://doi.org/10.1111/1467-8306.00310](https://doi.org/10.1111/1467-8306.00310) — Experimento con siete métodos de clasificación.
- Fotheringham, A. S. y Wong, D. W. S. (1991). *The modifiable areal unit problem in multivariate statistical analysis*. Environment and Planning A, 23(7). [https://doi.org/10.1068/a231025](https://doi.org/10.1068/a231025) — Cómo cambian los coeficientes con la escala y la zonificación.

## Para seguir

- [B07C05 — Visualización honesta](../07-laboratorios/B07C05-visualizacion-honesta.md): los principios que aquí se aplican al mapa.
- [B07C06 — Control de versiones para investigación](../07-laboratorios/B07C06-control-de-versiones-para-investigacion.md): guardar datos, proyecto y decisiones.
- [B37C07 — Informes reproducibles con Quarto](B37C07-informes-reproducibles-con-quarto.md): que la figura se regenere con el informe.
- [Solución orientativa de esta clase](../../solutions/B37C06.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C05 · Análisis de texto](B37C05-analisis-de-texto.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C07 · Informes reproducibles con Quarto →](B37C07-informes-reproducibles-con-quarto.md) |
<!-- /nav -->
