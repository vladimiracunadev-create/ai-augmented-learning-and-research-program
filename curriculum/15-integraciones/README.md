<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 15 — Integraciones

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
![Las clases del bloque 15, en orden](../../assets/diagramas/bloques/B15.svg)
<!-- figura:fin -->


[← Bloque 14: Ética, seguridad y gobernanza](../14-etica-seguridad-y-gobernanza/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 16: Validación del programa →](../16-validacion-del-programa/README.md)


## De qué trata

Casi nadie aprende o enseña sobre terreno vacío. Ya existe un curso, un repositorio con años de trabajo, una planilla que alguien consume cada lunes, una herramienta que la institución eligió. Este bloque trata de cómo llevar lo aprendido en el programa a esos lugares sin romperlos.

Integrar tiene aquí tres sentidos, uno por clase. Integrar **contenido**: decidir qué de este programa aporta algo a un currículo existente y qué sería duplicación. Integrar **datos**: intercambiar evidencias de aprendizaje de modo que signifiquen lo mismo a ambos lados y sigan significándolo el año siguiente. E integrar **herramientas**: conectar modelos, agentes o laboratorios de forma que cambiar de proveedor, o quedarse sin ninguno, no obligue a rehacer la pedagogía.

Es un bloque con componentes técnicos, pero sus errores característicos son de criterio: dar por cubierto lo que solo tiene un título parecido, cambiar el significado de un campo sin avisar, dejar que un proveedor decida cómo se evalúa a una persona.

## Por qué está en este lugar de la ruta

El bloque 14 dejó establecidos permisos, privacidad y el problema del contenido hostil. Era necesario antes de conectar cosas, porque toda integración amplía lo que un fallo puede alcanzar. El bloque 13, por su parte, dejó definidas las métricas cuya semántica aquí hay que conservar al intercambiarlas.

Viene antes del bloque 16 porque la validación final audita un sistema integrado: currículo, herramientas, fuentes y ética funcionando juntos. Sin identificadores estables no se puede comparar una cohorte con otra, y sin un adaptador probado no se puede pilotar en un equipo distinto del tuyo. Este bloque produce esas condiciones.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B15C01 — Auditoría curricular no destructiva](B15C01-auditoria-curricular-no-destructiva.md) | Conectar programas existentes sin duplicar contenido | 3 | [Solución](../../solutions/B15C01.md) |
| [B15C02 — Interoperabilidad y versionado](B15C02-interoperabilidad-y-versionado.md) | Compartir evidencia con identificadores estables | 3 | [Solución](../../solutions/B15C02.md) |
| [B15C03 — Integración de agentes y laboratorios](B15C03-integracion-de-agentes-y-laboratorios.md) | Extender herramientas por adaptadores | 3 | [Solución](../../solutions/B15C03.md) |

En total, 9 horas sugeridas y adaptables. Es el bloque más corto de este tramo.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B15C01 — Auditoría curricular no destructiva

La pregunta es: antes de escribir una sola clase nueva, ¿qué enseña ya este programa de destino? La idea central es una matriz de competencias con tres evidencias por fila (dónde se enseña, dónde se practica, dónde se evalúa) y cuatro estados posibles: cubierta, parcial, ausente o fuera de alcance. De esa matriz sale la decisión de reutilizar, ampliar o crear, con «crear» como última opción.

Lo que cuesta es leer. Comparar índices toma diez minutos y produce conclusiones falsas; abrir las clases y los ejercicios de un repositorio ajeno toma horas. Cuesta también contenerse: la auditoría termina en un informe para quien mantiene el destino, no en cambios hechos de paso.

Conecta con B02, donde aprendiste a formular competencias observables; con [la guía de integración no destructiva](../../integrations/README.md), que da el procedimiento operativo; y con B16C03, que aplica la misma disciplina de auditoría a este propio programa.

### B15C02 — Interoperabilidad y versionado

La pregunta es qué le estás prometiendo a quien lee tus datos. La idea central es que un contrato incluye significado además de forma: el caso de apertura es un puntaje que pasa de la escala 0–100 a la escala 0–1, sigue siendo JSON válido y hace que un panel marque a todo un curso en riesgo. La clase enseña a distinguir cambios compatibles de incompatibles, a separar identificador, título y ruta, y a evolucionar en tres fases: expandir, migrar y contraer.

