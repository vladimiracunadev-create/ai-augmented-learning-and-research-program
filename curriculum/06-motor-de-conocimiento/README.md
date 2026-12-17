<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 06 — Motor de conocimiento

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
![Las clases del bloque 06, en orden](../../assets/diagramas/bloques/B06.svg)
<!-- figura:fin -->


[← Bloque 05 · Agentes e IA](../05-agentes-e-ia/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 07 · Laboratorios →](../07-laboratorios/README.md)


## De qué trata

Una investigación consume y produce conocimiento en forma de documentos, pasajes, relaciones y notas. Este bloque trata de la infraestructura personal que permite manejarlos sin perder de dónde salió cada cosa: cómo se encuentra la literatura, cómo se recupera un pasaje dentro de un corpus propio, cómo se representan afirmaciones que parecen contradecirse y cómo se mantiene unido todo ello con el texto que finalmente se escribe.

La palabra «motor» puede sugerir software complejo. El bloque va en la dirección contraria: empieza por ecuaciones de búsqueda, archivos de texto, búsqueda léxica y tablas, y solo propone piezas más sofisticadas cuando hay una medición que muestre que hacen falta. El repositorio ofrece dos comandos locales para practicar, `export` y `search`; ninguno calcula embeddings ni consulta servicios externos.

## Por qué está en este lugar de la ruta

El bloque 04 enseñó qué se le debe exigir a una revisión de literatura y el bloque 05, cómo falla la generación de texto y por qué una cita puede ser inventada. Aquí se construye la respuesta práctica a ambas cosas: un camino en el que las fuentes entran antes que las frases y en el que cada afirmación conserva sus condiciones.

Va antes de los laboratorios del bloque 07 porque la reproducibilidad de un análisis empieza por poder reconstruir sobre qué materiales se hizo. Un entorno de cómputo impecable no ayuda si nadie sabe qué versión de qué artículo respalda el método.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B06C01 · Búsqueda bibliográfica y fuentes](B06C01-busqueda-bibliografica-y-fuentes.md) | Seleccionar literatura apropiada | 3 | [Ver](../../solutions/B06C01.md) |
| [B06C02 · RAG y fragmentación](B06C02-rag-y-fragmentacion.md) | Construir una recuperación trazable | 3 | [Ver](../../solutions/B06C02.md) |
| [B06C03 · Grafos y gestión de contradicciones](B06C03-grafos-y-gestion-de-contradicciones.md) | Modelar conceptos y procedencia | 3 | [Ver](../../solutions/B06C03.md) |
| [B06C04 · Gestión de referencias y notas](B06C04-gestion-de-referencias-y-notas.md) | Mantener trazable el camino de la fuente al manuscrito | 4 | [Ver](../../solutions/B06C04.md) |
| [B06C05 · Cómo leer un artículo científico](B06C05-como-leer-un-articulo-cientifico.md) | Leer un paper con método y decidir cuánto creerle | 4 | [Ver](../../solutions/B06C05.md) |

Las soluciones son orientativas. Ábrelas después de haber escrito tu intento.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B06C01 · Búsqueda bibliográfica y fuentes

La pregunta es cómo se encuentra lo pertinente y cómo se sabe qué es lo que se encontró. El caso de apertura es habitual: un preprint perfecto para una tesis resulta tener una versión publicada con otros resultados. La idea central es tratar «el artículo» como una obra con versiones y estados, construir ecuaciones de búsqueda probándolas contra artículos semilla y clasificar tipo y calidad como ejes separados. El ejemplo trabajado deduplica un registro con una docena de líneas de Python.

Lo que cuesta es documentar la búsqueda mientras se hace, con cadena y fecha, en lugar de reconstruirla al final. Conecta hacia atrás con B04C02, que define para qué se busca, y con B05C04, que explica por qué un asistente no puede ser la fuente de las referencias.

### B06C02 · RAG y fragmentación

Pregunta cómo se sabe que un sistema que responde «según tus documentos» tuvo delante el pasaje correcto. La idea central es evaluar la recuperación por separado de la generación: juicios de relevancia hechos a mano, recall@k, precisión@k y lectura de los fallos. El caso muestra cómo un corte por caracteres puede separar una regla de su excepción y producir una respuesta citada y equivocada. El laboratorio inspecciona lo que hace realmente `export` en este repositorio, incluidas sus limitaciones.

Cuesta marcar pasajes relevantes a mano antes de tener ninguna infraestructura vistosa. Conecta con B05C02, sobre qué entra en el contexto de un modelo, y con B05C05, porque la tabla de juicios es una batería de pruebas.

### B06C03 · Grafos y gestión de contradicciones

La pregunta es qué se hace cuando dos fuentes dicen cosas opuestas. La idea central es guardar cada relación con sus calificadores (población, medida, plazo), su fuente y su estado, de modo que se pueda distinguir una contradicción real de dos resultados obtenidos en condiciones distintas. La clase insiste además en el peligro propio del formato: un grafo invita a encadenar aristas y a fabricar conclusiones que ninguna fuente contiene.

