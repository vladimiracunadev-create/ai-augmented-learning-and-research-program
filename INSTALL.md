# Instalación y uso

[← README](README.md)

Para leer el programa no necesitas instalar nada: empieza en el [índice de clases](curriculum/INDEX.md). Para la CLI, los laboratorios y las pruebas necesitas Python 3.11 o superior. [uv](https://docs.astral.sh/uv/) es opcional y recomendado. No hay dependencias externas en tiempo de ejecución.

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