Lo que cuesta es pensar en consumidores que no ves. Una mejora obvia desde el lado productor puede ser una ruptura silenciosa del otro lado, y las rupturas silenciosas no aparecen en ninguna traza de error. Por eso la clase incluye una prueba de contrato ejecutable con un registro testigo.

Conecta con B13C01, cuyo diccionario de métricas es la mitad semántica de un contrato, y con B15C03, porque todo adaptador consume y produce contratos.

### B15C03 — Integración de agentes y laboratorios

La pregunta es cómo usar un modelo en una actividad de aprendizaje sin que la actividad dependa de ese modelo. La idea central es el puerto con adaptadores: el sistema define qué necesita («una pista de hasta 400 caracteres que no revele la respuesta») y cada proveedor, local o remoto, más la tutora humana con su guía, lo implementa. Los fallos se tipifican, los reintentos tienen tope en código y el modo manual queda registrado cuando actúa.

Lo que cuesta es diseñar para el día malo: cuota agotada, versión retirada, respuesta que entrega la solución, red caída a mitad de ejercicio. También cuesta aceptar el límite de lo automatizable, porque un validador comprueba formato y no garantiza que la pista sea buena.

Conecta con B05, donde conociste los agentes; con B14C05, que explica qué ocurre cuando el adaptador lee contenido externo; y con B16C01, donde la integración se pilota con personas después de probarse con dobles.

## Al terminar podrás

- Auditar un currículo ajeno y entregar una matriz de mapeo que su mantenedor pueda discutir celda por celda.
- Decidir entre reutilizar, ampliar y crear, justificando con evidencia localizada.
- Predecir qué cambios de un esquema romperán a sus consumidores, incluidos los que no lanzan errores.
- Escribir una prueba de contrato con un caso compatible y uno roto.
- Diseñar un adaptador con doble de prueba, límite de pasos, validación y camino manual.

## El hilo entre las tres clases

Las tres clases responden a la misma pregunta en capas sucesivas: ¿qué debe permanecer estable para que todo lo demás pueda cambiar? En C01 lo estable es el trabajo de otras personas y sus convenciones; cambia lo que les propones. En C02 lo estable son los identificadores y el significado de los campos; cambian formatos y versiones. En C03 lo estable es la competencia, la rúbrica y el registro de evidencia; cambian proveedores y modelos. Quien aprende a trazar esa línea en una capa suele reconocerla en las otras.

## Debates abiertos

Hasta qué punto puede mapearse un currículo por competencias sin perder lo que un buen docente enseña fuera de cualquier lista. Si conviene estandarizar formatos de evidencia de aprendizaje, con el beneficio de la portabilidad y el riesgo de facilitar la vigilancia de estudiantes a través de instituciones. Cuánto abstraer a un proveedor de IA cuando cada abstracción oculta también capacidades útiles. Y qué significa reproducir una actividad pedagógica si el modelo que participó en ella ya no está disponible.

## Cómo estudiar el bloque

Haz C01 sobre un material real que conozcas y puedas leer entero, aunque sea pequeño: un curso propio de cinco sesiones sirve más que un repositorio enorme hojeado. En C02 y C03 ejecuta el código de los ejemplos y después rómpelo a propósito: cambia un valor, predice qué dirá la prueba y comprueba. Trabaja en copias o ramas. Ningún ejercicio requiere claves de API ni conexión a un modelo, y no debes modificar repositorios de terceros sin autorización.

Si no programas, C01 es accesible tal cual; en C02 puedes hacer la tabla de compatibilidad a mano y en C03 representar los adaptadores con personas que leen guiones distintos. Registra qué parte quedó sin evidenciar.

## Para dar el bloque por cerrado

El producto integrador es una propuesta de integración para un destino concreto, en un máximo de seis páginas: matriz de mapeo, manifiesto del contrato de datos y diseño de un adaptador. Comprueba que:

- cada celda «cubierta» cita archivo y sección;
- el estado inicial del destino quedó registrado y sin modificar;
- ningún identificador depende de un título o una ruta;
- existe al menos una prueba que has visto fallar por la razón esperada;
- la actividad puede completarse con el modelo apagado.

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
