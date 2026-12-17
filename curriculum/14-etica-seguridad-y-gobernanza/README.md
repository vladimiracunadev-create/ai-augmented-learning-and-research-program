<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 14 — Ética, seguridad y gobernanza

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
![Las clases del bloque 14, en orden](../../assets/diagramas/bloques/B14.svg)
<!-- figura:fin -->


[← Bloque 13: Analítica de aprendizaje](../13-analitica-de-aprendizaje/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 15: Integraciones →](../15-integraciones/README.md)


## De qué trata

Este bloque trata de lo que puede salir mal para otras personas cuando aprendes e investigas con IA: que firmes algo fabricado, que expongas datos de alguien, que dejes fuera a quien no tiene equipo o conexión, que uses la vida de tus estudiantes como dato sin que puedan negarse, o que un documento ajeno tome el control de tu flujo de trabajo.

El enfoque es operativo. Cada clase parte de una situación con plazo y presión, y termina en un artefacto revisable: una auditoría de citas, un inventario de datos con permisos, un plan de adaptación con presupuesto, un expediente ético inicial y un modelo de amenaza con pruebas. El bloque no da asesoría legal ni sustituye a un comité de ética; donde hay normas, enseña a identificar cuáles preguntar y a quién.

## Por qué está en este lugar de la ruta

Para este punto ya has usado agentes, manejado fuentes, preparado publicaciones y, en el bloque 13, diseñado mediciones e intervenciones. Eso significa que ya puedes hacer daño con cierta competencia, y que los ejemplos éticos dejan de ser abstractos: la tabla que quieres analizar y el agente que quieres conectar son tuyos.

Está antes de integraciones porque integrar es conceder permisos a sistemas, y conviene haber pensado en privilegios y contenido hostil antes de escribir un adaptador. Y está antes de validación porque pilotar y evaluar el programa involucra personas. Que la ética aparezca como bloque en esta posición no significa que empiece aquí; aquí se sistematiza.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B14C01 — Integridad, autoría y datos](B14C01-integridad-autoria-y-datos.md) | Prevenir fabricación y plagio | 3 | [Solución](../../solutions/B14C01.md) |
| [B14C02 — Privacidad, permisos y seguridad](B14C02-privacidad-permisos-y-seguridad.md) | Reducir exposición de datos y contenido no confiable | 3 | [Solución](../../solutions/B14C02.md) |
| [B14C03 — Inclusión, acceso y costos](B14C03-inclusion-acceso-y-costos.md) | Adaptar el programa a condiciones diversas | 3 | [Solución](../../solutions/B14C03.md) |
| [B14C04 — Investigación con participantes](B14C04-investigacion-con-participantes.md) | Preparar consentimiento, riesgos y revisión ética | 4 | [Solución](../../solutions/B14C04.md) |
| [B14C05 — Inyección de instrucciones en flujos de investigación](B14C05-inyeccion-de-instrucciones.md) | Defender un flujo con IA frente a documentos hostiles | 4 | [Solución](../../solutions/B14C05.md) |

En total, 17 horas sugeridas y adaptables.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B14C01 — Integridad, autoría y datos

La pregunta es qué significa firmar un texto en cuya producción intervino un modelo. La idea central es una auditoría de tres puertas para cada cita (existe, corresponde, sostiene la frase) y una declaración de uso de IA que permita a otra persona saber qué revisar.

Lo que cuesta es tiempo: abrir las fuentes es lento y es precisamente la parte que no se puede delegar en la misma herramienta que propuso la referencia. Conecta con los bloques de publicación y con B16C03, donde las fuentes son una de las cuatro áreas auditadas.

### B14C02 — Privacidad, permisos y seguridad

La pregunta es qué es lo mínimo que necesita salir de tu equipo para hacer una tarea. La idea central combina minimización, cuasi identificadores (por qué quitar nombres no anonimiza) y mínimo privilegio. Se trabaja con una comprobación de k-anonimato a mano que muestra también sus límites.

Lo que cuesta es aceptar controles que hacen la herramienta un poco menos cómoda. Conecta directamente con B14C05, que profundiza en el contenido hostil, y con B15C03, donde los límites se implementan en código.

