<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C02 · R para investigar](B37C02-r-para-investigar.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C04 · Obtener datos: APIs y web scraping →](B37C04-apis-y-web-scraping.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B37C03 — SQL para investigar

Bloque: Herramientas de análisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Construir con SQL la tabla de análisis de una tesis a partir de datos repartidos en varias tablas, sin duplicar personas ni perder a quienes no aparecen en alguna.

## Concepto y glosario
SQL es un lenguaje para consultar **bases de datos relacionales**: conjuntos de tablas que se relacionan entre sí por valores en común. En vez de decirle al computador cómo recorrer los archivos, describes qué tabla de resultado quieres.

Glosario mínimo: **consulta** (una pregunta escrita en SQL, normalmente un `SELECT`), **clave primaria** (la columna que identifica sin ambigüedad cada fila), **clave foránea** (una columna que apunta a la clave primaria de otra tabla), **JOIN** (la operación que junta tablas emparejando filas), **agregar** (resumir varias filas en una, con `COUNT`, `SUM` o `AVG`), **NULL** (la marca de valor ausente), **SQLite** (una base de datos que cabe en un archivo y que Python trae incluida).

**En palabras sencillas:** explica a alguien que trabaja con varias pestañas de una planilla por qué «¿cuántas filas tiene mi tabla?» y «¿cuántas personas tiene mi estudio?» pueden tener respuestas distintas.

## Laboratorio guiado
Antes de ejecutar el ejemplo, mira los datos y calcula a mano la nota media de las personas que fueron a alguna tutoría. Ejecuta el script y averigua por qué una de las consultas responde otra cosa.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Dos tablas ficticias, estudiantes y tutorías: al unirlas directamente hay ocho filas y la nota media es 5,38; con una fila por persona son cuatro y la media es 5,00](../../assets/diagramas/clases/B37C03.svg)

## Caso de apertura

Javiera, tesista ficticia, evalúa un programa de tutorías. La unidad académica le da acceso a dos tablas: una con los estudiantes y su nota final, otra con una fila por cada sesión de tutoría. Escribe un `JOIN`, pide el promedio de las notas y obtiene 5,38. Las personas que usaron el programa promedian, en realidad, 5,00.

Una estudiante con nota 6,0 había ido a cuatro sesiones. Al unir las tablas, su nota apareció cuatro veces. El promedio de Javiera respondía «¿cuál es la nota media por sesión de tutoría?», una pregunta que nadie había hecho, y la respondía a favor del programa porque quienes más asistían tenían mejores notas.

> 💡 **Ejemplo breve.** Ana tiene un 7 y fue a tres tutorías; Luis tiene un 4 y fue a una. Promedio por persona: 5,5. Promedio después de unir: (7 + 7 + 7 + 4) / 4 = 6,25. Mismos datos, misma función, distinta unidad.

## Conceptos clave en detalle

**Grano de la tabla.** Qué representa una fila. *Definición operacional:* lo escribes antes de consultar: «una fila por estudiante», «una fila por sesión». *Contraejemplo:* promediar notas sobre una tabla cuyo grano es la sesión.

**JOIN y LEFT JOIN.** `JOIN` conserva solo las filas con pareja; `LEFT JOIN` conserva todas las de la izquierda y rellena con NULL. *Definición operacional:* eliges según quién debe estar en el resultado, y cuentas. *Contraejemplo:* comparar usuarios y no usuarios con un `JOIN` simple: quienes nunca fueron ya no están.

**Lógica con NULL.** Comparar con NULL da «desconocido», y `WHERE` se queda solo con lo verdadero. *Definición operacional:* los ausentes se preguntan con `IS NULL`. *Contraejemplo:* creer que `WHERE nota <> 5.0` incluye a quien no tiene nota.

**Consulta parametrizada.** Los valores externos se entregan aparte del texto SQL. *Definición operacional:* en `sqlite3`, un `?` en la consulta y el valor en una tupla. *Contraejemplo:* pegar el valor con un f-string: un apóstrofo rompe la consulta y un texto malicioso puede ejecutar otra cosa.

