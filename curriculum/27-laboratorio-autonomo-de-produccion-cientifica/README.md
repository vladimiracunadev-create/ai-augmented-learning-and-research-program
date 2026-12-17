<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 27 — Laboratorio autónomo de producción científica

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
![Las clases del bloque 27, en orden](../../assets/diagramas/bloques/B27.svg)
<!-- figura:fin -->


[← Bloque 26](../26-metaciencia-y-transformacion-del-sistema-academico/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 28 →](../28-agentes-de-investigacion-revision-y-publicacion/README.md)


## De qué trata

Este es el bloque de manos a la obra. Vas a producir un trabajo que otra persona pueda auditar: con protocolo, datos descritos, análisis que se ejecuta con un comando, afirmaciones cotejadas contra sus fuentes, un paquete cerrado y, al final, la experiencia inversa de someter a prueba el trabajo de otro.

«Autónomo» significa aquí que puedes hacerlo en tu propio equipo, sin servicios de pago ni plataformas externas. No significa automático. Las herramientas del repositorio (`paper-init`, `paper-audit`, `paper-checklist`, `paper-manifest`, `paper-verify` y `report`) crean contenedores, calculan huellas y señalan campos vacíos. Ninguna comprueba que una afirmación sea verdadera ni publica nada. Buena parte del aprendizaje consiste en saber con exactitud dónde termina cada una. La guía de comandos está en [docs/LABORATORIO-PAPERS.md](../../docs/LABORATORIO-PAPERS.md).

## Por qué está en este lugar de la ruta

El [bloque 26](../26-metaciencia-y-transformacion-del-sistema-academico/README.md) mostró los modos de fallo: publicación selectiva, análisis elegidos por su resultado, ahorros de tiempo que ignoran la verificación. Este bloque responde con procedimientos. Y va antes del [bloque 28, sobre agentes](../28-agentes-de-investigacion-revision-y-publicacion/README.md), porque no se puede delegar con seguridad un proceso que no sabes hacer ni comprobar a mano. Primero construyes los controles; después decides qué parte le encargas a un agente.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B27C01 — Protocolo, datos y análisis reproducible](B27C01-protocolo-datos-y-analisis-reproducible.md) | Ejecutar una investigación computacional trazable | 4 | [Solución](../../solutions/B27C01.md) |
| [B27C02 — Laboratorio de citas y fuentes verificables](B27C02-laboratorio-de-citas-y-fuentes-verificables.md) | Prevenir referencias inventadas y afirmaciones sin respaldo | 4 | [Solución](../../solutions/B27C02.md) |
| [B27C03 — Empaquetado y depósito preparado](B27C03-empaquetado-y-deposito-preparado.md) | Crear un paquete científico listo para revisión humana | 4 | [Solución](../../solutions/B27C03.md) |
| [B27C04 — Notebooks y pipelines reproducibles](B27C04-notebooks-y-pipelines-reproducibles.md) | Pasar de la exploración a un análisis que corre de cero | 4 | [Solución](../../solutions/B27C04.md) |
| [B27C05 — Replicar un paper ajeno](B27C05-replicar-un-paper-ajeno.md) | Planificar, ejecutar e informar una replicación | 4 | [Solución](../../solutions/B27C05.md) |

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B27C01 — Protocolo, datos y análisis reproducible

La pregunta es si otra persona podría obtener tu tabla sin preguntarte nada. La idea central es la cadena de trazabilidad: protocolo, datos con diccionario, comando, salida guardada, tabla y frase. Se trabaja con el dataset sintético del repositorio, reproduciendo a mano una media y leyendo en el código qué significa cada campo, incluido el signo de `loss`.

Lo que cuesta es escribir antes de mirar y registrar las desviaciones en lugar de borrarlas. Conecta con B26C04, que explica por qué importa, y abre el expediente que usan las demás clases.

### B27C02 — Laboratorio de citas y fuentes verificables

La pregunta es qué hay que hacer para poder escribir `verified` junto a una afirmación. La idea central es que verificar una cita son tres operaciones: comprobar que la fuente existe, que es la citada y que sostiene la frase. Las dos primeras admiten ayuda automática; la tercera exige leer. La clase ejecuta `paper-audit` sobre un registro con errores y después lo engaña a propósito, con un localizador falso.

Lo difícil es la paciencia: dividir en afirmaciones atómicas y calibrar verbos y alcances. Conecta con B27C03, donde esta auditoría es condición para empaquetar, y con B28C02, donde un agente propone candidatos a desajuste.

### B27C03 — Empaquetado y depósito preparado

