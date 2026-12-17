<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 37 — Herramientas de análisis

**AI-Augmented Learning and Research Program · 44 bloques · 209 clases · 788 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-209-7c5cff?style=flat-square)](../INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[📋 Clases](../INDEX.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Las clases del bloque 37, en orden](../../assets/diagramas/bloques/B37.svg)
<!-- figura:fin -->


[← Bloque 36 · Construir y validar instrumentos](../36-construir-y-validar-instrumentos/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 38 · Conseguir fondos y gestionar →](../38-conseguir-fondos-y-gestionar/README.md)

## De qué trata

Este bloque se ocupa de ejecutar el análisis de una tesis con herramientas que dejan escrito lo que se hizo: cómo se obtienen los datos, cómo se cargan, se unen y se resumen, cómo se trabaja con textos y con mapas, y cómo se llega a un informe cuyas cifras se vuelven a calcular. El hilo común es el error silencioso: el código corre, la tabla se ve bien y la cifra es otra.

Son siete clases de cuatro horas. Se trabaja con Python, R, SQLite, Quarto y, en la parte de mapas, con una descripción del flujo en QGIS, todos sobre datos ficticios salvo una descarga pequeña de metadatos públicos. No es un curso de programación: cada clase trae un ejemplo completo para ejecutar y romper. El código de Python, SQL y R se comprueba automáticamente; los pasos en QGIS no se ejecutaron, y la clase lo advierte.

## Por qué está en este lugar de la ruta

El bloque da por vistos el [entorno reproducible](../07-laboratorios/B07C01-entorno-reproducible.md), la [limpieza y documentación de datos](../07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md) y la [estadística inferencial](../07-laboratorios/B07C07-estadistica-inferencial.md), y se apoya en [estadística aplicada](../31-estadistica-aplicada/README.md) para decidir qué modelo corresponde: aquí se aprende a ejecutarlo. Viene después de [construir y validar instrumentos](../36-construir-y-validar-instrumentos/README.md), que se ocupa de con qué se mide, y antes de [conseguir fondos y gestionar](../38-conseguir-fondos-y-gestionar/README.md), que se ocupa de cómo se financia y se conduce el trabajo.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B37C01 · Python para analizar: pandas y Jupyter](B37C01-pandas-y-jupyter.md) | Cargar, revisar, unir y resumir datos con pandas y entregar un cuaderno ejecutable de principio a fin | 4 | [Ver](../../solutions/B37C01.md) |
| [B37C02 · R para investigar](B37C02-r-para-investigar.md) | Escribir un análisis corto en R, hasta comparar dos grupos, que otra persona pueda ejecutar y auditar | 4 | [Ver](../../solutions/B37C02.md) |
| [B37C03 · SQL para investigar](B37C03-sql-para-investigar.md) | Construir la tabla de análisis desde varias tablas, sin duplicar personas ni perder a quienes faltan en alguna | 4 | [Ver](../../solutions/B37C03.md) |
| [B37C04 · Obtener datos: APIs y web scraping](B37C04-apis-y-web-scraping.md) | Obtener datos públicos respetando reglas y límites, con una descarga completa, comprobada y documentada | 4 | [Ver](../../solutions/B37C04.md) |
| [B37C05 · Análisis de texto](B37C05-analisis-de-texto.md) | Contar palabras, calcular tf-idf y validar contra lectura humana lo que el conteo dice medir | 4 | [Ver](../../solutions/B37C05.md) |
| [B37C06 · Mapas y datos espaciales](B37C06-mapas-y-datos-espaciales.md) | Producir y auditar un mapa temático con sistema de coordenadas, variable y clasificación declarados | 4 | [Ver](../../solutions/B37C06.md) |
| [B37C07 · Informes reproducibles con Quarto](B37C07-informes-reproducibles-con-quarto.md) | Escribir un informe cuyas cifras se calculan desde los datos y comprobar que otra persona puede regenerarlo | 4 | [Ver](../../solutions/B37C07.md) |

En total son unas 28 horas sugeridas, adaptables. Abre cada solución solo después de tu propio intento.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B37C01 · Python para analizar: pandas y Jupyter

La pregunta es cómo saber que la tabla sobre la que calculas es la que crees tener. La idea central es escribir lo que esperas como código: una unión que declara su relación con `validate`, comprobaciones con `assert` y resúmenes que llevan su n. El ejemplo, ficticio, une diez respuestas sobre horas de sueño con un catálogo que repite una carrera y obtiene catorce filas y otra media, sin ningún error en pantalla.

