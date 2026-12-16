# Programa de Aprendizaje Avanzado e Investigación Aumentada por IA

**ai-augmented-learning-and-research-program · v0.1.0**

Programa de aprendizaje para que investigadores independientes, profesionales y estudiantes desarrollen habilidades avanzadas con apoyo de IA, sin sustituir su razonamiento ni confundir productividad con aprendizaje.

## Qué incluye

- 30 bloques de 3 a 7 clases, 127 clases en total (460 horas orientativas incluyendo práctica inicial; investigación real adicional). Cada clase trae diagrama SVG, ejemplo trabajado, ejercicios graduados, rúbrica, fuentes de apoyo y solución orientativa.
- Rutas de nivel fundamental, intermedio, profesional, especialista, avanzado tipo magíster, investigador de nivel doctoral e investigación avanzada. Los niveles son **referencias formativas internas**, no grados, acreditaciones ni equivalencias certificadas.
- 9 criterios de evaluación, exigencias no compensables y portafolio trazable.
- Dieciséis perfiles de agentes en Markdown, un flujo de trabajo asistido manualmente y una skill portable.
- Laboratorio reproducible con datos sintéticos, diagnóstico de autonomía, comparación asistida/sin IA y registro de evidencia.
- Plantillas de investigación, revisión, defensa, declaración IA y protocolo de integración.
- Búsqueda textual local para estudiar las clases. Exportación JSONL de fragmentos para indexación vectorial posterior; no requiere conexión ni genera embeddings automáticamente.
- Prompt maestro para profundizar las clases, incorporar adaptadores reales y conectar con otros programas sin romperlos.

## Navegar el programa

| Quiero | Entrada |
|---|---|
| Ver todas las clases, bloque por bloque | [Índice general](curriculum/INDEX.md) |
| Empezar a estudiar | [Guía del estudiante](docs/GUIA_DEL_ESTUDIANTE.md) → [B01C01](curriculum/01-fundamentos-y-cognicion/B01C01-epistemologia-y-conocimiento.md) |
| Elegir un recorrido según mi objetivo | [Rutas de aprendizaje](docs/RUTAS_DE_APRENDIZAJE.md) |
| Acompañar o enseñar | [Guía del formador](docs/GUIA_DEL_FORMADOR.md) |
| Buscar un término | [Glosario](docs/GLOSARIO.md) |
| Leer la documentación completa | [docs/](docs/README.md) |
| Instalar la CLI | [INSTALL.md](INSTALL.md) |

## Empezar (Windows, macOS, Linux y Chromebook con Linux)

Desde la raíz del repositorio, usa Python 3.11 o superior. No necesitas claves ni servicios pagados.

```bash
uv run --no-project python labs/learning_experiment.py
uv run --no-project python -m unittest discover -s tests -v
uv run --no-project python run.py --help
uv run --no-project python run.py curriculum
uv run --no-project python run.py search "hipótesis"
uv run --no-project python run.py assess examples/evaluation.json
uv run --no-project python run.py report datasets/synthetic_learning.csv
uv run --no-project python run.py plan --hours 10
uv run --no-project python run.py workflow "¿Ayuda la tutoría socrática a retener Python?" --out work/research
uv run --no-project python run.py export --out work/knowledge.jsonl
```

Si no tienes uv, sustituye `uv run --no-project python` por `python3` (Linux/macOS) o `py -3` (Windows). Instalación como paquete opcional: `uv sync`, luego `uv run advanced-learning --help`. Esta instalación puede requerir Internet para descargar el backend de compilación. La ejecución directa no requiere dependencias externas. En modo instalado ejecuta desde la raíz o indica `--root /ruta/al/repositorio`.

## Ruta de estudio

1. Lee [programa académico](docs/PROGRAMA.md) y [modelo de competencias](docs/COMPETENCIAS.md).
2. Completa un diagnóstico sin IA y selecciona un proyecto de investigación propio.
3. Estudia las clases en `curriculum/`: conceptos, ejemplo, práctica, actividad sin IA y evidencia.
4. Utiliza los perfiles en `agents/` con tu IA preferida; la CLI prepara instrucciones y expedientes, no llama a modelos.
5. Completa el laboratorio, las plantillas y el portafolio de evidencias.
6. Somete tu trabajo a revisión de especialistas humanos independientes y repite la evaluación diferida.
7. Si ya tienes otro repositorio educativo, aplica [integración no destructiva](integrations/README.md).

## Evidencias para avanzar

Un proyecto auténtico debe incluir pregunta bien delimitada, revisión crítica de fuentes, metodología, datos con permisos, resultados reproducibles, limitaciones, declaración de uso de IA, evaluación autónoma y defensa. Para la ruta doctoral, la contribución original requiere evaluación externa; los resultados de un script no acreditan originalidad.

**Estado de esta versión:** versión inicial 0.1.0 en construcción, con currículo utilizable y herramientas de apoyo. No está validado psicométricamente, no otorga credenciales y no promete completar grados en menos tiempo. No incluye un servicio multiagente en producción ni investigación clínica real.

Consulta [fuentes](docs/FUENTES.md), [arquitectura](docs/ARQUITECTURA.md), [validación](docs/VALIDACION.md), [ética](docs/ETICA.md) y [prompt maestro](PROMPT-MAESTRO.md).

## Investigación avanzada y publicaciones (incluidas en la versión inicial)

- [Grados y trayectorias científicas](docs/GRADOS-Y-TRAYECTORIAS.md), [ecosistema de publicación](docs/PUBLICACION-CIENTIFICA.md) y [laboratorio de papers](docs/LABORATORIO-PAPERS.md).
- [22 plantillas por tipo de producción](templates/publication/README.md), Markdown y LaTeX por tipo, catálogo Word y PDF imprimible.
- 127 clases en total; las 127 cuentan con soluciones orientativas separadas.
- Comandos paper-init, paper-audit, paper-checklist, paper-budget, paper-metrics, paper-manifest y paper-verify. No realizan publicación, verificación remota ni llamadas IA.
- El programa permite desarrollar y evaluar capacidades y evidencias; el grado oficial exige institución competente.
