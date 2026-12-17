<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 05 — Agentes e IA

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
![Las clases del bloque 05, en orden](../../assets/diagramas/bloques/B05.svg)
<!-- figura:fin -->


[← Bloque 04 · Metodología científica](../04-metodologia-cientifica/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 06 · Motor de conocimiento →](../06-motor-de-conocimiento/README.md)


## De qué trata

Este bloque trata de trabajar con modelos de lenguaje sin perder la capacidad de responder por el resultado. Recorre cinco problemas en orden: cómo repartir una tarea entre roles y dónde poner la decisión humana, cómo escribir entradas cuyos fallos sean visibles, cómo verificar cuando varias fuentes de apariencia independiente comparten el mismo error, cómo detectar y prevenir contenido inventado y cómo decidir con pruebas propias si un modelo sirve para una tarea concreta.

No es un catálogo de herramientas. Los productos, sus capacidades y sus precios cambian con rapidez, y cualquier afirmación sobre ellos debe comprobarse en su documentación vigente. Lo que el bloque busca que te lleves dura más: contratos de traspaso, baterías de prueba, escalas de verificación y el hábito de separar lo comprobado de lo plausible. Ninguna clase exige contratar un servicio de pago; el comando `workflow` del repositorio funciona en local y no invoca modelos remotos.

## Por qué está en este lugar de la ruta

Llega después del bloque 04 porque para supervisar trabajo metodológico hace falta saber qué es metodológicamente aceptable. Un asistente puede entregar un diseño con un confusor evidente redactado de forma impecable; quien no sabe qué es un confusor lo aprobará.

Y llega antes del bloque 06 porque el motor de conocimiento (búsqueda, recuperación, grafos y referencias) produce insumos para estos flujos. Conviene entender primero cómo falla la generación para después diseñar qué se le pone delante.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B05C01 · Roles y orquestación humana](B05C01-roles-y-orquestacion-humana.md) | Asignar tareas y responsabilidades | 3 | [Ver](../../solutions/B05C01.md) |
| [B05C02 · Prompts, contexto y trazabilidad](B05C02-prompts-contexto-y-trazabilidad.md) | Diseñar entradas verificables | 3 | [Ver](../../solutions/B05C02.md) |
| [B05C03 · Verificación y colaboración crítica](B05C03-verificacion-y-colaboracion-critica.md) | Controlar errores correlacionados | 3 | [Ver](../../solutions/B05C03.md) |
| [B05C04 · Alucinaciones y citas fabricadas](B05C04-alucinaciones-y-citas-fabricadas.md) | Detectar y prevenir contenido inventado por modelos | 4 | [Ver](../../solutions/B05C04.md) |
| [B05C05 · Evaluar un modelo para tu tarea](B05C05-evaluar-un-modelo-para-tu-tarea.md) | Construir una batería propia de casos de prueba | 4 | [Ver](../../solutions/B05C05.md) |

Cada solución se abre solo después de escribir el propio intento.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B05C01 · Roles y orquestación humana

La pregunta es quién responde por una conclusión que pasó por ocho perfiles de IA. La clase parte de un caso en el que una cifra sin fuente atraviesa crítico, especialista, verificador y comité y llega al final con apariencia de aprobada. La idea central es que la automatización se gradúa por función (adquirir, analizar, decidir, actuar) y que los traspasos necesitan separar lo que tiene fuente de lo que no. El laboratorio usa el comando `workflow`, que prepara el expediente y deja toda la orquestación en manos de la persona.

Lo que cuesta es atención: las puertas humanas solo sirven si hay tiempo para abrir algo. Conecta con B05C03, que explica por qué el acuerdo entre roles no es evidencia.

### B05C02 · Prompts, contexto y trazabilidad

Pregunta cómo se diseña una petición de manera que sus errores se vean antes de llegar a un lector. La idea central es tratar el prompt como un artefacto versionado, con contrato de salida, conducta explícita ante la ausencia de información y casos de prueba escritos antes. El ejemplo compara dos versiones sobre doce casos y encuentra una regresión escondida bajo una mejora del promedio.

Cuesta disciplina: cambiar una cosa por vez y conservar versiones. Es el antecedente directo de B05C05, donde esa pequeña batería se convierte en un método de evaluación.

### B05C03 · Verificación y colaboración crítica

La pregunta es cuánto vale que tres modelos coincidan. La respuesta, con una simulación breve, es que puede valer muy poco: manteniendo fija la tasa de error de cada uno, una causa común lleva el fallo simultáneo de menos del 1 % a cerca del 15 %. La clase propone una jerarquía de comprobaciones y un triaje por daño, con muestreo aleatorio para lo intermedio.