La pregunta es qué debe salir de tu equipo, en qué versión y con autorización de quién. La idea central es separar cuatro cosas que suelen confundirse: integridad (el manifiesto), completitud declarada (la lista), reproducibilidad (la ejecución en limpio) y permiso de publicar (una decisión humana). El ejemplo trabajado altera una copia de tres formas y lee cómo lo informa `paper-verify`.

Lo que cuesta es construir el paquete por inclusión y aceptar que puede no estar listo el día del plazo. Conecta con B28C03, que lleva la misma puerta al caso de un agente con herramientas, y con B29C02, sobre licencias y privacidad.

### B27C04 — Notebooks y pipelines reproducibles

La pregunta es cómo convertir el desorden productivo de la exploración en un análisis que sostenga una afirmación. La idea central es el cambio de modo: explorar admite estado, atajos y celdas sueltas; producir evidencia exige correr de cero, datos crudos intactos, entorno declarado y salidas que se puedan borrar sin miedo. El fallo se reproduce en veinte líneas: las mismas tres celdas dan 11, 32 o un error.

Lo difícil es no ajustar el código hasta que reaparezca la figura antigua cuando la reconstrucción da otra cosa. Profundiza técnicamente lo planteado en C01 y es la base para la clase siguiente, donde el código puede ser de otra persona.

### B27C05 — Replicar un paper ajeno

La pregunta es cómo diseñar un estudio cuyo resultado informe salga como salga. La idea central es fijar antes de recoger datos la afirmación objetivo, el efecto mínimo de interés, la muestra, la comprobación positiva y qué se dirá ante cada desenlace, y después informar estimación e intervalo antes que cualquier etiqueta.

Lo que cuesta es convivir con un «no concluyente» y redactar una discrepancia sin convertirla en juicio sobre personas. Cierra el bloque porque usa todo lo anterior: protocolo, fuentes, paquete y pipeline, esta vez aplicados a un trabajo que no es tuyo. Conecta con B26C01 y B26C04.

## Al terminar podrás

- Montar un expediente de investigación y ejecutar su análisis con un comando.
- Mantener un registro de afirmaciones con fuente, localizador y estado.
- Generar y verificar un manifiesto, e interpretar cada tipo de diferencia.
- Convertir un notebook en un pipeline que corre en una copia limpia.
- Planificar una replicación con criterio de evaluación previo.
- Decir con precisión qué prueba y qué no prueba cada herramienta del laboratorio.

## El hilo entre las clases

El bloque sigue un objeto, el expediente, por su ciclo de vida. En C01 nace: protocolo y primer resultado. En C02 se le añade la columna vertebral argumental, cada afirmación con su fuente. En C03 se cierra y se prepara para otros ojos. C04 vuelve sobre su interior para que el análisis no dependa de la memoria de quien lo hizo. Y C05 cambia el punto de vista: ahora tú eres esos otros ojos, y descubres qué necesitabas que el expediente ajeno trajera.

## Debates abiertos

Cuánta infraestructura merece un proyecto pequeño sigue siendo una decisión de juicio. También cuánto puede delegarse el cotejo semántico de citas a un modelo sin reintroducir el problema que se quería evitar; hasta dónde abrir datos cuando hay personas identificables o comunidades afectadas; y qué debe contar como replicación exitosa, donde distintos criterios razonables dan veredictos distintos sobre los mismos datos.

## Cómo estudiar el bloque

Con la terminal abierta. Trabaja en una carpeta `work/` o fuera del repositorio, nunca sobre los datasets originales, y antes de ejecutar cada comando escribe qué salida esperas. Las diferencias entre lo que predijiste y lo que obtuviste son lo que merece estudiarse. Usa solo datos sintéticos, propios o con permiso, y no subas nada a ningún servicio: ningún ejercicio lo requiere.

Son unas 20 horas orientativas. Si vas con poco tiempo, haz C01, C02 y C03 seguidas, que forman el circuito mínimo, y vuelve después a C04 y C05.

## Para dar el bloque por cerrado

Producto: un expediente completo de un análisis pequeño, más un plan de replicación de un trabajo ajeno con su informe.

Comprobaciones antes de pasar al bloque 28:

- [ ] El protocolo es anterior al resultado y las desviaciones están fechadas.
- [ ] El análisis corre de cero en una copia limpia con la línea escrita en su README.
- [ ] `paper-audit` no deja incidencias sin explicar y has leído personalmente cada fuente marcada `verified`.
- [ ] `paper-verify` responde `verified: true` sobre la versión que entregas.
- [ ] El paquete no contiene datos personales, credenciales ni material ajeno sin permiso.
- [ ] El informe de replicación da estimación e intervalo, y aplica el criterio fijado antes.
- [ ] Otra persona reobtuvo al menos una cifra siguiendo solo tu documentación.

Cerrar el bloque no autoriza a publicar ni constituye acreditación.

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