Cuesta mantener un esquema y no borrar las aristas que pierden vigencia. Conecta con B04C05, porque encadenar asociaciones hasta obtener una causa es el mismo error visto allí, y con B05C03, donde se verifican las fuentes en conflicto.

### B06C04 · Gestión de referencias y notas

Pregunta cuánto tardarías en mostrar la página exacta que sostiene una frase tuya escrita hace ocho meses. La idea central es un camino corto y recorrible en ambos sentidos: registro con clave, nota de fuente con localizador y etiquetas que separan cita, paráfrasis, texto propio y texto de IA, nota de síntesis y frase del manuscrito. Un script pequeño detecta claves sin entrada y obras citadas sin leer.

Cuesta unos minutos por obra en el momento de leer, que es cuando menos apetece. Integra las tres clases anteriores y entrega la nota de fuente sobre la que se monta la ficha de lectura de C05.

### B06C05 · Cómo leer un artículo científico

La pregunta es cuánto creerle a un artículo que dice haber encontrado algo. La idea central es leer en tres pasadas (Keshav, 2007), mirar métodos, tablas y figuras antes que la discusión y separar lo observado de lo que los autores proponen que significa. El ejemplo trabajado lee un resumen ficticio que destaca un resultado secundario y calla un abandono muy distinto entre grupos, y termina en una ficha con un veredicto por afirmación.

Cuesta escribir qué muestran los datos antes de leer qué dicen los autores, y cuesta más no delegar ese juicio en un asistente. Cierra el bloque porque usa todo lo anterior, se apoya en B04C04 para las amenazas a la inferencia y conecta con B07C01, donde la trazabilidad se extiende a código y entorno.

## Al terminar podrás

- Construir y documentar una búsqueda bibliográfica repetible en al menos dos fuentes.
- Comprobar versiones, correcciones y retractaciones antes de apoyarte en una obra.
- Diseñar una estrategia de fragmentación y evaluarla con juicios de relevancia propios.
- Explicar qué hace y qué no hace la búsqueda incluida en este repositorio.
- Representar afirmaciones con calificadores y clasificar discrepancias entre fuentes.
- Rechazar inferencias inválidas obtenidas al encadenar relaciones.
- Llevar cualquier frase de un manuscrito hasta la página que la sostiene.
- Leer un artículo en pasadas y emitir un veredicto acotado que separe resultado de interpretación.

## El hilo entre las clases

El bloque sigue el viaje de una afirmación. Primero hay que **encontrar** el documento donde vive y saber qué versión es (C01). Después hay que **recuperar** el pasaje concreto, con sus excepciones (C02). Luego hay que **relacionarlo** con lo que dicen otras fuentes sin borrar las condiciones de ninguna (C03). Después hay que **escribirlo** de manera que el camino de vuelta siga abierto (C04). Y en todo momento hay que **juzgar** cuánto se le puede creer a la obra de la que viene (C05). En cada paso se puede perder lo mismo: el contexto que hacía verdadera la frase. Por eso las palabras que más se repiten en las cinco clases son versión, localizador y condición.

## Debates abiertos

- Cuánta infraestructura compensa para una persona sola. Un sistema completo puede convertirse en una forma elegante de no leer.
- Cuándo la recuperación vectorial supera a la léxica. La respuesta depende del corpus y de las consultas, y debe medirse en el caso propio.
- Qué calificadores merece guardar un grafo: con pocos aparecen contradicciones falsas y con demasiados nada es comparable.
- Qué se puede compartir de una biblioteca personal. Metadatos y notas propias plantean menos problemas que los textos completos, cuya redistribución depende de licencias y de la normativa aplicable.

## Cómo estudiar el bloque

Trabaja desde el primer día con un tema tuyo y entre diez y quince fuentes reales. Haz la búsqueda de C01 sobre ese tema, usa esos documentos como corpus en C02, extrae de ellos las relaciones de C03, monta con ellos el registro de C04 y haz la ficha de lectura completa de C05 sobre el que más pese en tu tema. Ejecuta los ejemplos de código antes de adaptarlos. Si usas un asistente para resumir, marca ese texto en el momento; separarlo después es mucho más caro. Las pruebas de autonomía se hacen sin IA, incluidas las que parecen mecánicas.

## Para dar el bloque por cerrado

**Producto:** una base de conocimiento pequeña y portable sobre tu tema, con protocolo de búsqueda, registro deduplicado, diez consultas con juicios de relevancia, un grafo o tabla de relaciones con al menos una discrepancia analizada y notas de fuente con localizador.

**Comprobaciones:**

1. Otra persona puede repetir la búsqueda con lo que entregas.
2. Cada obra citada tiene identificador o URL contrastados y estado de lectura.
3. Puedes reportar recall@k de tu recuperación y explicar su peor consulta.
4. Ninguna relación derivada está mezclada con hallazgos leídos en fuente.
5. Elegida una frase al azar, llegas a la página que la sostiene en menos de un minuto.
6. Todo se exporta en formatos abiertos y se abre fuera de la herramienta con la que se hizo.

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
