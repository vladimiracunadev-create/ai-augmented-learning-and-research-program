<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 07 — Laboratorios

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
![Las clases del bloque 07, en orden](../../assets/diagramas/bloques/B07.svg)
<!-- figura:fin -->


[← Bloque 06 · Motor de conocimiento](../06-motor-de-conocimiento/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 08 · Evaluación →](../08-evaluacion/README.md)

## De qué trata

Este bloque se ocupa del momento en que una afirmación tiene que salir de unos datos y de un procedimiento. Ahora toca producir un número, una tabla o una figura y poder responder por ellos: de dónde salieron, cómo se obtienen otra vez, qué dicen y qué no dicen.

Son siete clases y ninguna exige infraestructura especial. Se trabaja con archivos de texto, Python 3.11 o superior con su biblioteca estándar, Git para la clase de control de versiones (B07C06) y datos sintéticos. Un laboratorio pequeño permite comprobar a mano cada resultado.

## Por qué está en este lugar de la ruta

El bloque viene después de [metodología científica](../04-metodologia-cientifica/B04C03-diseno-y-analisis-de-investigacion.md), que enseña a diseñar, y después del [motor de conocimiento](../06-motor-de-conocimiento/B06C03-grafos-y-gestion-de-contradicciones.md), que introduce la preocupación por la procedencia de lo que se sabe. Aquí esa preocupación se aplica a lo que produces tú. Y viene antes de [evaluación](../08-evaluacion/README.md), porque no tiene sentido discutir cómo calificar un trabajo empírico si el trabajo no puede inspeccionarse.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B07C01 · Entorno reproducible](B07C01-entorno-reproducible.md) | Preparar un laboratorio verificable | 3 | [Ver](../../solutions/B07C01.md) |
| [B07C02 · Estadística descriptiva e incertidumbre](B07C02-estadistica-descriptiva-e-incertidumbre.md) | Interpretar variabilidad sin exagerar | 3 | [Ver](../../solutions/B07C02.md) |
| [B07C03 · Simulación y experimentos controlados](B07C03-simulacion-y-experimentos-controlados.md) | Probar mecanismos con escenarios | 3 | [Ver](../../solutions/B07C03.md) |
| [B07C04 · Limpieza y documentación de datos](B07C04-limpieza-y-documentacion-de-datos.md) | Transformar datos sin perder procedencia | 4 | [Ver](../../solutions/B07C04.md) |
| [B07C05 · Visualización honesta](B07C05-visualizacion-honesta.md) | Elegir y auditar gráficos que no induzcan a error | 4 | [Ver](../../solutions/B07C05.md) |
| [B07C06 · Control de versiones para investigación](B07C06-control-de-versiones-para-investigacion.md) | Usar Git para reconstruir cualquier resultado | 4 | [Ver](../../solutions/B07C06.md) |
| [B07C07 · Estadística inferencial](B07C07-estadistica-inferencial.md) | Interpretar pruebas, valores p, intervalos y tamaños de efecto sin engañarse | 4 | [Ver](../../solutions/B07C07.md) |

En total son unas 25 horas sugeridas, adaptables. Abre cada solución solo después de tu propio intento.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B07C01 · Entorno reproducible

La pregunta es elemental y suele contestarse mal: si te piden dentro de seis meses el mismo resultado, ¿puedes obtenerlo? La idea central es que la salida depende de cosas que no están en tu código, como la versión del intérprete, los bytes exactos del archivo de entrada o la carpeta desde la que ejecutas, y que esas dependencias se declaran en un manifiesto breve. El ejemplo trabajado muestra dos archivos que se ven iguales y tienen huellas distintas.

Lo que cuesta es documentar cuando todavía todo funciona y parece innecesario. Conecta con B07C06, que añade el historial del código, y con [B11C02](../11-publicacion-cientifica/B11C02-replicacion-y-artefactos-abiertos.md), donde el laboratorio se comparte.

### B07C02 · Estadística descriptiva e incertidumbre

Pregunta qué puedes decir de un conjunto de valores sin decir de más. La idea central es separar tres cosas: dónde está el centro, cuánto difieren los casos entre sí y con qué precisión conoces la media. Dos talleres ficticios con el mismo promedio de 80 puntos sirven para ver que la decisión cambia por completo cuando se miran las notas.

Lo difícil es resistir los verbos causales al redactar. Se apoya en B07C01 para que los números sean regenerables y prepara B07C05, donde esas mismas distinciones se vuelven decisiones de dibujo.

### B07C03 · Simulación y experimentos controlados

La pregunta es qué se gana fabricando un mundo de juguete en el que tú conoces la verdad. La idea central es que una simulación produce enunciados condicionales: si el abandono funciona así, entonces la media se infla tanto. El ejemplo, de unas quince líneas de Python, mantiene constante el efecto de un curso y hace subir la media de quienes terminan solo cambiando quién abandona.

Cuesta conservar el «si» al comunicar el resultado. Conecta hacia atrás con el diseño de investigación de B04C03 y hacia adelante con [B13C02](../13-analitica-de-aprendizaje/B13C02-diseno-comparativo-de-intervencion.md), donde la misma pregunta se plantea con personas.

### B07C04 · Limpieza y documentación de datos

