<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 23 — Ingeniería de papers asistida por IA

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
![Las clases del bloque 23, en orden](../../assets/diagramas/bloques/B23.svg)
<!-- figura:fin -->


[← Bloque 22](../22-identidad-reputacion-y-trayectoria-cientifica/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 24 →](../24-reconocimiento-academico-basado-en-contribuciones/README.md)


## De qué trata

Este bloque trata el manuscrito científico como un objeto de ingeniería: algo que tiene requisitos, una arquitectura, dependencias, pruebas, versiones y un procedimiento de entrega. La palabra «ingeniería» está elegida contra una idea muy extendida desde que existen los asistentes de IA, la de que escribir un paper consiste en obtener seis páginas de prosa convincente. La prosa convincente se volvió barata. Lo que sigue siendo caro es que cada frase corresponda a algo que ocurrió, que cada referencia exista y diga lo que se le atribuye, y que cada declaración la pueda firmar una persona.

El recorrido va de dentro hacia fuera. Primero se decide qué puede afirmar el texto y en qué sección. Después se construye el soporte técnico que mantiene unidos texto, datos y bibliografía. Luego el manuscrito se somete a crítica y se corrige sin esconder lo que salió mal. A continuación se escriben las tres piezas que leerá la mayoría de la gente. Y al final se arma el paquete que sale por la puerta, con sus declaraciones y sus responsables.

## Por qué está en este lugar de la ruta

El bloque llega después de la tipología de publicaciones, del ecosistema editorial y de la identidad científica (bloques 20 a 22). Ese orden importa: para diseñar un manuscrito conviene saber qué géneros existen, a qué destinos puede ir y con qué identificadores se firma. Y llega antes del reconocimiento por contribuciones (24) y de las métricas (25), porque esos dos bloques discuten cómo se valora y se cuenta lo que aquí se aprende a producir. Es difícil opinar con criterio sobre la evaluación de artículos sin haber armado uno con trazabilidad.

También prepara los bloques 27 y 28, sobre producción científica asistida y agentes. Quien automatiza un flujo que nunca ejecutó a mano suele automatizar sus errores.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---|---|
| [B23C01 — Arquitectura del manuscrito e IMRaD](B23C01-arquitectura-del-manuscrito-e-imrad.md) | Redactar un texto científico a partir de evidencias | 4 | [Ver](../../solutions/B23C01.md) |
| [B23C02 — LaTeX, Markdown, Word y referencias](B23C02-latex-markdown-word-y-referencias.md) | Crear manuscritos y citas reproducibles | 4 | [Ver](../../solutions/B23C02.md) |
| [B23C03 — Revisión editorial, defensa y respuesta a pares](B23C03-revision-editorial-defensa-y-respuesta-a-pares.md) | Corregir manuscritos sin esconder resultados negativos | 4 | [Ver](../../solutions/B23C03.md) |
| [B23C04 — Título, resumen y palabras clave](B23C04-titulo-resumen-y-palabras-clave.md) | Hacer encontrable un trabajo sin exagerarlo | 4 | [Ver](../../solutions/B23C04.md) |
| [B23C05 — Preparar un envío editorial](B23C05-preparar-un-envio-editorial.md) | Armar carta, declaraciones y paquete de envío | 4 | [Ver](../../solutions/B23C05.md) |

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B23C01 — Arquitectura del manuscrito e IMRaD

La pregunta es cómo pasar de una carpeta con datos y notas a un texto científico sin inventar nada en el camino. La idea central es que cada sección de IMRaD promete responder una pregunta distinta y que, antes de redactar, conviene escribir una tabla de afirmaciones con su evidencia y su estado: observado, interpretado o pendiente. El ejemplo trabajado parte de 40 consultas sintéticas y muestra qué título «paga» un resultado modesto.

Lo que cuesta es aceptar huecos. Un borrador generado por IA no tiene ninguno, y el tuyo, bien hecho, tendrá varios marcados como pendientes. Conecta con B23C04, donde ese argumento se comprime, y con el bloque 20, que recuerda que no todo género cabe en IMRaD.

### B23C02 — LaTeX, Markdown, Word y referencias

La pregunta es cómo trabajar con personas y herramientas distintas sin terminar con siete versiones incompatibles. La idea central es la distinción entre fuente canónica y artefactos derivados, acompañada de una disciplina de verificación de referencias en tres actos: resolver el identificador, cotejar metadatos y leer. El ejemplo usa un script corto de biblioteca estándar para descubrir tres errores de citas en una bibliografía que, contada a ojo, parecía cuadrar.

Lo que cuesta es renunciar a corregir «rapidito» en el PDF o en el DOCX exportado. Conecta con B23C01, cuya trazabilidad sostiene técnicamente, y con B23C05, donde los archivos se congelan para enviarse.

