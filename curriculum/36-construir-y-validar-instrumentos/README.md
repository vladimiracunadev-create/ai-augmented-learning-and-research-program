<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 36 — Construir y validar instrumentos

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
![Las clases del bloque 36, en orden](../../assets/diagramas/bloques/B36.svg)
<!-- figura:fin -->


[← Bloque 35 · Revisiones sistemáticas y metaanálisis](../35-revisiones-sistematicas-y-metaanalisis/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 37 · Herramientas de análisis →](../37-herramientas-de-analisis/README.md)

## De qué trata

Este bloque se ocupa de lo que hay que hacer para que el puntaje de un cuestionario signifique algo. El recorrido es el de una escala: se define un atributo que no se observa directamente, se escriben y depuran los ítems que lo representan, se examina con datos si esos ítems forman una o varias dimensiones, se estima con cuánto error mide cada puntaje y se decide qué se puede afirmar cuando el instrumento cambia de idioma o de población.

Son cuatro clases de cuatro horas. Dos incluyen un script de Python con datos sintéticos, cuya verdad se conoce porque se fabricó: uno usa numpy para alfa y omega, y el otro `factor_analyzer` para un análisis factorial exploratorio. Las otras dos se trabajan con documentos, tablas y cálculos que caben en una hoja. Ningún ejercicio pide aplicar una escala protegida sin permiso.

## Por qué está en este lugar de la ruta

El bloque da por vistos el [diseño de encuestas y entrevistas](../04-metodologia-cientifica/B04C08-diseno-de-encuestas-y-entrevistas.md), que enseña a preguntar y a hacer una entrevista cognitiva, y [validez y confiabilidad](../08-evaluacion/B08C03-validez-y-confiabilidad.md), que presenta la validez como un argumento sobre un uso. Aquí esas nociones se llevan a la producción de un instrumento propio o adaptado. Se apoya en la [estadística aplicada](../31-estadistica-aplicada/README.md), viene después de [revisiones sistemáticas y metaanálisis](../35-revisiones-sistematicas-y-metaanalisis/README.md) y antecede a [herramientas de análisis](../37-herramientas-de-analisis/README.md).

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B36C01 · Del constructo a los ítems](B36C01-del-constructo-a-los-items.md) | Pasar de un concepto abstracto a ítems trazables, revisados por jueces y listos para pilotar | 4 | [Ver](../../solutions/B36C01.md) |
| [B36C02 · Fiabilidad: alfa de Cronbach y omega](B36C02-fiabilidad-alfa-y-omega.md) | Calcular, elegir e informar alfa y omega sabiendo qué suponen y qué no pueden demostrar | 4 | [Ver](../../solutions/B36C02.md) |
| [B36C03 · Análisis factorial](B36C03-analisis-factorial.md) | Decidir cuántas dimensiones tiene una escala y leer e informar un análisis factorial exploratorio | 4 | [Ver](../../solutions/B36C03.md) |
| [B36C04 · Adaptar una escala a otro idioma o población](B36C04-adaptar-una-escala.md) | Planificar una adaptación con permisos, traducción documentada y evidencia de equivalencia antes de comparar puntajes | 4 | [Ver](../../solutions/B36C04.md) |

En total son unas 16 horas sugeridas, adaptables. Abre cada solución solo después de tu propio intento.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B36C01 · Del constructo a los ítems

La pregunta es qué se sabe de una persona que obtiene un puntaje alto. La idea central es que la definición precede a los ítems: qué es el constructo, qué no es, en quiénes se estudia y qué se esperaría observar. El ejemplo parte de veinte ítems ficticios sobre aislamiento académico que un modelo de lenguaje escribió en quince segundos y que sumaban cuatro cosas distintas, y los lleva por depuración, cinco jueces, índice de validez de contenido y entrevistas cognitivas.

Lo que cuesta es sacar de la escala causas y consecuencias que suenan bien, y no llamar «validado» a lo que solo tiene evidencia de contenido y comprensión. Se apoya en [B04C08](../04-metodologia-cientifica/B04C08-diseno-de-encuestas-y-entrevistas.md) y deja para B36C02 y B36C03 lo que solo se puede saber con respuestas.

### B36C02 · Fiabilidad: alfa de Cronbach y omega

Pregunta qué autoriza a decir un alfa de 0,78. La idea central es que alfa y omega estiman consistencia interna bajo supuestos y que ninguno demuestra unidimensionalidad. El ejemplo fabrica doce ítems que miden dos cosas casi independientes: juntos dan un alfa que pasa el umbral habitual, aunque los dos puntajes correlacionan 0,18, y la misma simulación muestra qué hacen un ítem invertido sin recodificar, los ítems repetidos y una muestra de 30 personas.

Cuesta mirar la dimensionalidad antes de calcular nada y resistir la tentación de borrar ítems hasta que el coeficiente suba. Toma los ítems que produce B36C01 y plantea el problema que B36C03 enseña a examinar.

