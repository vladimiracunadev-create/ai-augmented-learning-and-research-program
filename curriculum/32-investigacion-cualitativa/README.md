<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 32 — Investigación cualitativa a fondo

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
![Las clases del bloque 32, en orden](../../assets/diagramas/bloques/B32.svg)
<!-- figura:fin -->


[← Bloque 31 · Estadística aplicada](../31-estadistica-aplicada/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 33 · Escribir en la academia →](../33-escribir-en-la-academia/README.md)

## De qué trata

Este bloque se ocupa de lo que hay que hacer para que una afirmación salida de entrevistas, conversaciones, escenas observadas o un caso pueda ser revisada por otra persona. Aquí el dato es texto, interacción o conducta, y lo que se aprende es el oficio: cómo se corta y se etiqueta el material, cómo se pasa de etiquetas a un argumento, cómo se produce material cuando una entrevista no alcanza y hasta dónde puede llegar la conclusión.

Son seis clases de cuatro horas y ninguna exige software especializado. Se trabaja con documentos de texto, tablas, fragmentos ficticios, ejercicios de observación en lugares públicos y, en una clase, un script breve de Python con su biblioteca estándar. Ningún ejercicio pide entregar a una IA material de participantes.

## Por qué está en este lugar de la ruta

El bloque da por vistos los [métodos cualitativos y mixtos](../04-metodologia-cientifica/B04C06-metodos-cualitativos-y-mixtos.md), que presentan código, rastro de auditoría y caso negativo, y el [diseño de encuestas y entrevistas](../04-metodologia-cientifica/B04C08-diseno-de-encuestas-y-entrevistas.md), que enseña a preguntar. Aquí esas nociones se llevan al nivel de una tesis. Viene después de [estadística aplicada](../31-estadistica-aplicada/README.md), de modo que ya se puede decir con precisión qué preguntas no se contestan con este material (frecuencias, efectos promedio), y antes de [escribir en la academia](../33-escribir-en-la-academia/README.md), donde estos análisis tienen que convertirse en texto.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B32C01 · Codificación de datos cualitativos](B32C01-codificacion-de-datos-cualitativos.md) | Codificar entrevistas con un libro de códigos auditable, sin exponer a quienes participaron | 4 | [Ver](../../solutions/B32C01.md) |
| [B32C02 · Análisis temático](B32C02-analisis-tematico.md) | Construir temas, ponerlos a prueba contra los datos y redactarlos como argumento | 4 | [Ver](../../solutions/B32C02.md) |
| [B32C03 · Grupos focales](B32C03-grupos-focales.md) | Diseñar, moderar y analizar un grupo focal tratando la interacción como dato | 4 | [Ver](../../solutions/B32C03.md) |
| [B32C04 · Etnografía y observación](B32C04-etnografia-y-observacion.md) | Planificar el acceso, escribir notas de campo y dar cuenta de la propia posición | 4 | [Ver](../../solutions/B32C04.md) |
| [B32C05 · Estudio de caso](B32C05-estudio-de-caso.md) | Delimitar y justificar un caso, y decir qué se puede generalizar desde él | 4 | [Ver](../../solutions/B32C05.md) |
| [B32C06 · Rigor en investigación cualitativa](B32C06-rigor-en-investigacion-cualitativa.md) | Elegir y reportar estrategias de rigor y defender el tamaño de muestra | 4 | [Ver](../../solutions/B32C06.md) |

En total son unas 24 horas sugeridas, adaptables. Abre cada solución solo después de tu propio intento.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B32C01 · Codificación de datos cualitativos

La pregunta es cómo convertir una pila de transcripciones en un sistema del que se pueda recuperar, en minutos, todo lo que habla de lo mismo. La idea central es el libro de códigos: cada etiqueta con definición, regla de uso, regla de exclusión, ejemplo e historial de cambios. El ejemplo trabajado sigue un episodio ficticio en el que un profesor decide no reportar una copia, hasta que un caso frontera obliga a reescribir un código y recodificar lo anterior.

Lo que cuesta es nombrar contra la pregunta en lugar de por asuntos, y aceptar que quitar los nombres no vuelve anónimo un material que se quiere pegar en una IA. Se apoya en [B04C06](../04-metodologia-cientifica/B04C06-metodos-cualitativos-y-mixtos.md) y deja los códigos listos para B32C02.

### B32C02 · Análisis temático

Pregunta cuál es el hallazgo cuando ya está todo codificado. La idea central es distinguir un resumen de tópico, que reúne lo dicho sobre un asunto, de un tema, que tiene un concepto organizador central y podría resultar falso. El ejemplo rehace un capítulo ficticio cuyos cuatro temas eran las cuatro secciones de la pauta de entrevista, y muestra cómo el extracto que no cabía terminó dando la condición del tema.

Lo difícil es afirmar algo discutible y no mezclar enfoques: declarar análisis reflexivo, informar un kappa y decir que los temas «emergieron». Toma el material de B32C01 y abre la discusión sobre criterios de calidad que cierra B32C06.

### B32C03 · Grupos focales

La pregunta es qué se aprende de una conversación entre pares que no se aprendería entrevistándolos por separado. La idea central es tratar la interacción como dato: la unidad incluye un turno y la respuesta que recibe. El ejemplo parte de un consenso impecable obtenido delante de la jefa de carrera y, ya con otros grupos, sigue cómo «para eso están» se transforma en cinco turnos en «sirven a quien ya entendió».