Pregunta cómo tomar decisiones inevitables sobre datos imperfectos sin volverlas invisibles. La idea central es un flujo en una sola dirección: crudo intacto, reglas escritas en código, capa derivada que se puede borrar y regenerar, y una bitácora con filas afectadas y motivo. Se distinguen acciones de riesgo creciente: normalizar, excluir, marcar como faltante y sustituir.

Lo que cuesta es aceptar un «no lo sé» en la tabla en lugar de rellenar con un valor verosímil. Conecta con B07C02, porque cada regla cambia n y los resúmenes, y con [B29C02](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C02-licencias-derechos-privacidad-y-permisos.md) cuando los datos son de personas.

### B07C05 · Visualización honesta

La pregunta es si la historia que cuenta el dibujo es la misma que cuenta la tabla. La idea central es que un gráfico codifica valores en propiedades visuales, y que algunas elecciones, como truncar el eje de unas barras, cambian la impresión sin cambiar ningún dato. El ejemplo cuantifica cómo una diferencia de 82 a 86 puede verse como el triple.

Cuesta renunciar a la figura más persuasiva cuando es la que favorece tu posición. Se apoya en B07C02 para decidir qué dispersión mostrar y reaparece en [B11C01](../11-publicacion-cientifica/B11C01-escritura-cientifica.md), donde las figuras entran en un manuscrito.

### B07C06 · Control de versiones para investigación

Pregunta con qué estado exacto del proyecto salió el número que informaste. La idea central es usar pocos elementos de Git con disciplina: commits pequeños con mensajes que expliquen la decisión y una etiqueta puesta el día en que se envía algo. El ejemplo recupera un 80,0 informado cuando el proyecto actual ya produce 89,5.

Lo que cuesta es el hábito, y también recordar lo que Git no hace: no guarda el entorno, no debe guardar datos personales y no convierte en correcto un análisis. Reúne manifiesto, reglas de limpieza y figuras bajo un mismo estado recuperable.

### B07C07 · Estadística inferencial

La pregunta es qué puedes afirmar más allá de los casos que mediste. La idea central es leer en orden la magnitud, el intervalo de confianza y recién después el valor p, sabiendo qué contesta cada uno. El ejemplo compara dos grupos ficticios con una prueba de permutación y un bootstrap de biblioteca estándar, y cae a propósito en la zona incómoda: 5 puntos de diferencia, p = 0,09 y un intervalo que incluye el cero y también efectos grandes.

Lo que cuesta es no convertir «no significativo» en «no hay efecto». Se apoya en B07C02 para la dispersión y en B07C03 para pensar en repeticiones con azar, y cierra el bloque con la conclusión que se escribe sobre todo lo anterior.

## Al terminar podrás

- Entregar un análisis pequeño que otra persona ejecute siguiendo solo tus instrucciones.
- Informar centro, dispersión y tamaño muestral, y redactar la conclusión con el alcance que corresponde.
- Interpretar un valor p, un intervalo de confianza y un tamaño de efecto, e informarlos juntos.
- Construir una simulación simple para poner a prueba una explicación y describir su sensibilidad a un supuesto.
- Limpiar un conjunto de datos dejando reglas, conteos y procedencia.
- Producir y auditar figuras, incluido su pie y su texto alternativo.
- Recuperar con Git el estado que produjo un resultado informado.

## El hilo entre las clases

El bloque sigue la vida de un resultado. Primero se asegura que pueda **volver a producirse** (01). Después se aprende a **leerlo** sin exagerar (02) y a **desconfiar de su explicación más cómoda** construyendo mundos donde esa explicación es falsa (03). Con eso se retrocede al origen, los **datos imperfectos** de los que sale (04), se avanza hacia su forma más persuasiva y más peligrosa, la **figura** (05), después se aprende a **fijar todo en el tiempo** (06) y se termina por decidir **qué se puede inferir** más allá de la muestra (07).

## Debates abiertos

No hay acuerdo completo sobre cuánto exigir. Un estándar de reproducibilidad alto tiene costos que pesan más sobre quien investiga sin equipo ni financiamiento, y hay datos que no pueden compartirse por razones legítimas. También se discute cómo comunicar incertidumbre a públicos no especializados sin paralizar una decisión, cuándo es aceptable imputar valores faltantes y qué significa reproducir un análisis en el que intervino un modelo de lenguaje remoto que puede cambiar sin aviso.

## Cómo estudiar el bloque

Haz las clases en orden y con un solo proyecto de juguete que crezca: el mismo CSV sintético puede acompañarte de la primera a la última. En cada clase, ejecuta el ejemplo trabajado antes de leer su interpretación y escribe tu predicción de la salida. Usa la IA para pedir objeciones y explicaciones de errores; reserva para ti la decisión sobre reglas de limpieza, ejes y conclusiones.

## Para dar el bloque por cerrado

El producto es una carpeta de laboratorio con: manifiesto de entorno, datos crudos sintéticos intactos, script de limpieza con bitácora, análisis con resumen descriptivo, una figura con pie completo y un historial de Git con al menos una etiqueta.

Comprueba antes de cerrar:

- [ ] Otra persona regeneró el resultado principal desde una copia limpia.
- [ ] Los conteos de la bitácora cuadran con las filas recibidas y analizadas.
- [ ] Ninguna frase del informe afirma causalidad que el diseño no sostenga.
- [ ] Todos los datos sintéticos están rotulados como tales.
- [ ] Desde la etiqueta se recupera la cifra informada.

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