## Desarrollo

### ¿Necesitas SQL?

No siempre. Con un CSV de 300 encuestas te basta [pandas](B37C01-pandas-y-jupyter.md) o [R](B37C02-r-para-investigar.md). SQL rinde cuando tus datos ya viven en una base, cuando tienes varias tablas con distinto grano o cuando quien custodia los datos solo te entregará el resultado de una consulta. Lo habitual es un reparto: SQL arma la tabla de análisis; Python o R modelan y grafican.

No hay que instalar nada: Python trae el módulo `sqlite3`. `sqlite3.connect(":memory:")` crea una base que desaparece al terminar. SQLite no hace cumplir las claves foráneas salvo que lo actives con `PRAGMA foreign_keys = ON`. Otros motores comparten el núcleo del lenguaje y difieren en funciones, fechas y tipos.

### La anatomía de una consulta

```sql
SELECT   e.cohorte, COUNT(*) AS personas, AVG(e.nota) AS media  -- qué columnas
FROM     estudiante e                                           -- de qué tabla
WHERE    e.cohorte >= 2025                                      -- qué filas entran
GROUP BY e.cohorte                                              -- en qué grupos
HAVING   COUNT(*) >= 5                                          -- qué grupos quedan
ORDER BY e.cohorte;                                             -- en qué orden
```

Conviene leerla empezando por `FROM`. `WHERE` filtra filas antes de agrupar; `HAVING` filtra grupos después. `COUNT(*)` cuenta filas, `COUNT(nota)` cuenta notas no nulas y `AVG(nota)` promedia solo estas últimas.

Para consultas largas, `WITH nombre AS (...)` da nombre a un resultado intermedio: «primero resume las tutorías por persona, después únelas a los estudiantes». Cada paso se puede ejecutar y contar por separado.

### Comprobaciones que acompañan a cada tabla

| Después de | Pregunta | Consulta |
|---|---|---|
| Recibir una tabla | ¿La clave es única? | `SELECT id, COUNT(*) FROM t GROUP BY id HAVING COUNT(*) > 1` |
| Un JOIN | ¿A quién perdí? | `LEFT JOIN ... WHERE derecha.id IS NULL` |
| Un filtro | ¿Quién salió por NULL? | `COUNT(*) ... WHERE col IS NULL` |
| Agregar | ¿Los totales cuadran? | `SUM(minutos)` en origen y en resultado |

### Datos institucionales

Que puedas consultar una base no significa que puedas usarla para tu tesis. Antes van la autorización y, con personas, la revisión ética y el régimen de datos: [B34C01](../34-investigar-con-personas-en-chile/B34C01-comites-de-etica.md) y [B34C02](../34-investigar-con-personas-en-chile/B34C02-proteccion-de-datos-personales-en-chile.md). Pide solo las columnas que necesitas. Para que una IA te ayude a escribir la consulta le basta el esquema (tablas, columnas, relaciones): no le pegues filas reales.

## Ejemplo trabajado paso a paso

El caso de Javiera, con seis estudiantes y ocho tutorías ficticias.