Lo que cuesta es desconfiar de lo que corre, incluido un cuaderno que funciona solo por lo que quedó en memoria. Se apoya en [B07C04](../07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md) y sus uniones reaparecen en SQL en B37C03.

### B37C02 · R para investigar

Pregunta qué hay que decirle a R sobre tus datos antes de pedirle un resultado. La idea central es declarar los códigos de ausencia al cargar y dejar en el script la revisión, la comparación y las versiones usadas. El ejemplo sigue doce notas ficticias en las que un −99 que significaba «no rindió» convierte el promedio en negativo, y termina en una t de Welch informada con n, intervalo y el límite que impone el diseño.

Lo difícil es saber qué hizo la función por defecto: en qué dirección restó y cuántas filas descartó. Es el mismo oficio de B37C01 en otro lenguaje, y la prueba se decide con [B07C07](../07-laboratorios/B07C07-estadistica-inferencial.md).

### B37C03 · SQL para investigar

La pregunta es qué representa una fila. La idea central es el grano de la tabla: decidir si es una fila por persona o por evento antes de unir y de promediar. El ejemplo, ficticio, evalúa un programa de tutorías con SQLite: el `JOIN` directo tiene ocho filas y da una nota media de 5,38, mientras que las cuatro personas que asistieron promedian 5,00.

Cuesta ver a quienes desaparecen, por un `JOIN` donde hacía falta un `LEFT JOIN` o por una comparación con NULL. Amplía las uniones de B37C01 y deja abierta la pregunta causal, que corresponde a [B31C05](../31-estadistica-aplicada/B31C05-cuasiexperimentos.md).

### B37C04 · Obtener datos: APIs y web scraping

Pregunta cómo traer datos que todavía no tienes, completos y sin hacer lo que no debías. La idea central es un orden de preferencia: descarga oficial, API, pedir los datos y recién después scraping permitido y proporcionado. El ejemplo recorre por páginas la API de Crossref, con pausa, tope, caché y una comprobación de lo descargado contra lo declarado, y luego raspa una página ficticia guardada en el propio computador.

Lo que cuesta es detenerse: ante un `429`, ante unos términos que prohíben el acceso automatizado o ante datos personales que requieren comité de ética. Los textos obtenidos por esta vía pueden ser el corpus de B37C05.

### B37C05 · Análisis de texto

La pregunta es qué mide realmente un conteo de palabras. La idea central es validar contra lectura humana ciega, con una tabla de cuatro casillas, precisión, exhaustividad y la lectura de los desacuerdos. En el ejemplo ficticio un diccionario de cinco palabras reproduce exactamente la proporción que encontró la persona, seis de doce, y aun así acierta en solo tres de esos seis casos.

Lo difícil es no ponerle al conteo el nombre del constructo y no evaluar la lista con los mismos textos que sirvieron para afinarla. La definición contra la que se valida se construye como en [B32C01](../32-investigacion-cualitativa/B32C01-codificacion-de-datos-cualitativos.md).

### B37C06 · Mapas y datos espaciales

Pregunta qué decisiones hay detrás de un mapa que parece limpio. La idea central es declarar tres: en qué sistema de coordenadas se mide, qué cantidad se pinta y con qué regla se cortan los colores. El ejemplo mide la misma celda en tres latitudes y dos proyecciones, y colorea ocho comunas ficticias con intervalos iguales y con cuartiles: mismos datos, dos titulares.

Cuesta porque un mapa puede engañar sin ninguna cifra falsa, por contar en vez de normalizar o por una tasa extrema que depende de tres casos. Prolonga [B07C05](../07-laboratorios/B07C05-visualizacion-honesta.md), y sus figuras conviene regenerarlas con B37C07.

### B37C07 · Informes reproducibles con Quarto

La pregunta es cómo evitar que el resumen diga un n y la tabla sume otro. La idea central es la fuente única: cada cifra se calcula en un solo lugar y el texto la referencia con código en línea. El ejemplo compara dos grupos ficticios en un `.qmd`, agrega una fila al CSV para ver cómo se actualizan frase y tabla, y rompe el encabezado de una columna para ver cómo se detiene el render.

