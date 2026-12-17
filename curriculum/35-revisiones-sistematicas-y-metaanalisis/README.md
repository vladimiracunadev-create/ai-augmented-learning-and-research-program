<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 35 — Revisiones sistemáticas y metaanálisis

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
![Las clases del bloque 35, en orden](../../assets/diagramas/bloques/B35.svg)
<!-- figura:fin -->


[← Bloque 34 · Investigar con personas en Chile](../34-investigar-con-personas-en-chile/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 36 · Construir y validar instrumentos →](../36-construir-y-validar-instrumentos/README.md)

## De qué trata

Este bloque se ocupa de contestar una pregunta con lo que otros ya investigaron, de manera que otra persona pueda repetir el camino y discutir la conclusión. Aquí el dato son estudios, y lo que se aprende es la secuencia completa: fijar las reglas antes de ver los resultados, encontrar y seleccionar sin perder nada por el camino, sacar las cifras y juzgar cómo se produjeron, combinarlas cuando corresponde y decir cuánto se le puede creer al resultado.

Son cinco clases de cuatro horas que siguen una misma revisión ficticia, la de Javiera sobre tutorías entre pares y rendimiento en matemáticas de primer año. Se trabaja con documentos, planillas, artículos y tres scripts de Python que se ejecutan con uv: dos usan solo la biblioteca estándar y el del metaanálisis, NumPy y SciPy.

## Por qué está en este lugar de la ruta

El bloque da por vistas la [revisión del estado del arte](../04-metodologia-cientifica/B04C02-revision-del-estado-del-arte.md), que basta para ubicar la brecha de un anteproyecto, y la [búsqueda bibliográfica](../06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md), que enseña a construir la ecuación y deduplicar. La [revisión sistemática paso a paso](../20-tipologia-de-articulos-tesis-y-publicaciones/B20C04-revision-sistematica-paso-a-paso.md) y la [introducción al metaanálisis](../20-tipologia-de-articulos-tesis-y-publicaciones/B20C05-metanalisis.md) dieron la visión de conjunto; aquí se lleva al nivel de una tesis cuyo resultado es la síntesis misma. Viene después de [investigar con personas en Chile](../34-investigar-con-personas-en-chile/README.md), que trata de producir datos propios, y antes de [construir y validar instrumentos](../36-construir-y-validar-instrumentos/README.md), que se ocupa de con qué se miden.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B35C01 · Protocolo de una revisión sistemática](B35C01-protocolo-de-revision-sistematica.md) | Escribir, fechar y registrar o depositar el protocolo antes de ver los resultados | 4 | [Ver](../../solutions/B35C01.md) |
| [B35C02 · Buscar y cribar con PRISMA](B35C02-buscar-y-cribar-con-prisma.md) | Ejecutar una búsqueda exhaustiva y una selección por dos personas con números que cuadren | 4 | [Ver](../../solutions/B35C02.md) |
| [B35C03 · Extracción de datos y riesgo de sesgo](B35C03-extraccion-y-riesgo-de-sesgo.md) | Extraer con trazabilidad y juzgar el riesgo de sesgo de cada resultado con la herramienta de su diseño | 4 | [Ver](../../solutions/B35C03.md) |
| [B35C04 · Combinar resultados: metaanálisis](B35C04-metaanalisis.md) | Calcular, comprobar e informar un metaanálisis de efectos fijos y aleatorios | 4 | [Ver](../../solutions/B35C04.md) |
| [B35C05 · Certeza de la evidencia e informe de la revisión](B35C05-certeza-e-informe-de-la-revision.md) | Valorar con GRADE la confianza en cada resultado y redactar el informe según PRISMA 2020 | 4 | [Ver](../../solutions/B35C05.md) |

En total son unas 20 horas sugeridas, adaptables. Esas horas alcanzan para aprender el método y practicarlo; una revisión completa de tesis toma bastante más. Abre cada solución solo después de tu propio intento.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B35C01 · Protocolo de una revisión sistemática

La pregunta es cómo escribir las reglas de manera que, si la intervención no sirviera, la revisión permitiera descubrirlo. La idea central es derivar los criterios de elegibilidad de una pregunta PICO, definir el desenlace principal y depositar todo con fecha antes de ejecutar. El ejemplo reescribe un protocolo ficticio que excluía, sin mala intención, justo los estudios con resultados nulos, y lo somete a un piloto con otra persona.

Lo que cuesta es escribir criterios que se puedan aplicar tapando la columna de resultados, declarar qué se había leído ya y cambiar el plan solo con enmiendas fechadas. También hay que saber dónde registrar: PROSPERO pide un desenlace relacionado con la salud. Deja lista la promesa que B35C02 tiene que cumplir.

### B35C02 · Buscar y cribar con PRISMA

Pregunta cómo llegar de todo lo que devuelven las bases a los estudios incluidos sin que nada desaparezca en silencio. La idea central es distinguir registro, informe y estudio, y cribar en dos pasadas y por dos personas independientes. El ejemplo reconstruye con un script un flujo ficticio de 1.176 registros a 7 estudios y calcula el acuerdo de calibración.

Lo difícil es no tranquilizarse con un porcentaje alto: dos personas pueden coincidir en 92,5% de los registros y solo en 58,3% de lo que alguna quiso incluir. Se apoya en [B06C01](../06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md) para las ecuaciones y entrega los incluidos a B35C03.

### B35C03 · Extracción de datos y riesgo de sesgo