1. **Escribir el grano.** `estudiante`: una fila por persona. `tutoria`: una fila por sesión. Resultado deseado: una fila por persona, con sus sesiones y minutos, incluidas quienes no fueron nunca.
2. **Predecir.** Cuántas filas tendrá el `JOIN` directo y cuántas la tabla final.
3. **Ejecutar.** Guarda esto como `tutorias.py` y córrelo con `python3 tutorias.py` o `uv run --no-project python tutorias.py`.

   ```python
   import sqlite3

   con = sqlite3.connect(":memory:")
   con.execute("PRAGMA foreign_keys = ON")

   # Todo ficticio: seis estudiantes y las tutorías a las que asistieron
   con.executescript("""
   CREATE TABLE estudiante (
       id        TEXT PRIMARY KEY,
       cohorte   INTEGER NOT NULL,
       nota      REAL CHECK (nota BETWEEN 1.0 AND 7.0)
   );
   CREATE TABLE tutoria (
       id_tutoria    INTEGER PRIMARY KEY,
       id_estudiante TEXT NOT NULL REFERENCES estudiante(id),
       minutos       INTEGER NOT NULL CHECK (minutos > 0)
   );
   INSERT INTO estudiante VALUES
       ('E01', 2025, 6.0), ('E02', 2025, 4.0), ('E03', 2025, 5.0),
       ('E04', 2026, 3.0), ('E05', 2026, 5.0), ('E06', 2026, NULL);
   INSERT INTO tutoria (id_estudiante, minutos) VALUES
       ('E01', 40), ('E01', 35), ('E01', 50), ('E01', 45),
       ('E02', 30),
       ('E03', 60), ('E03', 30),
       ('E05', 25);
   """)


   def consulta(titulo, sql, parametros=()):
       print(f"--- {titulo}")
       for fila in con.execute(sql, parametros):
           print(fila)


   consulta("1. ¿Cuántas personas y cuántas notas hay?",
            "SELECT COUNT(*), COUNT(nota), ROUND(AVG(nota), 2) FROM estudiante")

   consulta("2. Nota media 'de quienes usan tutorías' (mal)",
            """SELECT COUNT(*), ROUND(AVG(e.nota), 2)
               FROM estudiante e JOIN tutoria t ON t.id_estudiante = e.id""")

   consulta("3. La misma pregunta, una fila por persona",
            """SELECT COUNT(*), ROUND(AVG(nota), 2) FROM estudiante e
               WHERE EXISTS (SELECT 1 FROM tutoria t WHERE t.id_estudiante = e.id)""")

   consulta("4. Tabla analítica: agregar primero, unir después",
            """WITH uso AS (
                   SELECT id_estudiante, COUNT(*) AS sesiones, SUM(minutos) AS minutos
                   FROM tutoria GROUP BY id_estudiante)
               SELECT e.id, e.cohorte, e.nota,
                      COALESCE(u.sesiones, 0), COALESCE(u.minutos, 0)
               FROM estudiante e LEFT JOIN uso u ON u.id_estudiante = e.id
               ORDER BY e.id""")

   consulta("5. NULL: ¿quiénes no tienen un 5,0?",
            "SELECT id FROM estudiante WHERE nota <> 5.0 ORDER BY id")

   consulta("6. Lo mismo, incluyendo a quien no tiene nota",
            "SELECT id FROM estudiante WHERE nota <> 5.0 OR nota IS NULL ORDER BY id")

   consulta("7. Un valor que llega de fuera va como parámetro",
            "SELECT COUNT(*) FROM estudiante WHERE cohorte = ?", (2026,))

   print("--- 8. La base rechaza una tutoría de alguien que no existe")
   try:
       con.execute("INSERT INTO tutoria (id_estudiante, minutos) VALUES ('E99', 30)")
   except sqlite3.IntegrityError as error:
       print("IntegrityError:", error)

   con.close()
   ```

4. **Leer la salida.** Con Python 3.11 imprimió:

   ```text
   --- 1. ¿Cuántas personas y cuántas notas hay?
   (6, 5, 4.6)
   --- 2. Nota media 'de quienes usan tutorías' (mal)
   (8, 5.38)
   --- 3. La misma pregunta, una fila por persona
   (4, 5.0)
   --- 4. Tabla analítica: agregar primero, unir después
   ('E01', 2025, 6.0, 4, 170)
   ('E02', 2025, 4.0, 1, 30)
   ('E03', 2025, 5.0, 2, 90)
   ('E04', 2026, 3.0, 0, 0)
   ('E05', 2026, 5.0, 1, 25)
   ('E06', 2026, None, 0, 0)
   --- 5. NULL: ¿quiénes no tienen un 5,0?
   ('E01',)
   ('E02',)
   ('E04',)
   --- 6. Lo mismo, incluyendo a quien no tiene nota
   ('E01',)
   ('E02',)
   ('E04',)
   ('E06',)
   --- 7. Un valor que llega de fuera va como parámetro
   (3,)
   --- 8. La base rechaza una tutoría de alguien que no existe
   IntegrityError: FOREIGN KEY constraint failed
   ```

