<!-- cabecera:inicio -->
<div align="center">

# 🚀 Instalación y uso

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

[← README](README.md)

Para leer el programa no necesitas instalar nada: empieza en el [índice de clases](curriculum/INDEX.md). Para la CLI, los laboratorios y las pruebas necesitas Python 3.11 o superior. [uv](https://docs.astral.sh/uv/) es opcional y recomendado. No hay dependencias externas en tiempo de ejecución.

## Si prefieres no usar Git

Para estudiar no necesitas clonar el repositorio: en la [página de descargas](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/releases/latest) hay un PDF y versiones para Windows, macOS, Linux, Debian y Android, con la instalación explicada paso a paso. Esta página es para quien quiere el código y la herramienta de terminal.

## Obtener el repositorio

```bash
git clone https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program.git
```

```bash
cd ai-augmented-learning-and-research-program
```

## Comprobar que funciona

Con uv:

```bash
uv run --no-project python -m unittest discover -s tests -v
```

Sin uv, en Linux, macOS o Chromebook con Linux:

```bash
python3 -m unittest discover -s tests -v
```

Sin uv, en Windows:

```powershell
py -3 -m unittest discover -s tests -v
```

## Comandos

Sustituye `python3` por `uv run --no-project python` o `py -3` según tu caso.

| Quiero | Comando |
|---|---|
| Ver el catálogo y las horas | `python3 run.py curriculum` |
| Buscar en las clases | `python3 run.py search "hipótesis"` |
| Calcular semanas de estudio | `python3 run.py plan --hours 10` |
| Evaluar un registro de rúbrica | `python3 run.py assess examples/evaluation.json` |
| Resumir el dataset sintético | `python3 run.py report datasets/synthetic_learning.csv` |
| Preparar un expediente con perfiles | `python3 run.py workflow "mi pregunta" --out work/piloto` |
| Exportar fragmentos JSONL | `python3 run.py export --out work/knowledge.jsonl` |
| Ver los comandos de papers | `python3 run.py --help` y [laboratorio de papers](docs/LABORATORIO-PAPERS.md) |

## Problemas frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| `FileNotFoundError` con `catalog.json` | No estás en la raíz | Entra en la carpeta o usa `--root /ruta/al/repositorio` |
| `FileExistsError` en `workflow` o `export` | El destino ya existe; la CLI no sobrescribe | Elige otro `--out` |
| `python3: command not found` en Windows | El lanzador es `py` | Usa `py -3` |
| Tildes mal mostradas en consola de Windows | Página de códigos | Ejecuta `chcp 65001` antes |

La carpeta `work/` está excluida de Git: es el lugar para tus expedientes y pruebas.

## 🧭 ¿Qué necesitas instalar?

```mermaid
flowchart TD
    A{"¿Qué quieres hacer?"} -->|"Leer las clases"| B["Nada<br/>ábrelas en GitHub"]
    A -->|"Leer sin conexión"| C["Git<br/>clona el repositorio"]
    A -->|"Usar la CLI o los laboratorios"| D["Python 3.11+<br/>uv es opcional"]
    A -->|"Compilar las plantillas LaTeX"| E["Una distribución TeX<br/>o un editor en línea"]
```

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