Cuesta no leer prudencia como acuerdo y no prometer una confidencialidad que depende también de los demás participantes. Los intercambios codificados se pueden trabajar después con lo aprendido en B32C02.

### B32C04 · Etnografía y observación

Pregunta qué hace la gente que no puede o no quiere contar en una entrevista. La idea central es una disciplina de escritura: notas descriptivas con hora, lugar y posición de quien observa, un «no sé» explícito y la interpretación aparte, en memos fechados. El ejemplo, ficticio, es un cuaderno de tapa azul bajo el teclado de una admisión que dice registrar todo en el sistema.

Lo que cuesta es usar la propia posición para cambiar decisiones, y manejar el daño posible a quien te dejó mirar. Complementa a B32C03, que muestra lo que se puede decir ante pares, y aporta una de las fuentes habituales de B32C05.

### B32C05 · Estudio de caso

La pregunta es por qué ese caso y no otro, y qué puede decirse después fuera de él. La idea central es que el rigor empieza antes del material, en la selección, y que desde un caso se generaliza un mecanismo con sus condiciones y no una frecuencia ni una magnitud. Una simulación de pocas líneas muestra que, eligiendo solo programas exitosos, ocho de cada diez tienen coordinador aunque el coordinador no haga nada.

Cuesta incluir el lugar donde la cosa no funcionó y escribir de antemano qué se vería si la explicación fuera falsa. Se conecta con [B31C05](../31-estadistica-aplicada/B31C05-cuasiexperimentos.md) para las preguntas sobre efectos y con B32C04 para la evidencia dentro del caso.

### B32C06 · Rigor en investigación cualitativa

Pregunta qué razones tiene un lector para creerte. La idea central es elegir una estrategia por objeción y mostrar qué pudo salir mal y qué se hizo cuando salió, con cuatro criterios como mapa: credibilidad, transferibilidad, dependabilidad y confirmabilidad. El ejemplo reconstruye una tesis ficticia que declaraba saturación en la entrevista 14 y cuyo hallazgo cambia al ir a buscar a quienes desertaron temprano.

Lo que cuesta es renunciar a la saturación como fórmula y escribir una justificación de suficiencia. Reúne todo lo anterior: los enfoques de B32C02, los grupos de B32C03, la posición de B32C04 y el alcance de B32C05.

## Al terminar podrás

- Escribir un libro de códigos que otra persona pueda aplicar y auditar.
- Decidir qué material de participantes no puede salir de tu computador ni llegar a un servicio de IA.
- Desarrollar temas con concepto central, evidencia, material en contra y límite.
- Diseñar y moderar un grupo focal, y analizarlo por intercambios.
- Producir notas de campo que separen lo observado de lo interpretado.
- Delimitar un caso, justificar su selección y graduar el alcance de tus conclusiones.
- Redactar una sección de rigor coherente con tu enfoque y elegir entre COREQ y SRQR para reportar.

## El hilo entre las clases

El bloque va de lo más pequeño a lo que sostiene el conjunto. Se empieza por el **segmento** y su etiqueta (01) y se sube hasta el **argumento** que esas etiquetas permiten construir (02). Con el análisis en la mano se amplían las maneras de producir material: la **conversación entre pares** (03) y la **práctica observada** (04). Después se retrocede a una decisión anterior a cualquier dato, **qué unidad estudiar** y hasta dónde habla (05), y se termina por **defender todo lo anterior ante quien duda** (06).

## Debates abiertos

No hay acuerdo sobre con qué criterios juzgar este trabajo. Se discute si la fiabilidad entre codificadores tiene lugar en análisis interpretativos, si la saturación sirve para justificar tamaños de muestra y si debe existir un conjunto único de criterios para toda la investigación cualitativa. También está en discusión hasta dónde se puede generalizar desde un caso, cuánto campo hace falta para hablar de etnografía y cuánto altera la conducta el hecho de saberse estudiado, algo sobre lo que la evidencia sobre condiciones y magnitud es todavía limitada.

## Cómo estudiar el bloque

Haz las clases en orden y, si puedes, alrededor de una misma pregunta tuya, con material ficticio, público o expresamente autorizado. En cada clase, intenta el paso antes de leer cómo lo resuelve el ejemplo trabajado: codifica antes de ver los códigos, agrupa antes de ver el tema. Usa la IA para pedir explicaciones rivales, objeciones o crítica de una guía; reserva para ti la lectura del material, la interpretación y la conclusión. Si vas a recoger datos con personas reales, la revisión ética va antes: parte por [B34C01](../34-investigar-con-personas-en-chile/B34C01-comites-de-etica.md).

## Para dar el bloque por cerrado

El producto es una carpeta metodológica con: un libro de códigos con historial, un dossier con dos temas, un paquete de grupo focal, un cuaderno de campo de dos sesiones, un protocolo de estudio de caso y una sección de rigor.

Comprueba antes de cerrar:

- [ ] Otra persona aplicó o podría aplicar tu libro de códigos sin preguntarte nada.
- [ ] Cada afirmación lleva a extractos, intercambios o notas identificables, y el material en contra está informado.
- [ ] Ninguna conclusión afirma una frecuencia o magnitud poblacional que el diseño no produce.
- [ ] Nadie puede ser identificado o perjudicado por lo que entregas, y está declarado qué se compartió con una IA.
- [ ] Lo que declaras en la metodología es lo que hiciste.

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
