<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 26 — Metaciencia y transformación del sistema académico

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
![Las clases del bloque 26, en orden](../../assets/diagramas/bloques/B26.svg)
<!-- figura:fin -->


[← Bloque 25](../25-metricas-bibliometricas-citas-e-indice-h/) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 27 →](../27-laboratorio-autonomo-de-produccion-cientifica/README.md)


## De qué trata

Hasta aquí la ruta te ha enseñado a investigar, a escribir, a publicar y a leer las métricas con que se evalúa lo publicado. Este bloque da un paso atrás y convierte todo ese sistema en objeto de estudio. Las preguntas cambian de «¿cómo hago un artículo?» a «¿qué probabilidad hay de que un artículo como este sea cierto?», «¿qué parte del trabajo científico abarata de verdad la IA?», «¿qué futuros son plausibles para la formación doctoral?» y «¿cómo se fabrica, sin mentir en ningún dato, un resultado falso?».

Es un bloque de razonamiento. Hay algo de aritmética y dos o tres scripts cortos de biblioteca estándar, pero la competencia central es distinguir entre lo que se ha medido, lo que se sigue de un modelo bajo supuestos y lo que es una apuesta sobre el futuro. Las cifras de los ejemplos son sintéticas y están rotuladas como tales.

## Por qué está en este lugar de la ruta

Viene después del [bloque 25, sobre métricas y bibliometría](../25-metricas-bibliometricas-citas-e-indice-h/), porque ya sabes qué cuentan los indicadores y puedes preguntarte qué conductas incentivan. Y va antes del [bloque 27, el laboratorio de producción](../27-laboratorio-autonomo-de-produccion-cientifica/README.md), por una razón práctica: protocolos, manifiestos, registros de afirmaciones y planes de replicación parecen burocracia mientras no has visto qué fallos previenen. Este bloque te enseña los fallos; el siguiente, los procedimientos.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B26C01 — Estudio de la ciencia y reproducibilidad](B26C01-estudio-de-la-ciencia-y-reproducibilidad.md) | Analizar científicamente la producción de ciencia | 4 | [Solución](../../solutions/B26C01.md) |
| [B26C02 — Disrupción, acceso y nuevas barreras](B26C02-disrupcion-acceso-y-nuevas-barreras.md) | Analizar qué tiempos reduce la IA y cuáles permanecen | 4 | [Solución](../../solutions/B26C02.md) |
| [B26C03 — Escenarios de evolución del doctorado](B26C03-escenarios-de-evolucion-del-doctorado.md) | Modelar futuros plausibles sin presentar predicciones como hechos | 4 | [Solución](../../solutions/B26C03.md) |
| [B26C04 — Prácticas cuestionables de investigación](B26C04-practicas-cuestionables-de-investigacion.md) | Identificar p-hacking, HARKing y flexibilidad analítica | 4 | [Solución](../../solutions/B26C04.md) |

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B26C01 — Estudio de la ciencia y reproducibilidad

La pregunta es qué puedes creer cuando todo lo que encuentras sobre un tema apunta en la misma dirección. La idea central es que la literatura visible es la salida de un filtro: con las mismas mil hipótesis puestas a prueba, el lector puede ver un 9,5 % o un 100 % de resultados positivos según cuántos nulos se publiquen, sin que cambie la proporción de positivos que son verdaderos. De ahí salen las distinciones entre reejecutar, reimplementar, comprobar robustez y replicar.

Lo que cuesta es aceptar que un recuento de artículos a favor no es evidencia mientras no conozcas el denominador. Conecta hacia atrás con la bibliometría de B25 y hacia delante con todo el bloque 27, sobre todo con B27C01 y B27C05.

### B26C02 — Disrupción, acceso y nuevas barreras

La pregunta es cuánto se acorta una investigación cuando una de sus tareas se vuelve diez veces más rápida. La idea central es de ruta crítica: el total lo gobierna la fracción que no se acelera, a la que se suman esperas y trabajo nuevo de auditoría. El ejemplo trabajado pasa de 400 a 260 horas aunque la mejor etapa se acelera por seis.

Lo difícil es no oscilar entre el entusiasmo y el escepticismo, y medir: qué barrera, para quién, con qué evidencia. Introduce además la diferencia entre rendir con ayuda y haber aprendido, que reaparece cada vez que la ruta exige una prueba sin IA. Alimenta directamente los escenarios de B26C03.

### B26C03 — Escenarios de evolución del doctorado

