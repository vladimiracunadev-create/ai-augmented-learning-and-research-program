<!-- cabecera:inicio -->
<div align="center">

# 🔎 Auditoría de licencias

**AI-Augmented Learning and Research Program · 44 bloques · 209 clases · 788 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-209-7c5cff?style=flat-square)](curriculum/INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) ·
[📋 Clases](curriculum/INDEX.md) ·
[🧭 Rutas](docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](docs/README.md) ·
[📚 Fuentes](docs/FUENTES.md) ·
[❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

[← README principal](README.md) · [Contenido](LICENSE-CONTENT.md) · [Datos](DATA_LICENSES.md) · [Terceros](THIRD_PARTY_NOTICES.md)

**Fecha de corte:** 16 de diciembre de 2026. Revisión técnica de procedencia y marcado; no es un dictamen jurídico.

## 🎯 Resultado

MIT para el software y el material de trabajo reutilizable; CC BY-NC-SA 4.0 para la expresión pedagógica original.
Datos y terceros se documentan por separado.

## 🗺️ Mapa de alcance

```mermaid
flowchart TD
    R["📦 Repositorio"] --> C["💻 Código<br/>src · tests · run.py · labs/*.py"]
    R --> T["🧰 Material de trabajo<br/>templates · agents · skills"]
    R --> P["📚 Contenido pedagógico<br/>curriculum · solutions · docs · assets"]
    R --> D["🗃️ Datos"]
    R --> X["🌐 Obras de terceros"]
    C --> M["MIT"]
    T --> M
    P --> N["CC BY-NC-SA 4.0"]
    D --> S["Sintéticos: MIT<br/>JSONL de clases: CC BY-NC-SA 4.0"]
    X --> O["Derechos de sus titulares<br/>solo se citan"]
```

| Ruta o elemento | Licencia o tratamiento |
|---|---|
| `src/`, `tests/`, `run.py`, `labs/*.py`, `.github/`, configuración | MIT |
| Bloques de código dentro de clases y documentos | MIT |
| `templates/`, `agents/`, `skills/` | MIT |
| Prosa de `curriculum/`, `solutions/`, `docs/`, `labs/*.md`, `README.md` | CC BY-NC-SA 4.0 |
| SVG de `assets/` y `docs/ARQUITECTURA.svg` | CC BY-NC-SA 4.0 |
| `datasets/knowledge-fragments.jsonl` | CC BY-NC-SA 4.0, por derivar del texto de las clases |
| `datasets/synthetic_learning.csv` y ejemplos CSV/JSON | Originales, MIT |
| Obras citadas | Solo citas; no se redistribuyen ni se relicencian |

## ✅ Comprobaciones

- No hay datasets de terceros versionados.
- No hay dependencias de ejecución ni dependencias vendorizadas.
- El PDF del catálogo de plantillas no incrusta fuentes tipográficas ni imágenes.
- El DOCX del catálogo incluye elementos de una plantilla base; están declarados en los avisos de terceros.
- Las revisiones anteriores al esquema separado están documentadas en el [historial](docs/LICENSING_HISTORY.md).

## 📏 Alcance medido

- 209 clases en 44 bloques, 490.290 palabras, y 209 soluciones orientativas.
- 390 DOI distintos en 535 citas dentro de las secciones «Fuentes de apoyo».

## ⚠️ Límites

El cotejo bibliográfico comprobó que los DOI resuelven. No es un análisis de similitud textual frente a las obras
citadas ni una revisión jurídica por jurisdicción. El material se elaboró con asistencia de IA.

<!-- pie:inicio -->
---

<div align="center">

**Pregunta · intenta · contrasta · defiende · corrige**

**[Inicio](README.md)** · **[Índice](curriculum/INDEX.md)** · **[Rutas](docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](docs/GLOSARIO.md)** · **[Fuentes](docs/FUENTES.md)** · **[Roadmap](docs/ROADMAP.md)** ·
**[Cambios](CHANGELOG.md)** · **[Contribuir](CONTRIBUTING.md)** · **[Seguridad](SECURITY.md)** ·
**[Soporte](SUPPORT.md)** · **[Licencias](LICENSING_AUDIT.md)**

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 🎓 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