### B14C03 — Inclusión, acceso y costos

La pregunta es quién no podrá completar el programa tal como está diseñado, y por qué. La idea central es separar la competencia del vehículo: se puede cambiar el formato, el dispositivo o el horario conservando la misma rúbrica, y se debe declarar qué queda sin evidenciar. El presupuesto se calcula por persona que termina, no solo por persona inscrita.

Lo que cuesta es renunciar a la ruta única y reconocer en público lo que todavía no se ofrece. Conecta con B13C04, porque las barreras no atendidas reaparecen en los datos como abandono.

### B14C04 — Investigación con participantes

La pregunta es qué debe estar resuelto antes de usar a personas o sus datos para responder una pregunta de investigación, especialmente cuando eres quien les pone la nota. La idea central es que el consentimiento es una pieza entre varias: valor del estudio, riesgos concretos, relaciones de poder y revisión independiente previa.

Lo que cuesta es esperar. La clase distingue con precisión qué puedes adelantar mientras no hay resolución y qué no. Conecta con B13C02, que diseña la comparación, y con B16C01 y B16C04, que la llevan a pilotos y evaluaciones.

### B14C05 — Inyección de instrucciones en flujos de investigación

La pregunta es qué ocurre cuando un PDF, una página o un manuscrito contiene texto dirigido a tu asistente. La idea central es cambiar la pregunta de diseño: en vez de intentar que el modelo nunca sea convencido, calcular qué podría pasar si lo fuera y redistribuir capacidades para que ningún componente reúna datos privados, lectura hostil y salida al exterior.

Lo que cuesta es abandonar la solución de una línea en el prompt. Conecta con B14C02 en los permisos, con B14C01 en la integridad del juicio y con B15C03 en la implementación.

## Al terminar podrás

- Auditar las referencias de un texto asistido y redactar una declaración de uso verificable.
- Clasificar datos, minimizar un envío y acotar los permisos de una herramienta.
- Diseñar una ruta equivalente para alguien con restricciones concretas y presupuestarla.
- Preparar un expediente ético inicial y reconocer cuándo no puedes seguir sin aprobación.
- Modelar la amenaza de un flujo con agentes y escribir casos negativos ejecutables.

## El hilo entre las clases

El bloque se mueve desde lo que firmas hasta lo que construyes. C01 mira tu texto. C02 mira los datos de otros que pasan por tus manos. C03 mira a quienes quedan fuera del diseño. C04 mira a quienes entran en él como participantes. C05 mira al sistema automatizado que actúa en tu nombre. En los cinco casos se repite la misma estructura: identificar quién puede salir perjudicado, poner un control que no dependa de la buena memoria de nadie y declarar el riesgo que queda.

## Debates abiertos

Cuánta verificación es proporcional cuando la IA multiplica el volumen de texto producible. Si es posible hablar de consentimiento voluntario dentro de una relación docente, incluso con roles separados. Cómo se compatibiliza la ciencia abierta, que empuja a compartir datos, con el riesgo de reidentificación. Si una ruta adaptada puede ser plenamente equivalente o siempre pierde algo. Y si tiene sentido conceder autonomía amplia a agentes mientras no exista una defensa completa contra la inyección de instrucciones.

## Cómo estudiar el bloque

Puedes tomar C01 a C03 en cualquier orden; haz C02 antes de C05. Trabaja siempre con material ficticio o sintético: ningún ejercicio requiere datos personales reales, y no debes pegarlos en un asistente para resolverlo. Ten abierta la [página de ética del programa](../../docs/ETICA.md) como referencia. Cuando una clase mencione normas, políticas editoriales o institucionales, comprueba la versión vigente en tu contexto.

## Para dar el bloque por cerrado

El producto integrador es un expediente de gobernanza para un proyecto pequeño tuyo. Comprueba que:

- ninguna cita figura sin haber sido localizada;
- cada campo de datos que sale tiene una finalidad escrita;
- hay al menos una ruta alternativa con sus límites declarados;
- no se ha reclutado ni recogido nada que requiera una revisión pendiente;
- al menos un control de seguridad se ha visto fallar y funcionar en una prueba.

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