Son dos preguntas: si la cifra está bien sacada del artículo y si la forma en que se produjo pudo alejarla de la verdad. La idea central es que son controles distintos, uno con formulario, trazabilidad y doble extracción, el otro por dominios con RoB 2 o ROBINS-I según el diseño. El ejemplo sigue un estudio ficticio en el que un error estándar copiado como desviación estándar lleva el efecto de 0,44 a 3,10, y en el que la cifra correcta sigue en riesgo serio porque los alumnos eligieron si asistir.

Cuesta juzgar por resultado y con cita, y no compensar un fallo grave con los dominios que salieron bien. De aquí salen las cifras de B35C04 y el insumo del primer dominio de B35C05.

### B35C04 · Combinar resultados: metaanálisis

La pregunta es cuánto es el efecto, con qué incertidumbre y cuánto cambia de un estudio a otro. La idea central es la diferencia entre efecto fijo y efectos aleatorios, y entre el intervalo de confianza de la media y el intervalo de predicción. El ejemplo calcula seis ensayos ficticios: la media es 0,30 con intervalo HKSJ de 0,04 a 0,55, mientras que el efecto en un lugar nuevo podría estar entre −0,25 y 0,84.

Lo que cuesta es no elegir el modelo o el intervalo después de haberlos visto, y no prometer a una facultad el efecto promedio. Toma lo extraído en B35C03 y deja a B35C05 la pregunta de cuánto creerle a ese 0,30.

### B35C05 · Certeza de la evidencia e informe de la revisión

Pregunta qué palabra se puede firmar en la conclusión. La idea central es GRADE: un nivel de certeza por desenlace, con un punto de partida según el diseño y razones explícitas para bajar o subir. El ejemplo lleva la revisión de Javiera de «evidencia sólida» a «podrían mejorar, con certeza baja», por riesgo de sesgo e inconsistencia, y mantiene en la tabla el desenlace que ningún estudio midió.

Cuesta no contar dos veces el mismo problema, no confundir «no hay evidencia de efecto» con «no hay efecto» y separar la certeza de la recomendación. Reúne lo anterior: el protocolo de B35C01, el flujo de B35C02, los juicios de B35C03 y la heterogeneidad de B35C04, en un informe según PRISMA 2020.

## Al terminar podrás

- Escribir y depositar un protocolo con criterios que otra persona pueda aplicar, y enmendarlo a la vista.
- Ejecutar una búsqueda reportable y un cribado por duplicado cuyos conteos cuadren.
- Leer un acuerdo entre revisores mirando la tabla de 2×2 y los desacuerdos.
- Extraer cifras con página y tabla de origen, distinguiendo desviación estándar de error estándar.
- Elegir entre RoB 2 y ROBINS-I y justificar un juicio de riesgo de sesgo por dominio.
- Calcular un metaanálisis con heterogeneidad, intervalo de predicción y exclusión por turno.
- Valorar la certeza con GRADE, escribir una conclusión acorde y reportar según PRISMA 2020.

## El hilo entre las clases

El bloque sigue el orden en que se puede arruinar una revisión. Primero se cierran **las reglas**, antes de que haya resultados que las tienten (01). Con ellas se decide **qué estudios entran** (02) y después **qué dice cada uno y cuánto puede estar torcido** (03). Solo entonces tiene sentido preguntar **qué dicen todos juntos** (04). Se termina por **cuánto creerle a eso y cómo escribirlo** (05), que es donde una estimación se convierte en una conclusión.

## Debates abiertos

Varias decisiones de este bloque no están cerradas. Dos equipos pueden aplicar la misma herramienta de riesgo de sesgo o el mismo GRADE y llegar a juicios distintos. Se discute cuánto puede delegarse el cribado en herramientas de automatización y cómo probarlas. Con pocos estudios, el intervalo de efectos aleatorios depende del método con que se calcule. Y varias de estas herramientas nacieron en salud: cuánto hay que adaptarlas para educación, políticas públicas o ingeniería, incluido el punto de partida por diseño en GRADE, es materia de discusión en cada disciplina.

## Cómo estudiar el bloque

Haz las clases en orden y, si puedes, alrededor de una misma pregunta tuya y acotada; si no tienes una, sigue la de Javiera. Consigue a otra persona para el piloto de criterios, el cribado y la extracción: trabajar de a dos es parte de lo que se aprende. Ejecuta los scripts y predice la salida antes de mirarla. Usa la IA para atacar tu protocolo, ubicar campos o contrastar el borrador con PRISMA; verifica toda cifra contra el PDF y reserva para ti los juicios de sesgo, la certeza y la conclusión.

## Para dar el bloque por cerrado

El producto es una revisión en pequeño, real o sintética, con: un protocolo fechado, un diagrama de flujo con sus estrategias de búsqueda, una tabla de extracción con riesgo de sesgo, un metaanálisis reproducible y una tabla de resumen de hallazgos con su conclusión y la lista PRISMA 2020 completada.

Comprueba antes de cerrar:

- [ ] El protocolo es anterior a lo que dice anteceder, y cada cambio posterior está declarado como enmienda.
- [ ] Cada caja del diagrama de flujo se deriva de la anterior, y ningún estudio está contado dos veces.
- [ ] Cada cifra que entra al cálculo lleva de vuelta a su página y tabla, y cada juicio de sesgo, a una cita.
- [ ] El efecto combinado va acompañado de su heterogeneidad, y ninguna frase promete ese efecto en un lugar particular.
- [ ] El verbo de la conclusión corresponde a la certeza, y los desenlaces sin datos siguen en la tabla.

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
