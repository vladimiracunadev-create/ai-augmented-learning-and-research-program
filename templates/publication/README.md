<!-- cabecera:inicio -->
<div align="center">

# 🧾 Catálogo de publicación

**AI-Augmented Learning and Research Program · 34 bloques · 158 clases · 584 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-158-7c5cff?style=flat-square)](../../curriculum/INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)](../../LICENSE)

[🏠 Inicio](../../README.md) ·
[📋 Clases](../../curriculum/INDEX.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

22 modelos originales de estructura, no artículos publicados ni formularios oficiales. Cada uno tiene fuente Markdown y LaTeX, y una página de guía en el catálogo Word editable y PDF imprimible. Copia y adapta la estructura a los requisitos reales de tu universidad o publicación. Nunca fabriques autores, datos, citas, revisión ni títulos.

## Cómo elegir entre los 22

Parte de la pregunta "¿qué tendré en la mano cuando termine?". Si una institución o un destino ya te exige un tipo, esa exigencia manda; la tabla sirve para orientarse. Cada modelo termina con una guía de su tipo: cuándo elegirlo, con qué no confundirlo, qué espera un revisor y un control previo.

| Si quieres | Tipo | Markdown | LaTeX | ¿Necesita datos propios o resultados? | No lo confundas con |
|---|---|---|---|---|---|
| Defender una tesis con argumentos y fuentes | Ensayo académico | [ensayo.md](markdown/ensayo.md) | [ensayo.tex](latex/ensayo.tex) | No | Position paper |
| Ordenar y sintetizar un tema acotado | Monografía | [monografia.md](markdown/monografia.md) | [monografia.tex](latex/monografia.tex) | No; corpus documental | Revisión narrativa |
| Responder una pregunta académica pequeña exigida por tu programa | Tesina | [tesina.md](markdown/tesina.md) | [tesina.tex](latex/tesina.tex) | Según el método | Tesis de licenciatura |
| Resolver un problema profesional y demostrar competencias | Memoria de título | [memoria.md](markdown/memoria.md) | [memoria.tex](latex/memoria.tex) | Pruebas del producto | Informe técnico |
| Investigar una pregunta con fundamentos de pregrado | Tesis de licenciatura | [tesis-licenciatura.md](markdown/tesis-licenciatura.md) | [tesis-licenciatura.tex](latex/tesis-licenciatura.tex) | Según el método | Tesina |
| Integrar conocimiento avanzado con diseño propio | Tesis de magíster | [tesis-magister.md](markdown/tesis-magister.md) | [tesis-magister.tex](latex/tesis-magister.tex) | Según el método | Tesis doctoral |
| Sostener una contribución original ante una institución | Tesis doctoral | [tesis-doctoral.md](markdown/tesis-doctoral.md) | [tesis-doctoral.tex](latex/tesis-doctoral.tex) | Según el método | Tratado |
| Comunicar hallazgos de datos propios o analizados por ti | Artículo empírico | [paper-empirico.md](markdown/paper-empirico.md) | [paper-empirico.tex](latex/paper-empirico.tex) | Sí, con resultados | Replicación |
| Aportar definición, modelo o demostración | Artículo teórico | [paper-teorico.md](markdown/paper-teorico.md) | [paper-teorico.tex](latex/paper-teorico.tex) | No necesariamente | Ensayo |
| Dar un mapa argumentado de un área | Revisión narrativa | [review.md](markdown/review.md) | [review.tex](latex/review.tex) | No; literatura | Revisión sistemática |
| Reunir y valorar evidencia con protocolo repetible | Revisión sistemática | [revision-sistematica.md](markdown/revision-sistematica.md) | [revision-sistematica.tex](latex/revision-sistematica.tex) | Estudios existentes | Revisión narrativa |
| Combinar cuantitativamente efectos comparables | Meta-análisis | [meta-analisis.md](markdown/meta-analisis.md) | [meta-analisis.tex](latex/meta-analisis.tex) | Efectos y varianzas publicados o extraídos | Revisión sistemática |
| Recibir comentarios sobre un trabajo en curso | Working paper | [working-paper.md](markdown/working-paper.md) | [working-paper.tex](latex/working-paper.tex) | Preliminares | Preprint |
| Hacer público un manuscrito completo no arbitrado | Preprint | [preprint.md](markdown/preprint.md) | [preprint.tex](latex/preprint.tex) | Según el manuscrito | Working paper |
| Proponer una respuesta a quien debe decidir | White paper | [white-paper.md](markdown/white-paper.md) | [white-paper.tex](latex/white-paper.tex) | Evidencia de apoyo | Position paper |
| Dejar trazable qué se hizo y qué resultó | Informe técnico | [technical-report.md](markdown/technical-report.md) | [technical-report.tex](latex/technical-report.tex) | Registros y mediciones | Software paper |
| Defender qué debería hacer una comunidad | Position paper | [position-paper.md](markdown/position-paper.md) | [position-paper.tex](latex/position-paper.tex) | Evidencia de apoyo | White paper |
| Comprobar si un resultado previo se sostiene | Artículo de replicación | [replication-paper.md](markdown/replication-paper.md) | [replication-paper.tex](latex/replication-paper.tex) | Sí, originales o nuevos | Paper empírico |
| Documentar datos para que otros los reutilicen | Data paper | [data-paper.md](markdown/data-paper.md) | [data-paper.tex](latex/data-paper.tex) | Sí, sin defender hallazgos | Paper empírico |
| Documentar y validar software científico | Software paper | [software-paper.md](markdown/software-paper.md) | [software-paper.tex](latex/software-paper.tex) | Casos de validación | Informe técnico |
| Fijar diseño y análisis antes de ver datos | Protocolo de investigación | [protocol.md](markdown/protocol.md) | [protocol.tex](latex/protocol.tex) | Todavía no | Working paper |
| Exponer sistemáticamente un campo | Tratado científico | [tratado.md](markdown/tratado.md) | [tratado.tex](latex/tratado.tex) | No necesariamente | Monografía |

### Atajos

```mermaid
flowchart TD
    A{¿Te lo exige un programa académico?} -->|Sí| B[Lee el reglamento: tesina, memoria o la tesis de tu nivel]
    A -->|No| C{¿Ya tienes resultados?}
    C -->|No, los voy a producir| D[Protocolo]
    C -->|Parciales| E[Working paper]
    C -->|Sí, completos| F{¿Cuál es el aporte?}
    F -->|Un hallazgo| G[Paper empírico o replicación]
    F -->|Un conjunto de datos| H[Data paper]
    F -->|Un programa| I[Software paper o informe técnico]
    C -->|No habrá datos propios| J{¿Qué harás?}
    J -->|Sintetizar estudios| K[Revisión narrativa, sistemática o meta-análisis]
    J -->|Construir teoría| L[Paper teórico o tratado]
    J -->|Argumentar| M[Ensayo, position paper o white paper]
    J -->|Ordenar un tema| N[Monografía]
```

El preprint no aparece como rama porque es un estado de difusión: se combina con el tipo de contribución cuando el manuscrito está completo. La guía ampliada está en las fuentes Markdown; comprueba siempre los requisitos vigentes de tu universidad o publicación.

<!-- pie:inicio -->
---

<div align="center">

**Pregunta · intenta · contrasta · defiende · corrige**

**[Inicio](../../README.md)** · **[Índice](../../curriculum/INDEX.md)** · **[Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md)** ·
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
