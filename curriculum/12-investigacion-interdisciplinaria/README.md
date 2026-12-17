<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 12 — Investigación interdisciplinaria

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
![Las clases del bloque 12, en orden](../../assets/diagramas/bloques/B12.svg)
<!-- figura:fin -->


[← Bloque 11 · Publicación científica](../11-publicacion-cientifica/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 13 · Analítica de aprendizaje →](../13-analitica-de-aprendizaje/README.md)


## De qué trata

Muchos problemas que importan no respetan la división en departamentos. Saber si un sistema de alerta temprana ayuda a los estudiantes requiere estadística, ingeniería, pedagogía y ética al mismo tiempo, y ninguna de ellas puede contestar sola. Este bloque enseña cuatro capacidades para trabajar en esa situación: representar un problema como sistema, trasladar modelos entre campos sin forzarlos, organizar a personas con competencias distintas y reunir hallazgos producidos con estándares diferentes.

El riesgo característico de la interdisciplina es la fluidez. Dos campos se conectan con facilidad en una conversación, y más todavía en una respuesta generada por un modelo de lenguaje. Que la conexión suene bien no dice nada sobre si es válida. Por eso cada clase termina en un artefacto que puede salir mal de manera visible: una predicción que no se cumple, un supuesto que falla, un desacuerdo sin responsable, una celda sin evidencia.

## Por qué está en este lugar de la ruta

Llega después de [Publicación científica](../11-publicacion-cientifica/README.md), porque presupone que sabes escribir una afirmación calibrada, leer un intervalo y distinguir asociación de efecto. Esas habilidades se vuelven más exigentes cuando el lector no comparte tu formación. Y antecede a [Analítica de aprendizaje](../13-analitica-de-aprendizaje/README.md), un terreno interdisciplinario por definición, donde métricas, diseño comparativo y decisiones educativas obligan a usar a la vez lo trabajado aquí.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B12C01 — Pensamiento sistémico](B12C01-pensamiento-sistemico.md) | Identificar interacciones, demoras y retroalimentación | 3 | [Solución](../../solutions/B12C01.md) |
| [B12C02 — Traducción entre disciplinas](B12C02-traduccion-entre-disciplinas.md) | Transferir modelos sin forzar equivalencias | 3 | [Solución](../../solutions/B12C02.md) |
| [B12C03 — Proyecto con equipos mixtos](B12C03-proyecto-con-equipos-mixtos.md) | Coordinar saberes y responsabilidades | 3 | [Solución](../../solutions/B12C03.md) |
| [B12C04 — Síntesis de evidencia entre disciplinas](B12C04-sintesis-de-evidencia-entre-disciplinas.md) | Integrar hallazgos producidos con estándares distintos | 4 | [Solución](../../solutions/B12C04.md) |

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B12C01 — Pensamiento sistémico

**Pregunta.** ¿Puede un comportamiento que atribuimos a una persona estar producido por la estructura en la que decide? **Idea central.** Acumulaciones, bucles y demoras generan conductas que no se deducen mirando las partes. El ejemplo simula a una estudiante que ajusta su esfuerzo con la misma regla razonable en dos escenarios: con información inmediata se acerca suavemente a su meta de 70 puntos; con dos semanas de demora sube a 85 y vuelve a caer a 65.

**Qué cuesta.** Poner signo, mecanismo y predicción a cada flecha, y aceptar que un diagrama convincente sigue siendo una hipótesis. **Con qué conecta.** Profundiza la confusión ya vista en [B11C01](../11-publicacion-cientifica/B11C01-escritura-cientifica.md) y entrega a B12C02 estructuras candidatas a ser trasladadas.

### B12C02 — Traducción entre disciplinas

**Pregunta.** ¿Qué parte de un modelo ajeno sigue siendo verdad en mi campo? **Idea central.** Hay al menos tres cosas que se pueden importar: una pregunta, una relación contable y una predicción cuantitativa. Cada una exige más comprobación que la anterior. El caso lleva la teoría de colas a un servicio de revisión de tesis: la ley de Little funciona para estimar la espera, mientras que la fórmula del modelo M/M/1 se equivoca por un factor nueve porque fallan sus supuestos.

**Qué cuesta.** Escribir unidades, buscar los supuestos portantes y preguntar a quien conoce el terreno por las semanas en que todo se comportó raro. **Con qué conecta.** Usa la mirada estructural de B12C01 y produce el glosario y la lista de falsos amigos que necesita un equipo en B12C03.

### B12C03 — Proyecto con equipos mixtos

