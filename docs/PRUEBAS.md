<!-- cabecera:inicio -->
<div align="center">

# 🧪 Verificación técnica de la versión inicial 0.1.0

**AI-Augmented Learning and Research Program · 44 bloques · 209 clases · 788 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-209-7c5cff?style=flat-square)](../curriculum/INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[📋 Clases](../curriculum/INDEX.md) ·
[🧭 Rutas](RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](README.md) ·
[📚 Fuentes](FUENTES.md) ·
[❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

Qué se ha comprobado en la versión 0.1.0:
- 54 pruebas automatizadas: código de las clases, enlaces, sitio web, catálogo, búsqueda, evaluación, integridad, costos, bibliometría, calendario, flujo manual, exportación y figuras SVG en cada página.
- 44 bloques, 209 clases, 788 horas orientativas, 3471 fragmentos de conocimiento textual.
- 22 modelos documentales con fuente Markdown y LaTeX; catálogo Word y PDF de 22 páginas cada uno, ambos renderizados y revisados.
- Ejecución local de laboratorio, preparación de expediente, auditoría de afirmaciones, presupuesto, cálculo h, manifiesto y verificación.
- Todos los identificadores de clases y sus contenidos formativos conservados; los cambios de denominación del bloque 16 y del objetivo del bloque 14 son editoriales.
- Los perfiles de agentes son manuales. No se llamaron APIs, realizaron publicaciones ni validaron resultados con participantes reales.
- Las pruebas corren en GitHub Actions en cada push, sobre Python 3.11, 3.12 y 3.13. No se ha probado físicamente en Mac, Windows y ChromeOS por separado.
- Las plantillas LaTeX se entregan como fuentes editables; la compilación con pdflatex no pudo completarse por falta de formato instalado. Los catálogos Word/PDF son independientes y sí fueron comprobados.

Las pruebas técnicas no equivalen a validación científica ni acreditación.

## Verificación de la ampliación documental (16-12-2026)
- 54 pruebas automatizadas en verde tras registrar las clases nuevas en el catálogo.
- Enlaces relativos de todos los Markdown comprobados por script.
- SVG comprobados como XML válido.
- DOI enlazados comprobados contra el registro de doi.org. Esto acredita que existen; no sustituye la lectura de cada fuente.
- No se realizó revisión disciplinaria humana del contenido nuevo.

## 🧪 Qué se prueba y qué no

```mermaid
flowchart LR
    A["Cambio"] --> B{"¿Qué tocaste?"}
    B -->|Código| C["unittest<br/>54 pruebas"]
    B -->|Clases o catálogo| D["unittest + regenerar JSONL"]
    B -->|Markdown| E["Enlaces relativos y anclas"]
    B -->|SVG| F["XML válido + mirarlo renderizado"]
    B -->|Fuentes| G["DOI resuelve + leer la fuente"]
    C --> H["CI en 3.11, 3.12 y 3.13"]
    D --> H
```

| Nivel de comprobación | Lo hace | Detecta | No detecta |
|---|---|---|---|
| Pruebas unitarias | Máquina, en CI | Regresiones de la CLI y del catálogo | Un párrafo falso |
| Enlaces | Script | Rutas rotas | Un enlace que abre la página equivocada |
| SVG como XML | Script | Archivos corruptos | Texto superpuesto o ilegible |
| DOI | Script contra doi.org | Referencias inexistentes | Una fuente real mal interpretada |
| Revisión humana experta | Persona | Errores de fondo | **Aún no se ha hecho** |

## ▶️ Reproducirlo en tu equipo

```bash
uv run --no-project python -m unittest discover -s tests -v
```

```bash
uv run --no-project python run.py curriculum
```

```bash
uv run --no-project python labs/learning_experiment.py
```

Sin `uv`, reemplaza `uv run --no-project python` por `python3` o por `py -3`. Qué hacer si algo falla: [INSTALL.md](../INSTALL.md).

## 🧪 El código de las clases

Cada vez que cambia una clase o una solución, el workflow [`codigo.yml`](../.github/workflows/codigo.yml) ejecuta los ejemplos en Python, SQL y R, y también las [prácticas con datos reales](../practicas/README.md). Si una clase muestra la salida de su código, se compara línea por línea con lo que el código imprime de verdad. Las versiones están fijadas en [`requisitos-clases.txt`](../scripts/requisitos-clases.txt).

Para correrlo en tu equipo (Python y SQL, unos dos minutos):

```bash
uv run --no-project --python 3.12 --with-requirements scripts/requisitos-clases.txt python scripts/ejecutar_clases.py
```

<!-- pie:inicio -->
---

<div align="center">

**Pregunta · intenta · contrasta · defiende · corrige**

**[Inicio](../README.md)** · **[Índice](../curriculum/INDEX.md)** · **[Rutas](RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](GLOSARIO.md)** · **[Fuentes](FUENTES.md)** · **[Roadmap](ROADMAP.md)** ·
**[Cambios](../CHANGELOG.md)** · **[Contribuir](../CONTRIBUTING.md)** · **[Seguridad](../SECURITY.md)** ·
**[Soporte](../SUPPORT.md)** · **[Licencias](../LICENSING_AUDIT.md)**

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 🎓 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