5. **Comparar 2 y 3.** Ocho filas contra cuatro personas, 5,38 contra 5,00, y ningún error. La diferencia es el grano.
6. **Revisar la 4.** E04 y E06 aparecen con cero sesiones, que aquí es correcto. La nota de E06 sigue en `None` (así muestra Python un NULL): ponerle cero sería inventarla.
7. **Revisar 5 y 6.** E06 desaparece en la 5 sin aviso. Si eso hubiera sido un criterio de exclusión, esa persona habría salido del estudio por un detalle de sintaxis.
8. **Redactar, con su límite.** «De 6 estudiantes (datos ficticios), 4 asistieron al menos a una tutoría; su nota media fue 5,0 (n = 4)». No se puede agregar «y por eso les fue mejor»: quien elige ir ya es distinto de quien no va ([B31C05](../31-estadistica-aplicada/B31C05-cuasiexperimentos.md)).

## Qué sostiene la evidencia y qué no

El modelo relacional fue propuesto por Codd (1970) para que quienes usan grandes bancos de datos no dependieran de cómo están organizados dentro de la máquina. El tratamiento de NULL en SQLite está en su documentación, y los comportamientos de esta clase se reproducen con el script.

No se sigue que una consulta que corre responda tu pregunta, ni que los registros administrativos midan lo que te interesa: una sesión marcada puede ser una persona que firmó y se fue.

## Ejercicios graduados

**Básico.** Con la base del ejemplo, escribe una consulta que entregue, por cohorte, cuántos estudiantes hay, cuántos tienen nota y la nota media. Predice el resultado antes de ejecutarla.

<details><summary>Solución</summary>

```sql
SELECT cohorte, COUNT(*) AS personas, COUNT(nota) AS con_nota,
       ROUND(AVG(nota), 2) AS media
FROM estudiante GROUP BY cohorte ORDER BY cohorte;
```

Devuelve `(2025, 3, 3, 5.0)` y `(2026, 3, 2, 4.0)`. En 2026 hay tres personas y la media está calculada sobre dos.

</details>

**Intermedio.** Una compañera quiere la lista de estudiantes que nunca fueron a una tutoría. Escribió `SELECT e.id FROM estudiante e JOIN tutoria t ON t.id_estudiante = e.id WHERE t.id_tutoria IS NULL` y obtiene cero filas. Explica por qué y corrígela.

<details><summary>Solución</summary>

El `JOIN` simple ya eliminó a quienes no tienen pareja en `tutoria`; después no queda ninguna fila con `id_tutoria` nulo. Se corrige cambiando `JOIN` por `LEFT JOIN`, que conserva a todos los estudiantes y pone NULL en las columnas de la derecha. Devuelve E04 y E06. Una alternativa equivalente es `WHERE NOT EXISTS (SELECT 1 FROM tutoria t WHERE t.id_estudiante = e.id)`.

</details>

**Avanzado.** Se agrega una tabla `asistencia_taller(id_estudiante, fecha)` y E01 asistió a tres talleres. Alguien une `estudiante` con `tutoria` y con `asistencia_taller` en la misma consulta y calcula `SUM(t.minutos)` para E01. Predice el resultado y escribe la forma correcta.

<details><summary>Solución</summary>

E01 tiene 4 tutorías y 3 talleres: la doble unión produce 4 × 3 = 12 filas, y cada tutoría se repite tres veces. `SUM(t.minutos)` da 510 en lugar de 170. Se corrige agregando cada tabla por separado, en dos expresiones `WITH` con una fila por estudiante, y uniendo después ambos resúmenes a `estudiante` con `LEFT JOIN`. La regla general: nunca unas dos tablas «de muchos» entre sí a través de la misma persona antes de agregarlas.

</details>

## Errores frecuentes

