<!-- cabecera:inicio -->
<div align="center">

# 🗺️ Plan de finalización de la versión inicial 0.1.0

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

Qué tiene hoy el programa y qué le falta para dar por terminada su primera versión, la 0.1.0. El orden de prioridad es pedagógico: primero lo que mejora el aprendizaje de quien lo cursa.

## Base disponible
- 44 bloques, 209 clases, 788 horas orientativas y 209 soluciones separadas.
- Laboratorio de datos sintéticos, laboratorio de papers y herramientas opcionales de terminal.
- Plantillas Markdown/LaTeX, catálogo Word/PDF, corpus JSONL y pruebas.

## Qué falta
- Profundizar clases, glosarios, teoría, referencias, soluciones, pruebas y ejercicios de transferencia.
- Incorporar notebooks, prácticas en Python/R/SQL y documentación PDF de lectura cuando corresponda.
- Implementar adaptadores locales y simulados, búsqueda híbrida, embeddings opcionales y grafo de conocimiento verificable.
- Añadir instrumentos de autonomía, retención, diagnóstico, transferencia y evaluación colaborativa.
- Fortalecer accesibilidad, trazabilidad, seguridad, reproducibilidad y contratos de integración.
- Validación pedagógica con revisión humana y estudios autorizados: requisito de evidencia, no promesa de certificación.

Nada de esta lista se presenta como hecho hasta que exista y se pueda comprobar.

## 📦 Release pendiente

> 📦 **RELEASE 0.1.0 — por crear.** Todavía no existe ni etiqueta ni release. Cuando la persona responsable del proyecto lo decida, se creará el RELEASE 0.1.0 con **todos los contenidos** (clases, soluciones, documentación, prácticas, plantillas, el PDF completo y el sitio en HTML), en las versiones para las plataformas que ella resuelva. Hasta entonces el programa se mantiene en 0.1.0, en construcción.

El PDF con todos los contenidos se genera con `scripts/crear_pdf.py` (ver [ARQUITECTURA](ARQUITECTURA.md)) y se adjuntará al release; no se versiona en el repositorio.

## 🛤️ El camino dentro de 0.1.0

```mermaid
flowchart LR
    A["🟢 Base<br/>clases, CLI, plantillas"] --> B["🔵 Profundidad<br/>revisión de contenido y fuentes"]
    B --> C["🟣 Práctica<br/>notebooks, R, SQL"]
    C --> D["🟠 Herramientas<br/>búsqueda y grafo"]
    D --> E["🔴 Evidencia<br/>revisión humana y estudios autorizados"]
```

## 📋 Criterio de terminado, por frente

Una tarea no se marca hecha porque exista un archivo. Se marca hecha cuando se puede mostrar la evidencia de la última columna.

| Frente | Estado | Se considera hecho cuando |
|---|---|---|
| 🟢 Currículo de 44 bloques | ✅ Disponible | Las 209 clases cargan desde el catálogo y las pruebas pasan |
| 🔵 Revisión de contenido | 🟠 Pendiente | Una persona competente en cada área revisó y firmó sus observaciones |
| 🟣 Notebooks y R/SQL | ⚪ Sin empezar | Corren desde cero en una máquina limpia, con datos sintéticos |
| 🟠 Búsqueda híbrida y grafo | ⚪ Sin empezar | Hay un conjunto de consultas con resultado esperado y se mide el acierto |
| 🟠 Instrumentos de autonomía | 🟡 Parcial: rúbricas y pruebas por clase | Existe evidencia de validez para el uso que se declare |
| 🔴 Accesibilidad | 🟡 Parcial: SVG con texto alternativo | Auditoría con lector de pantalla y contraste comprobado |
| 🔴 Validación pedagógica | ⚪ Sin empezar | Estudio autorizado, con protocolo previo y resultados publicados sean cuales sean |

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