**Pregunta.** ¿Cómo decide un equipo cuando sus miembros no están contestando la misma pregunta? **Idea central.** Clasificar el desacuerdo antes de resolverlo: empírico, semántico, de valores, de competencia o de recursos. Después, asignar derechos de decisión con un responsable por cuestión, vetos escritos de antemano y disensos registrados. El caso gira en torno a si un sistema de alerta de abandono debe usar la comuna de residencia como predictor.

**Qué cuesta.** Tener pronto las conversaciones incómodas: quién puede frenar el proyecto, quién firma y qué ocurre si el resultado contradice a quien dirige. **Con qué conecta.** Necesita la traducción de B12C02, retoma la planificación de [B10C03](../10-trayectorias-avanzadas/B10C03-programa-posdoctoral-orientativo.md) y deja organizado al equipo que hará la síntesis de B12C04.

### B12C04 — Síntesis de evidencia entre disciplinas

**Pregunta.** ¿Qué se puede concluir cuando un experimento, unas entrevistas y unos registros hablan del mismo asunto de maneras distintas? **Idea central.** No se promedian ni se votan. Se descompone la pregunta en subpreguntas, se valora cada estudio con los criterios de su método y con su adecuación a cada fila, se comprueba la independencia de las fuentes y se escribe la conclusión por filas. El ejemplo, con un corpus ficticio de doce estudios, descubre que la subpregunta decisiva para quien preguntaba es la que casi no tiene evidencia.

**Qué cuesta.** Leer con respeto métodos que no son los tuyos y dejar visible un silencio en un documento que alguien quería concluyente. **Con qué conecta.** Integra las tres clases anteriores y se apoya en la lectura de estudios imprecisos de [B11C05](../11-publicacion-cientifica/B11C05-resultados-nulos-y-negativos.md).

## Al terminar podrás

- Dibujar un problema con acumulaciones, bucles y demoras, y derivar de él una predicción contrastable.
- Evaluar una analogía entre campos separando lo que viaja de lo que no.
- Redactar un acuerdo de colaboración con glosario, matriz de decisión y reglas de crédito.
- Construir una matriz de síntesis con convergencias, discordancias y silencios.

## El hilo entre las cuatro clases

La progresión va del modelo a la conclusión colectiva. Primero representas cómo crees que funciona algo (B12C01). Después compruebas si puedes usar lo que otro campo sabe sobre estructuras parecidas (B12C02). Luego te sientas con las personas de ese campo y acuerdan cómo decidir (B12C03). Por último reúnen lo que la evidencia de todos permite afirmar (B12C04). En cada paso se repite una operación: hacer explícito un supuesto que, dentro de una sola disciplina, nadie habría tenido que decir.

## Debates abiertos

**¿Existe un estándar común de evidencia?** Hay quienes defienden jerarquías generales de diseños y quienes sostienen que la calidad solo puede juzgarse respecto de una pregunta. El bloque trabaja con dos valoraciones separadas, que es una solución práctica y no cierra la discusión filosófica.

**¿Cuándo la interdisciplina no compensa?** Coordinar cuesta tiempo y puede diluir la responsabilidad. Para muchas preguntas acotadas, un equipo disciplinar con un buen consultor será mejor opción.

**¿Quién falta en la mesa?** Las matrices de roles incluyen a especialistas y con facilidad omiten a las personas afectadas. Cómo incorporarlas con poder real es un problema abierto.

## Cómo estudiar el bloque

Elige un problema de tu entorno que involucre al menos dos oficios y úsalo en las cuatro clases. Haz los cálculos pequeños a mano antes de ejecutar nada: la tabla de la demora y la ley de Little se entienden mucho mejor con lápiz. Siempre que puedas, consigue veinte minutos con alguien de la otra disciplina y pídele que encuentre lo que entendiste mal; ese es el ejercicio que ninguna IA sustituye.

## Para dar el bloque por cerrado

**Producto.** Un expediente sobre un mismo problema: mapa de sistema con preguntas comprobables, tabla de correspondencias y límites, plan de colaboración con matriz de roles y matriz de síntesis de evidencia.

**Comprobaciones.**

- [ ] El mapa arriesga al menos una predicción que lo distingue de una explicación rival.
- [ ] Cada modelo importado tiene sus supuestos portantes listados y uno comprobado.
- [ ] Cada decisión prevista tiene exactamente una persona responsable.
- [ ] La síntesis concluye por subpreguntas e informa discordancias y silencios.
- [ ] Una persona de otra disciplina revisó el expediente y sus objeciones están contestadas.
- [ ] Puedes explicar el problema, sin IA, a alguien de cada campo en sus propios términos.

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