1. **Promediar después de un JOIN uno a muchos.** Pondera a cada persona por sus filas en la otra tabla.
2. **Usar JOIN cuando se necesitaba LEFT JOIN.** Elimina a quienes no participaron, que suelen ser el grupo de comparación.
3. **Comparar con NULL usando `=` o `<>`.** La fila no entra.
4. **Tapar duplicados con `DISTINCT`.** Esconde el problema de grano y puede fundir casos distintos.

## Prueba de autonomía
Una base ficticia de un consultorio tiene `paciente(id, sector)` con 500 filas y `consulta(id, id_paciente, fecha, motivo)` con 2.100. Te piden, por sector, el porcentaje de pacientes que consultó al menos una vez en el año y el promedio de consultas por paciente, contando a quienes no consultaron. Sin IA, escribe el grano de cada tabla y del resultado, la consulta completa y dos comprobaciones que harías antes de creerle.

## Producto evaluable
Un script de Python con `sqlite3` sobre datos sintéticos de tu área, con al menos dos tablas de distinto grano, que construya la tabla de análisis con `WITH` y `LEFT JOIN`, incluya tres consultas de comprobación y termine con un párrafo que diga qué representa cada fila del resultado y quiénes quedaron fuera.

## Verificación
- ¿El producto cumple el objetivo «construir la tabla de análisis sin duplicar personas ni perder a quienes no aparecen en alguna tabla»?
- ¿Puedes decir qué representa una fila en cada paso intermedio?
- ¿Puedes resolver un caso con otras tablas sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Trabaja la lección de SQL de Data Carpentry, pensada para personas que investigan y no programan, y reescribe una de sus consultas con una expresión `WITH`. Registra fuente, motor y versión, y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Grano | No lo declara | Dice qué es una fila en origen y resultado | Lo comprueba con una consulta de unicidad |
| Uniones | JOIN por defecto | Elige JOIN o LEFT JOIN según quién debe estar | Lista y explica a quienes no tienen pareja |
| Ausentes | No distingue NULL de cero | Los trata según su significado | Muestra cuánto cambia el resultado con cada tratamiento |
| Legibilidad | Una consulta opaca | Pasos con nombre en `WITH` | Cada paso puede ejecutarse y cotejarse por separado |
| Cuidado de datos | Extrae todo | Pide solo lo necesario | Documenta autorización, acceso y destino de la extracción |

## Fuentes de apoyo

- Codd, E. F. (1970). *A relational model of data for large shared data banks*. Communications of the ACM, 13(6). [https://doi.org/10.1145/362384.362685](https://doi.org/10.1145/362384.362685) — El artículo que propone el modelo relacional; basta con su resumen y su primera sección.
- Python Software Foundation. *sqlite3: DB-API 2.0 interface for SQLite databases*. [https://docs.python.org/3/library/sqlite3.html](https://docs.python.org/3/library/sqlite3.html) — Documentación del módulo, con la forma de pasar parámetros.
- SQLite. *NULL handling in SQLite*. [https://www.sqlite.org/nulls.html](https://www.sqlite.org/nulls.html) — Cómo trata SQLite los valores nulos y por qué.
- Data Carpentry. *Data management with SQL for ecologists*. [https://datacarpentry.github.io/sql-ecology-lesson/](https://datacarpentry.github.io/sql-ecology-lesson/) — Lección abierta para empezar, con ejercicios (en inglés).

## Para seguir

- [B37C01 — Python para analizar: pandas y Jupyter](B37C01-pandas-y-jupyter.md): la misma unión validada, en pandas.
- [B37C04 — Obtener datos: APIs y web scraping](B37C04-apis-y-web-scraping.md): cuando los datos aún no están en ninguna tabla tuya.
- [B07C04 — Limpieza y documentación de datos](../07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md): procedencia y bitácora de lo que extraes.
- [B34C02 — Protección de datos personales en Chile](../34-investigar-con-personas-en-chile/B34C02-proteccion-de-datos-personales-en-chile.md): antes de pedir registros con personas.
- [Solución orientativa de esta clase](../../solutions/B37C03.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C02 · R para investigar](B37C02-r-para-investigar.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C04 · Obtener datos: APIs y web scraping →](B37C04-apis-y-web-scraping.md) |
<!-- /nav -->