La pregunta es cómo asesorar una decisión institucional sobre un futuro incierto sin inventar probabilidades. La idea central es escribir escenarios condicionales, localizar sus supuestos portantes, ponerles indicadores con umbral y buscar acciones que sean aceptables en varios de ellos y reversibles.

Lo que cuesta es renunciar al titular. Ni «la IA acabará con el doctorado» ni «nada cambiará» sobreviven a descomponer el doctorado en sus funciones. La clase exige además separar lo tecnológicamente posible de lo jurídicamente reconocido: qué puede otorgar una institución depende de normas que hay que comprobar vigentes. Conecta con B26C02, del que toma los costos, y con el bloque 30, que retoma los nuevos paradigmas de formación.

### B26C04 — Prácticas cuestionables de investigación

La pregunta es cómo puede ser engañoso un artículo en el que no se inventó ningún dato. La idea central es la regla de selección: cinco análisis correctos, de los que se informa solo el que cruzó el umbral, tienen alrededor de un 22,6 % de probabilidad de producir un falso hallazgo cuando no hay ningún efecto. P-hacking, HARKing y flexibilidad analítica son tres formas de ocultar esa selección o esa cronología.

Lo difícil es la proporción: nombrar la práctica sin convertirla en acusación de fraude y sin prohibir la exploración, que es legítima cuando se declara. Cierra el bloque porque da la explicación a nivel de un solo estudio de lo que B26C01 describía a nivel de una literatura, y prepara B27C01, B27C05 y B28C02.

## Al terminar podrás

- Explicar qué comprobación detecta qué clase de error, y cuál no.
- Calcular el valor predictivo de un resultado positivo bajo supuestos explícitos.
- Estimar el ahorro real de introducir IA en un proyecto, incluyendo verificación y esperas.
- Redactar escenarios condicionales con indicadores y criterio de revisión.
- Reconocer p-hacking y HARKing en un manuscrito y proponer una redacción honesta.
- Separar, en cualquier texto sobre el futuro de la ciencia, medición, modelo y opinión.

## El hilo entre las clases

Las cuatro clases repiten una misma operación a escalas distintas: preguntar por lo que no está a la vista. En C01 faltan los estudios no publicados. En C02 faltan las horas que nadie incluyó en la estimación. En C03 faltan los supuestos que sostienen el relato sobre el futuro. En C04 faltan los análisis que se probaron y no se contaron. En los cuatro casos, lo visible es correcto y la conclusión es errónea porque se razona como si lo visible fuera todo.

## Debates abiertos

No está resuelto cuánto mejoran la verdad de los resultados reformas como el preregistro o la exigencia de datos abiertos, más allá de aumentar su propio cumplimiento. Tampoco cuál es el efecto neto de la IA sobre quién puede investigar: baja barreras técnicas y puede congestionar la revisión. Se discute cómo medir el carácter disruptivo de la producción científica. Y sigue abierto cómo atribuir competencia individual cuando el trabajo se hace con asistencia intensiva. El bloque presenta estos puntos como debates; no los cierra.

## Cómo estudiar el bloque

Sigue el orden. En cada clase, lee el caso de apertura y escribe qué decidirías antes de continuar. Haz a mano los cálculos del ejemplo trabajado antes de ejecutar el script. Resuelve los ejercicios con la solución plegada. Deja para el final la prueba de autonomía, sin IA, y abre el archivo de solución solo después de haber escrito tu respuesta.

Conviene elegir un único tema de tu área y usarlo en las cuatro clases: su literatura en C01, su flujo de trabajo en C02, su futuro institucional en C03 y uno de sus artículos en C04. Cuenta con unas 16 horas, ampliables según diagnóstico.

## Para dar el bloque por cerrado

Producto: un dossier con cuatro piezas, que son los productos de evaluación de cada clase: protocolo de metainvestigación, mapa de barreras con protocolo comparativo, informe prospectivo con supuestos y auditoría de flexibilidad analítica.

Comprobaciones antes de pasar al bloque 27:

- [ ] Toda cifra del dossier lleva fuente verificada o el rótulo de supuesto o dato sintético.
- [ ] Los criterios de análisis están fechados antes de mirar los resultados.
- [ ] Ninguna frase sobre el futuro está escrita como hecho.
- [ ] Cada conclusión indica qué observación te haría cambiarla.
- [ ] Otra persona ha leído la auditoría de C04 y no encuentra acusaciones que los datos no autoricen.
- [ ] Puedes defender oralmente, sin IA y en cinco minutos, por qué doce artículos positivos pueden no significar nada.

El cierre es interno al programa. No constituye acreditación ni reconocimiento oficial.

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
