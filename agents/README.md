<!-- cabecera:inicio -->
<div align="center">

# 🤖 Agentes de apoyo

**AI-Augmented Learning and Research Program · 44 bloques · 209 clases · 788 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-209-7c5cff?style=flat-square)](../curriculum/INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=flat-square)](../LICENSE)

[🏠 Inicio](../README.md) ·
[📋 Clases](../curriculum/INDEX.md) ·
[🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../docs/README.md) ·
[📚 Fuentes](../docs/FUENTES.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

> [!IMPORTANT]
> **Esta carpeta es material opcional.** El programa es un curso y se estudia entero sin ella. Aquí no hay agentes que se ejecuten: son archivos de texto con instrucciones.

**Cómo se usa:** abre un perfil (por ejemplo [tutor.md](tutor.md)), copia su contenido en ChatGPT, Claude, Ollama o el asistente que ya uses, y a continuación escribe en qué clase estás. El asistente hará de tutor, de crítico o de revisor. Tú revisas lo que responda y no le pases información sensible.

Hay 16. Ocho acompañan el recorrido de una investigación, de la pregunta a la evaluación, y ocho sirven para revisar un manuscrito antes de enviarlo. La última columna de la tabla solo importa si usas la herramienta opcional de terminal.

## Los 16 perfiles

La columna "workflow" indica si el perfil forma parte de la tupla `ROLES` de `src/advanced_learning/cli.py`, es decir, si el comando `workflow` lo copia al expediente. El número es su posición y el prefijo del archivo generado.

| Perfil | Úsalo para | Entrega principal | workflow |
|---|---|---|---|
| [Tutor académico](tutor.md) | Aprender con pistas graduadas | Diagnóstico y tarea sin IA | Sí, 01 |
| [Mentor científico](mentor.md) | Delimitar pregunta e hipótesis | Protocolo de una página | Sí, 02 |
| [Investigador bibliográfico](bibliographer.md) | Diseñar y registrar la búsqueda | Bitácora y matriz | Sí, 03 |
| [Evaluador crítico](critic.md) | Buscar confusores y contraejemplos | Objeciones priorizadas | Sí, 04 |
| [Especialista disciplinario](specialist.md) | Vocabulario, modelos y supuestos | Glosario y preguntas a experto | Sí, 05 |
| [Experimentador](experimenter.md) | Diseñar la prueba y el análisis | Protocolo ejecutable | Sí, 06 |
| [Verificador](verifier.md) | Comprobar citas y cálculos puntuales | Tabla de estados | Sí, 07 |
| [Comité evaluador simulado](committee.md) | Evaluación formativa y ensayo de defensa | Rúbrica provisional | Sí, 08 |
| [Revisor metodológico](methodology-reviewer.md) | Validez del diseño | Hallazgos por severidad | No, manual |
| [Revisor estadístico](statistics-reviewer.md) | Unidades, denominadores e incertidumbre | Hallazgos con recálculo | No, manual |
| [Auditor bibliográfico](citation-auditor.md) | Relación entre cada frase y su cita | Hallazgos con localizador | No, manual |
| [Revisor de reproducibilidad](reproducibility-reviewer.md) | Repetir desde una copia limpia | Estado y comandos | No, manual |
| [Revisor de ética y autoría](publication-ethics.md) | Autoría, IA, privacidad y licencias | Hallazgos y derivaciones | No, manual |
| [Editor científico](publication-editor.md) | Estructura, claridad y formato | Cambios propuestos | No, manual |
| [Asesor de canales de publicación](venue-advisor.md) | Comparar destinos con fuentes oficiales | Tabla de opciones | No, manual |
| [Mentor de trayectoria científica](research-portfolio.md) | Ordenar productos y brechas | Matriz y plan | No, manual |

## Flujo recomendado

Los ocho perfiles del `workflow` cubren la investigación; los otros ocho se aplican a mano cuando ya existe un expediente que revisar o difundir.

```mermaid
flowchart TD
    subgraph W["Comando workflow: 8 perfiles, en el orden de ROLES"]
        T[01 Tutor] --> M[02 Mentor] --> B[03 Bibliográfico] --> C[04 Crítico]
        C --> S[05 Especialista] --> E[06 Experimentador] --> V[07 Verificador] --> K[08 Comité]
    end
    subgraph R["Revisión manual del expediente"]
        MR[Metodológico] --> SR[Estadístico] --> CA[Citas] --> RR[Reproducibilidad] --> PE[Ética y autoría]
    end
    subgraph D["Difusión y trayectoria, manual"]
        ED[Editor] --> VA[Canales] --> RP[Trayectoria]
    end
    K --> MR
    PE -->|sin hallazgos críticos abiertos| ED
    PE -->|con hallazgos críticos| M
```

Cómo aplicarlo:

1. Genera el expediente con `python run.py workflow "tu pregunta" --out work/mi-estudio`. Obtienes ocho archivos numerados y un `status.json`; ningún modelo se invoca.
2. Recorre los archivos en orden. Completa la sección de entrega humana revisada antes de abrir el siguiente.
3. No estás obligado a usar los ocho: para estudiar una clase puede bastar el tutor; para una duda de diseño, el mentor y el crítico.
4. Los perfiles manuales se copian a la conversación junto con el material autorizado. Se puede volver atrás en el flujo cuando un hallazgo lo exige.
5. Ética y privacidad no esperan a su turno: si aparecen personas o datos personales, aplica ese perfil de inmediato.

Ejecutar el flujo completo no equivale a revisión independiente ni a acreditación.

<!-- pie:inicio -->
---

<div align="center">

**Pregunta · intenta · contrasta · defiende · corrige**

**[Inicio](../README.md)** · **[Índice](../curriculum/INDEX.md)** · **[Rutas](../docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](../docs/GLOSARIO.md)** · **[Fuentes](../docs/FUENTES.md)** · **[Roadmap](../docs/ROADMAP.md)** ·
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