Cuesta verificar la afirmación decisiva en lugar de las fáciles. Conecta con B04C04 por el razonamiento sobre explicaciones rivales y prepara B05C04, centrada en un tipo particular de error.

### B05C04 · Alucinaciones y citas fabricadas

Pregunta cómo se audita un texto en el que algunas referencias pueden no existir y otras pueden existir sin decir lo que se les atribuye. La idea central es una escala de cinco niveles de comprobación, desde resolver el DOI hasta contrastar con fuentes independientes, y un principio de prevención: la fuente se consigue antes de redactar la frase. En la auditoría ficticia del ejemplo, el nivel más barato aprueba el 85 % de las referencias y la lectura, solo el 55 %.

Cuesta tiempo proporcional al riesgo, y obliga a definir qué se hace con lo que no se alcanzó a comprobar. Conecta con B06C01 para localizar obras y con B06C04 para que ninguna referencia entre sin rastro.

### B05C05 · Evaluar un modelo para tu tarea

La pregunta es con qué criterio se dice «este modelo sirve». La idea central es una batería propia: casos por tipo de capacidad, error crítico definido de antemano, línea base, conjunto reservado y tasas acompañadas de su incertidumbre. El caso enfrenta un modelo que acierta más, pero deja pasar consultas urgentes, contra otro que acierta menos y no comete ese fallo.

Cuesta construir los casos antes de ver ninguna respuesta y volver a correrlos con cada cambio. Cierra el bloque y conecta con B04C07, sobre cuántos casos bastan, y con el bloque 08, donde se diseñan rúbricas.

## Al terminar podrás

- Diseñar un flujo con roles, traspasos, puertas humanas y condiciones de parada.
- Escribir y versionar un prompt con contrato de salida y casos de rechazo.
- Explicar por qué el acuerdo entre modelos no sustituye a una fuente o a un recálculo.
- Clasificar contenido inventado y aplicar el nivel de comprobación adecuado.
- Construir una batería de pruebas y recomendar, o desaconsejar, el uso de un modelo con sus resultados.
- Redactar una conclusión propia que distinga lo verificado, lo refutado y lo no comprobado.

## El hilo entre las clases

Las cinco clases responden a una misma pregunta planteada cada vez desde más cerca: **¿por qué debería creer esta salida?** C01 lo pregunta del flujo completo, C02 de una petición, C03 de una afirmación respaldada por varios evaluadores, C04 de una referencia concreta y C05 del modelo mismo sobre muchos casos. Los artefactos se acumulan: el contrato de traspaso usa los estados de verificación, los fallos encontrados en una auditoría se vuelven casos de prueba y la batería decide cuántas puertas humanas hacen falta.

## Debates abiertos

- Qué constituye supervisión humana real cuando el volumen de salidas supera con mucho la capacidad de leerlas.
- Hasta dónde puede usarse un modelo como evaluador de otro, dado que pueden compartir errores.
- Qué debe revelarse sobre el uso de IA en un trabajo académico. Las políticas de revistas e instituciones difieren y cambian; hay que comprobarlas en cada caso.
- Cuándo el coste de verificar anula el ahorro de generar, y qué tareas conviene por tanto no delegar.

## Cómo estudiar el bloque

Elige una tarea real tuya, repetitiva, de bajo riesgo y sin datos personales, y úsala como hilo. No envíes a servicios externos material confidencial, datos de terceros ni textos cuya licencia no lo permita. En cada laboratorio guarda versiones, incluidas las que fallaron: los fallos son el material de la clase siguiente. Haz las pruebas de autonomía sin asistente; son la forma de saber si aprendiste el criterio o solo a pedirlo.

## Para dar el bloque por cerrado

**Producto:** un expediente de uso de IA para tu tarea, con el diseño del flujo, el prompt versionado, una auditoría de al menos diez afirmaciones o referencias, una batería de 25 casos con resultados y una recomendación de una página.

**Comprobaciones:**

1. Para cualquier afirmación del producto final puedes decir en qué paso entró y qué la sostiene.
2. Ninguna referencia fue aceptada solo porque su enlace abre.
3. El error crítico se definió antes de ejecutar la batería.
4. La recomendación dice qué revisa una persona y en qué condición se deja de usar el modelo.
5. Lo no comprobado aparece como tal, sin suavizar.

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