Lo que cuesta es distinguir lo que esto garantiza de lo que no: un error se reproduce a la perfección y una frase interpretativa escrita a mano sigue diciendo lo mismo aunque cambie el signo. Reúne lo anterior: el análisis de B37C01 o B37C02 entra en el documento.

## Al terminar podrás

- Unir tablas declarando la relación esperada y comprobando filas y personas.
- Cargar datos declarando sus códigos de ausencia e informar el n efectivo de cada resultado.
- Construir con SQL una tabla de análisis con el grano correcto, incluidas las personas sin registros en otra tabla.
- Planificar la obtención de datos por API o scraping, con límites, crudo guardado y método informado.
- Validar una clasificación automática de textos contra lectura humana.
- Elegir un sistema de coordenadas, una variable normalizada y una clasificación para un mapa, y declararlos.
- Entregar un informe en Quarto que otra persona regenere siguiendo un README.

## El hilo entre las clases

El bloque sigue los lugares donde una cifra se puede torcer sin avisar. Primero la **tabla**: cargarla y unirla en Python (01), decirle qué significan sus valores en R (02) y decidir qué es una fila en SQL (03). Después se retrocede al **origen**: si lo descargado está completo y se podía descargar (04). Con los datos en la mano vienen dos materiales donde medir exige decisiones propias, el **texto** (05) y el **espacio** (06). Se termina en la **entrega**: que cada número del documento salga de los datos y del código (07).

## Debates abiertos

No hay una respuesta única sobre qué lenguaje aprender, y el bloque no la da: la elección depende del área, de los datos y de quién tendrá que revisar el trabajo. Se discute cuándo es legítimo el scraping, donde la legalidad y la ética no coinciden necesariamente y dependen de términos, jurisdicción y personas afectadas. En análisis de texto no existe un umbral universal de acuerdo que vuelva válido un método, y la misma exigencia alcanza a los modelos de lenguaje usados para clasificar. En cartografía no hay una clasificación óptima para toda pregunta, y los resultados pueden cambiar con la unidad espacial elegida. Y sigue abierto cuánto puede prometer la reproducibilidad computacional cuando dependencias, versiones y servicios externos cambian.

## Cómo estudiar el bloque

No tienes que dominar las siete herramientas. Haz B37C01 o B37C02 según el lenguaje que vayas a usar (y lee la otra), luego sigue en orden con lo que tu tesis necesite y termina en B37C07. En cada clase, escribe tu predicción antes de ejecutar, ejecuta, compara y provoca el error que propone la clase. Usa la IA para entender mensajes de error o revisar código, dándole nombres de columnas, el esquema o cinco filas inventadas, nunca datos de participantes; lee cualquier script suyo antes de correrlo. Si vas a recolectar o consultar datos de personas reales, la revisión ética va antes: parte por [B34C01](../34-investigar-con-personas-en-chile/B34C01-comites-de-etica.md).

## Para dar el bloque por cerrado

El producto es una carpeta de análisis con: un cuaderno o un script en R que se ejecuta de cero, la construcción de la tabla de análisis, una descarga documentada, una categoría de texto validada o un mapa temático según tu pregunta, y un informe en Quarto con su README.

Comprueba antes de cerrar:

- [ ] Otra persona regeneró tus cifras desde una copia limpia, siguiendo solo tus instrucciones.
- [ ] Puedes decir qué representa una fila en cada tabla y cuántas personas hay antes y después de cada unión.
- [ ] Cada resumen o modelo lleva su n efectivo, y los ausentes están declarados.
- [ ] Ninguna afirmación dice más de lo validado: ni un conteo presentado como constructo ni un mapa presentado como causa.
- [ ] Nada de lo que compartes, subes o le diste a una IA contiene datos personales que no debían salir.

<!-- pie:inicio -->
---

<div align="center">

**Pregunta · intenta · contrasta · defiende · corrige**

**[Inicio](../../README.md)** · **[Índice](../INDEX.md)** · **[Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](../../docs/GLOSARIO.md)** · **[Fuentes](../../docs/FUENTES.md)** · **[Roadmap](../../docs/ROADMAP.md)** ·
**[Cambios](../../CHANGELOG.md)** · **[Contribuir](../../CONTRIBUTING.md)** · **[Seguridad](../../SECURITY.md)** ·
**[Soporte](../../SUPPORT.md)** · **[Licencias](../../LICENSING_AUDIT.md)**

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 🎓 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