### B36C03 · Análisis factorial

La pregunta es cuántas dimensiones tiene la escala y qué hacer con el ítem que no cabe en ninguna. La idea central es que un análisis factorial es una cadena de cinco decisiones (matriz, extracción, número de factores, rotación y trato de cada ítem) y que cada una puede cambiar la conclusión. El ejemplo muestra los mismos once ítems sin rotar y con rotación oblicua: cambia por completo la lectura, no cambian las comunalidades, y un ítem escrito sobre dos cosas carga en ambos factores.

Lo difícil es no tratar el nombre del factor como un resultado ni llamar confirmación a un ajuste obtenido en la misma muestra con que se exploró. Examina la dimensionalidad que B36C02 exigió y es la base de lo que B36C04 pide estudiar en la población destino.

### B36C04 · Adaptar una escala a otro idioma o población

Pregunta qué tiene que ocurrir para que una escala ajena se pueda usar aquí. La idea central es que primero van los permisos, después un proceso de traducción documentado y solo entonces la evidencia con datos, y que el nivel de invarianza que se sostenga decide qué comparaciones están habilitadas. El ejemplo, ficticio, rehace la adaptación de una escala de agotamiento docente e incluye un ítem sobre el viaje a casa que, a igual agotamiento, puntúa distinto en docentes rurales y urbanas.

Lo que cuesta es renunciar a comparar medias cuando la evidencia no lo permite, o a adaptar cuando el plazo no alcanza. Reúne todo lo anterior: los ítems de B36C01, la fiabilidad de B36C02 y la estructura de B36C03.

## Al terminar podrás

- Escribir la definición de un constructo de modo que otra persona decida si un ítem nuevo entra.
- Organizar un juicio de expertos e informar el índice de validez de contenido diciendo cómo se calculó.
- Calcular alfa y omega e informarlos por puntaje, con intervalo y con sus supuestos.
- Decidir cuántos factores retener con análisis paralelo y leer una matriz de patrón con rotación oblicua.
- Resolver qué permisos necesitas antes de administrar, traducir o publicar una escala.
- Planificar traducción, entrevistas cognitivas y piloto en la población destino.
- Acotar qué comparaciones entre grupos habilita la evidencia que tienes.

## El hilo entre las clases

El bloque sigue la vida de un puntaje. Se empieza por **qué debería significar**, antes de que haya ningún dato (01). Con respuestas en la mano se pregunta **con cuánta consistencia mide**, y se descubre que esa pregunta no puede contestarse bien sin otra (02). Esa otra es **cuántas cosas está midiendo**, que se examina con análisis factorial (03). Se termina por preguntar **si todo eso sigue valiendo en otro idioma o en otra población**, donde nada se hereda sin evidencia (04). El orden de exposición no es el de cálculo: en un análisis real, la dimensionalidad se mira antes de estimar la fiabilidad.

## Debates abiertos

Casi todo lo numérico tiene una parte de convención: cuántos jueces bastan, qué índice de validez de contenido es suficiente, qué valor de fiabilidad se acepta para cada uso. Se sigue discutiendo cuál debe ser el coeficiente de fiabilidad por defecto, qué variantes del análisis paralelo usar y qué cortes de ajuste exigir a un modelo confirmatorio. En adaptación es menos firme la receta exacta: cuánto aporta la retrotraducción y cuánta invarianza parcial es tolerable antes de que una comparación deje de sostenerse.

## Cómo estudiar el bloque

Haz las clases en orden y, si puedes, alrededor de un mismo constructo de tu tesis. Antes de ejecutar un script, escribe qué esperas que salga; después cambia un parámetro y explica qué se movió. Usa la IA para ampliar un banco de ítems, buscar preguntas dobles o revisar código, pero no aceptes de ella un coeficiente o una tabla de cargas que no salga de código que puedas ejecutar, ni le entregues una escala cuyos permisos no lo contemplen. Si vas a aplicar un instrumento a personas reales, la revisión ética va antes: parte por [B34C01](../34-investigar-con-personas-en-chile/B34C01-comites-de-etica.md).

## Para dar el bloque por cerrado

El producto es un expediente de instrumento con: un dossier de construcción con definición y banco de ítems, un informe de fiabilidad con script y semilla, un informe de análisis factorial exploratorio y un plan de adaptación con su situación de permisos.

Comprueba antes de cerrar:

- [ ] Cada ítem se puede rastrear a una parte de la definición y tiene su origen anotado.
- [ ] Miraste la dimensionalidad antes de sumar, y hay un coeficiente con intervalo por cada puntaje que interpretas.
- [ ] Están declarados matriz, extracción, criterio de retención, rotación e ítems eliminados con su motivo.
- [ ] Sabes por escrito qué te permite el titular de cada escala ajena que uses.
- [ ] No llamas validada a la escala ni anuncias comparaciones que tu evidencia no habilita.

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