### B23C03 — Revisión editorial, defensa y respuesta a pares

La pregunta es qué hacer cuando una revisión te da la razón a medias. La idea central es clasificar cada objeción por lo que amenaza antes de responderla, ejecutar lo comprobable y propagar los resultados adversos hasta el título y el resumen. El caso trabajado es un clasificador que gana en inglés y pierde en portugués frente a una regla por palabras clave.

Lo que cuesta es emocional tanto como técnico: reescribir una contribución hacia algo menos vistoso. También exige saber declinar con argumentos una petición que no corresponde. Conecta con B24C02, donde la defensa reaparece como instrumento de evaluación, y con B28C02, sobre agentes revisores.

### B23C04 — Título, resumen y palabras clave

La pregunta es cómo lograr que un trabajo sea encontrado por quien lo necesita sin que sus primeras líneas prometan más que su diseño. La idea central es una escala de fuerza de la afirmación, que va de describir a generalizar un efecto, y la regla de no subir por encima del peldaño que el diseño permite. Se añade una prueba barata: entregar solo el resumen a otra persona y pedirle el titular de prensa que escribiría.

Lo que cuesta es que la versión fiel suele ser más larga y menos memorable que la exagerada. Conecta hacia atrás con B23C01 y hacia adelante con B25C04, porque existe una frontera entre hacer encontrable un trabajo y manipular su visibilidad.

### B23C05 — Preparar un envío editorial

La pregunta es qué tiene que estar verdadero, completo y coherente antes de pulsar «enviar». La idea central es que las declaraciones son afirmaciones de hechos: cada una necesita una persona que pueda hacerla y un respaldo, y si falta alguno el envío no sale. La clase recorre carta, contribuciones, conflictos, ética, datos, controles cruzados y un manifiesto de archivos.

Lo que cuesta es el calendario. Varias piezas tardan semanas y una, la revisión ética cuando se requiere, debe existir antes de recolectar los datos. Conecta con B23C03, que es lo que ocurre después, y con B22C01 y el bloque 21, sobre identificadores y destinos.

## Al terminar podrás

- Construir una tabla afirmación-evidencia y redactar un manuscrito a partir de ella.
- Mantener una fuente canónica y comprobar la correspondencia entre citas y bibliografía.
- Responder una revisión punto por punto, incluidos los resultados que te perjudican.
- Escribir título y resumen con la fuerza causal que tu diseño permite.
- Armar un paquete de envío con declaraciones respaldadas y decir cuándo no debe enviarse.

## El hilo entre las cinco clases

Las cinco clases aplican una misma pregunta a escalas diferentes: ¿de dónde sale esto? En C01 se le pregunta a una cifra; en C02, a un archivo y a una referencia; en C03, a una conclusión atacada; en C04, a un verbo; en C05, a una firma. Si te quedas con una sola habilidad del bloque, que sea la de poder contestarla sin improvisar.

## Debates abiertos

Cuánta asistencia de IA es compatible con la autoría y cómo debe declararse es materia en movimiento, con políticas editoriales que difieren y cambian. También está abierto si la revisión por pares, tal como existe, justifica su costo y qué parte de ella puede apoyarse en herramientas sin perder independencia o confidencialidad. Y hay una tensión sin resolución general entre prudencia y visibilidad: en sistemas que premian la atención, quien titula con cautela puede salir perjudicado frente a quien no lo hace. El bloque propone prácticas defendibles; no afirma que esas tensiones estén saldadas.

## Cómo estudiar el bloque

Trabaja con un único manuscrito a lo largo de las cinco clases, propio o sintético, y hazlo crecer. Sigue el orden propuesto. En cada clase intenta primero la pregunta de autonomía sin IA, después los ejercicios graduados y solo entonces abre la solución. Para C03, C04 y C05 consigue a otra persona durante media hora: la prueba del titular, la crítica y los errores sembrados en un paquete de envío funcionan mal a solas. Las veinte horas del catálogo son orientativas.

## Para dar el bloque por cerrado

**Producto:** una carpeta con fuente editable del manuscrito, bibliografía verificada, tabla afirmación-evidencia, carta de respuesta a una revisión, ficha de título y resumen y paquete de envío de práctica.

**Comprobaciones:**

1. Otra persona elige tres cifras al azar y llega desde cada una hasta su artefacto de origen.
2. Todas las claves de cita tienen entrada y tres referencias elegidas al azar pasan resolución, cotejo y lectura.
3. Ningún verbo del título o del resumen excede el diseño.
4. Los resultados adversos conocidos aparecen en el texto.
5. Cada declaración tiene responsable y respaldo, o figura como pendiente.
6. Puedes defender el manuscrito durante diez minutos sin asistencia.

El cierre es interno al programa: no equivale a revisión por pares, aceptación editorial ni acreditación.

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
