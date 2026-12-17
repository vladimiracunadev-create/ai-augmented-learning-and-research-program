<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 10 — Trayectorias avanzadas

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
![Las clases del bloque 10, en orden](../../assets/diagramas/bloques/B10.svg)
<!-- figura:fin -->


[← Bloque 09 · Independencia cognitiva](../09-independencia-cognitiva/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 11 · Publicación científica →](../11-publicacion-cientifica/README.md)


## De qué trata

Este bloque cambia la unidad de trabajo. Hasta aquí casi todo se podía practicar dentro de una sesión: distinguir evidencia de creencia, diseñar una práctica, evaluar una respuesta, comprobar qué sabes sin asistencia. Ahora la unidad es un proyecto que dura semanas, meses o años, y con la escala aparecen problemas que ninguna sesión muestra: elegir qué problema resolver, sostener una decisión técnica ante alguien que no la comparte, afirmar que algo es nuevo y organizar varios trabajos para que sumen.

Las tres clases recorren tres escalas. La primera se ocupa de **resolver bien** un problema complejo y dejar la solución documentada. La segunda, de **aportar** algo que no se sabía y exponerlo a la posibilidad de estar equivocado. La tercera, de **acumular**: diseñar una secuencia de proyectos en la que cada resultado cambie el siguiente.

Los nombres de las clases evocan niveles académicos (magíster, doctorado, posdoctorado) porque describen tipos de exigencia reconocibles. No son equivalencias: el programa no otorga grados, créditos ni acreditación. Los requisitos reales dependen de cada país, institución y año, y deben comprobarse en la normativa vigente.

## Por qué está en este lugar de la ruta

Llega después de [Independencia cognitiva](../09-independencia-cognitiva/README.md) por una razón práctica. En un proyecto largo es fácil delegar en una IA la formulación, el análisis y la redacción, y terminar con un producto que no puedes defender. Haber medido antes qué sostienes sin asistencia te da la herramienta para detectarlo.

Y llega antes de [Publicación científica](../11-publicacion-cientifica/README.md) porque no se puede escribir bien lo que no se ha delimitado. La mayoría de los problemas que parecen de redacción (un resumen que no se deja escribir, una discusión que divaga) son problemas de contribución mal definida, y esa definición se trabaja aquí.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B10C01 — Proyecto integrador tipo magíster](B10C01-proyecto-integrador-tipo-magister.md) | Resolver un problema de complejidad avanzada | 3 | [Solución](../../solutions/B10C01.md) |
| [B10C02 — Contribución de investigación doctoral](B10C02-contribucion-de-investigacion-doctoral.md) | Formular y evaluar una aportación original | 3 | [Solución](../../solutions/B10C02.md) |
| [B10C03 — Programa posdoctoral orientativo](B10C03-programa-posdoctoral-orientativo.md) | Construir una línea acumulativa | 3 | [Solución](../../solutions/B10C03.md) |

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B10C01 — Proyecto integrador tipo magíster

**Pregunta.** ¿Cómo se pasa de una petición («elige una base de datos») a una recomendación que otra persona puede comprobar? **Idea central.** Separar lo que descarta una alternativa (restricciones duras) de lo que la puntúa (criterios ponderados), medir con un protocolo común y calcular en qué punto cambiaría la decisión. El ejemplo trabaja una matriz sintética de tres alternativas y encuentra el peso de la latencia a partir del cual la ganadora deja de serlo.

**Qué cuesta.** Fijar criterios y pesos antes de tener una favorita, y renunciar a parte del alcance para que quede tiempo de evaluar. **Con qué conecta.** Su informe es el primer candidato para empaquetar en [B11C02](../11-publicacion-cientifica/B11C02-replicacion-y-artefactos-abiertos.md), y su análisis de sensibilidad prepara el umbral de relevancia de la clase siguiente.

### B10C02 — Contribución de investigación doctoral

**Pregunta.** ¿Qué puedes afirmar que es nuevo, y qué resultado te obligaría a retirarlo? **Idea central.** Una contribución es un cambio defendible en lo que una comunidad puede saber o hacer. Exige una brecha documentada, un comparador tratado con justicia y un criterio de refutación fechado antes de ver resultados. El ejemplo muestra cómo una ventaja aparente de cinco puntos se reduce a una diferencia de 0,010 en F1 cuando la referencia se ajusta con el mismo esfuerzo.

