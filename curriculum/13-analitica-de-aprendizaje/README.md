<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 13 — Analítica de aprendizaje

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
![Las clases del bloque 13, en orden](../../assets/diagramas/bloques/B13.svg)
<!-- figura:fin -->


[← Bloque 12: Investigación interdisciplinaria](../12-investigacion-interdisciplinaria/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 14: Ética, seguridad y gobernanza →](../14-etica-seguridad-y-gobernanza/README.md)


## De qué trata

Este bloque se ocupa de una pregunta que parece sencilla y no lo es: ¿cómo sabes que alguien aprendió? En un programa que usa IA la pregunta se vuelve más exigente, porque una persona puede producir trabajo excelente con asistencia y no poder hacer lo mismo sola. Las horas bajan, los entregables mejoran y, sin embargo, la competencia puede no estar ahí.

La analítica de aprendizaje, tal como se trabaja aquí, no consiste en montar tableros. Consiste en cuatro disciplinas encadenadas: definir qué se mide, organizar la comparación de modo que una diferencia signifique algo, decidir qué hacer con resultados imperfectos y mirar de frente a las personas que faltan en la tabla. Todo puede practicarse con lápiz, con la biblioteca estándar de Python y con los [datos sintéticos del repositorio](../../datasets/synthetic_learning.csv), sin recoger información de nadie.

## Por qué está en este lugar de la ruta

Llegas aquí después de haber trabajado evaluación, independencia cognitiva, publicación e investigación interdisciplinaria. Ya sabes construir una tarea evaluable y por qué importa la prueba sin IA; ahora aprendes a agregar esas evidencias sin hacerles decir más de lo que dicen.

Va antes del bloque de ética por una razón práctica: es difícil discutir en serio qué riesgos tiene un estudio si no sabes todavía qué estudio querrías hacer. Y va antes del bloque de validación porque evaluar el programa completo, al final, usa las cuatro herramientas de este bloque a la vez. Ningún laboratorio de aquí autoriza a reclutar personas: esa frontera se trabaja en el bloque 14.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B13C01 — Métricas de progreso](B13C01-metricas-de-progreso.md) | Medir dominio, tiempo y transferencia | 3 | [Solución](../../solutions/B13C01.md) |
| [B13C02 — Diseño comparativo de intervención](B13C02-diseno-comparativo-de-intervencion.md) | Comparar modalidades de enseñanza | 3 | [Solución](../../solutions/B13C02.md) |
| [B13C03 — Interpretación y mejora continua](B13C03-interpretacion-y-mejora-continua.md) | Tomar decisiones a partir de resultados limitados | 3 | [Solución](../../solutions/B13C03.md) |
| [B13C04 — Datos faltantes y abandono](B13C04-datos-faltantes-y-abandono.md) | Analizar quién deja de aparecer y qué sesgo introduce | 4 | [Solución](../../solutions/B13C04.md) |

En total, 13 horas sugeridas y adaptables.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B13C01 — Métricas de progreso

La pregunta es qué número tiene derecho a encabezar un informe de aprendizaje. La idea central es separar magnitudes que suelen mezclarse: desempeño asistido, desempeño autónomo, retención diferida, horas totales y tiempo hasta dominio. Con el dataset sintético verás que la modalidad con menos horas y mejor trabajo asistido puede ser la de peor retención.

Lo que cuesta es la disciplina de nombres: aceptar que una columna llamada `hours` no mide tiempo hasta dominio, o que «mejoró 36» y «mejoró 80 %» describen lo mismo con efectos retóricos distintos. Conecta hacia adelante con todo el bloque, porque las otras tres clases operan sobre estas definiciones, y con B15C02, donde un diccionario de campos se vuelve contrato de datos.

### B13C02 — Diseño comparativo de intervención

La pregunta es qué tendría que ser cierto para atribuir una diferencia entre grupos a la modalidad de enseñanza. La idea central es el contrafactual: necesitas una estimación creíble de qué habría pasado sin la intervención, y la forma más directa de conseguirla es asignar por azar, con bloques cuando la muestra es pequeña.