**Qué cuesta.** Aceptar que el titular se achique. Casi todo el valor de la clase está en aprender a escribir la versión mínima defendible. **Con qué conecta.** Se apoya en la disciplina de medición de B10C01 y anticipa [B11C03](../11-publicacion-cientifica/B11C03-revision-por-pares-y-respuesta.md), donde la objeción llega desde fuera, y [B11C05](../11-publicacion-cientifica/B11C05-resultados-nulos-y-negativos.md), donde el efecto no aparece.

### B10C03 — Programa posdoctoral orientativo

**Pregunta.** ¿Qué hace que tres proyectos sean una línea de investigación y no tres proyectos? **Idea central.** La acumulación se reconoce por un contrafactual: si el resultado anterior hubiera sido el opuesto, el proyecto siguiente sería distinto. La clase enseña a dibujar dependencias antes que calendarios, a distinguir depender de un artefacto de depender de un resultado y a poner hitos que puedan detener una rama. El ejemplo compara una arquitectura en cadena y otra en abanico con probabilidades ficticias.

**Qué cuesta.** Escribir de antemano cuándo abandonarás algo que te importa, y contar con honestidad cuántas personas hacen falta para el paralelismo que dibujaste. **Con qué conecta.** Encadena contribuciones como las de B10C02 y prepara la coordinación entre personas de [B12C03](../12-investigacion-interdisciplinaria/B12C03-proyecto-con-equipos-mixtos.md).

## Al terminar podrás

- Delimitar un problema complejo con actor, criterio de éxito y exclusiones explícitas.
- Construir y someter a sensibilidad una matriz de decisión.
- Formular un aporte en la forma «hasta ahora X; este trabajo muestra Y bajo condiciones Z».
- Detectar una comparación injusta y diseñar la justa.
- Fijar un criterio de refutación y reportar su incumplimiento.
- Dibujar un programa de proyectos con dependencias, ruta crítica e hitos de decisión.

## El hilo entre las tres clases

Las tres responden a la misma pregunta a escalas distintas: **¿qué tendría que ocurrir para que cambie de opinión?** En B10C01 la respuesta es un peso o un requisito que invierte la recomendación. En B10C02 es un resultado experimental que obliga a reducir la afirmación. En B10C03 es un hito que obliga a reformular o cerrar un proyecto. Quien termina el bloque debería haber incorporado el hábito de escribir esa condición antes de empezar, cuando todavía no tiene nada que defender.

## Debates abiertos

**¿Se puede evaluar la originalidad con independencia de la comunidad?** La clase propone procedimientos, pero qué cuenta como aporte suficiente lo deciden personas situadas en disciplinas e instituciones concretas.

**¿Cuánta planificación soporta la investigación?** Los hitos protegen contra la inversión sin fin y pueden, a la vez, cortar una línea lenta que habría dado fruto. No hay un umbral general.

**¿Qué autoría queda cuando la asistencia es intensa?** El bloque pide registrar el aporte humano y defender sin IA las decisiones centrales. Dónde está la línea entre asistencia aceptable y trabajo ajeno sigue en discusión y varía entre instituciones.

## Cómo estudiar el bloque

Usa un único problema propio para las tres clases. Delimítalo en la primera, formula en la segunda qué aportaría una versión de investigación de ese problema y diseña en la tercera los dos proyectos que lo seguirían. Las nueve horas sugeridas alcanzan para los artefactos de planificación; ejecutar un proyecto real tomará bastante más.

En cada clase, resuelve los ejercicios graduados antes de abrir las soluciones plegables y deja la prueba de autonomía para el final. Si usas IA, pídele objeciones antes que propuestas: en este bloque rinde más como contradictor que como autor.

## Para dar el bloque por cerrado

**Producto.** Un dossier con tres piezas: informe integrador reproducible, propuesta de contribución con criterio de refutación y hoja de ruta de investigación versionada.

**Comprobaciones.**

- [ ] Otra persona puede decir qué problema resuelves y qué dejaste fuera.
- [ ] Criterios, pesos y umbrales tienen fecha anterior a los resultados.
- [ ] La tabla de antecedentes incluye el trabajo que más amenaza tu novedad.
- [ ] Cada proyecto de la hoja de ruta tiene un hito con acción para el resultado desfavorable.
- [ ] Puedes defender oralmente, sin IA y en diez minutos, la decisión central de cada pieza.
- [ ] La asistencia recibida está declarada.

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