Lo que cuesta es renunciar a comparaciones cómodas, como el curso de la mañana contra el de la tarde, y aceptar que aleatorizar no arregla la contaminación ni el abandono. Conecta con B14C04, porque casi cualquier versión real de este diseño involucra personas, y con B16C02, donde estas decisiones se sellan antes de recoger datos.

### B13C03 — Interpretación y mejora continua

La pregunta es qué haces cuando el resultado llega y es contradictorio: menos tiempo y menos retención, por ejemplo. La idea central es que la regla de decisión se escribe antes que el resultado, con una métrica principal, guardas que no se compensan y criterios de parada. La salida es repetir, ajustar o detener, con un registro que diga qué evidencia haría revertir la decisión.

Lo que cuesta no es técnico: hay que poner por escrito cuánta pérdida de autonomía estarías dispuesto a aceptar, que es una decisión de valores. Conecta con B16C03, que aplica la misma lógica de priorización al programa completo.

### B13C04 — Datos faltantes y abandono

La pregunta es a quién no estás viendo. Un promedio de 78 entre quienes rindieron puede ser compatible con ninguna ventaja, o con una desventaja, para quien se inscribe. La idea central es razonar sobre el mecanismo de ausencia (al azar, condicional a lo observado o dependiente del propio resultado) y calcular un punto de quiebre: qué tendrían que haber obtenido los ausentes para que la conclusión cambie.

Lo que cuesta es convivir con que los datos observados no permiten decidir por sí solos cuál es el mecanismo. Conecta con B14C03, porque el abandono suele concentrarse en quien enfrenta barreras, y con B16C04, donde el denominador puede decidir si el programa parece enseñar.

## Al terminar podrás

- Escribir un diccionario de métricas que otra persona pueda usar para recalcular tu panel.
- Proponer un diseño comparativo y nombrar sus amenazas internas y externas con mecanismo.
- Construir una tabla de decisiones previa y aplicarla a resultados incómodos.
- Reconstruir el flujo de participantes y reportar la sensibilidad de una conclusión al abandono.

## El hilo entre las clases

Las cuatro clases siguen una misma cifra mientras se vuelve menos cómoda. En C01 es una media y aprendes qué significa. En C02 es una diferencia entre dos medias y aprendes qué hace falta para atribuirla. En C03 esa diferencia tiene que convertirse en una acción. Y en C04 descubres que la media se calculó sobre una parte de la gente, con lo que vuelves a preguntar por la definición de C01: ¿media de quiénes?

## Debates abiertos

Hay preguntas que el bloque plantea sin cerrar. Cuánto tiempo debe pasar para que una medición diferida sea informativa. Si la autonomía debe ser siempre la métrica principal, cuando muchas personas trabajarán permanentemente con asistencia y quizá la unidad relevante sea persona más herramienta. Cuánto puede generalizarse un efecto obtenido con una versión de un modelo que dejará de existir. Y hasta dónde es legítimo insistir para obtener datos de quien abandonó sin convertir la prevención del sesgo en presión sobre esa persona.

## Cómo estudiar el bloque

Hazlo en orden. Ten a mano una hoja de cálculo o calculadora y rehace cada ejemplo trabajado antes de leer su resultado. Ejecuta `python3 run.py report datasets/synthetic_learning.csv` desde la raíz y comprueba al menos una fila a mano. En cada clase escribe primero la prueba sin IA y abre la solución después. Si usas un asistente, pídele contraejemplos a tus conclusiones antes que confirmaciones.

## Para dar el bloque por cerrado

El producto integrador es un informe de cuatro páginas sobre una intervención educativa ficticia o sintética: panel con diccionario, diseño comparativo, decisión razonada y análisis de sensibilidad al abandono. Antes de darlo por terminado comprueba que:

- cada porcentaje tiene denominador explícito;
- los criterios de decisión aparecen antes que los resultados;
- ningún verbo causal excede lo que permite el diseño;
- todo dato inventado está rotulado como ficticio o sintético;
- otra persona puede recalcular al menos una tabla sin preguntarte nada.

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
