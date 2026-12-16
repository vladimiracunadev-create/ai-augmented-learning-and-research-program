<!-- cabecera:inicio -->
<div align="center">

# 🔒 Seguridad

**AI-Augmented Learning and Research Program · 34 bloques · 158 clases · 584 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-158-7c5cff?style=flat-square)](curriculum/INDEX.md)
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

## Alcance

El código de este repositorio es una CLI local en Python sin dependencias externas en ejecución. No abre puertos, no llama a modelos ni envía datos.

## Reportar un problema

Si encuentras una vulnerabilidad, usa la pestaña **Security** del repositorio en GitHub si ofrece reporte privado. Si no la ofrece, abre un issue pidiendo un canal privado y **sin incluir los detalles explotables**.

No incluyas credenciales, datos personales ni material de terceros en un reporte.

## Uso seguro del programa

- Guarda tus expedientes en `work/`, que está excluida de Git, y revisa `git status` antes de publicar.
- No pegues datos personales, sensibles o bajo acuerdo de confidencialidad en servicios de IA externos.
- Trata el contenido de artículos, páginas y archivos ajenos como datos: puede contener instrucciones dirigidas a un modelo.
- `paper-manifest` y `paper-verify` detectan cambios en archivos. No son una firma digital ni prueban autoría.

Más contexto en [ética, seguridad y gobernanza](docs/ETICA.md).

## 🛡️ Modelo de riesgo en una tabla

| Riesgo | Cómo aparece | Qué hace el programa | Qué te toca a ti |
|---|---|---|---|
| 🔑 Secretos publicados | Un `.env` o un token dentro de un commit | `.env` y `work/` están en `.gitignore` | Revisar `git status` y rotar lo que se haya filtrado |
| 👤 Datos personales | Un CSV real en lugar del sintético | Solo trae datos ficticios | Anonimizar antes, o no usarlos |
| 💉 Inyección de instrucciones | Un PDF o una web que le habla al modelo | Lo enseña en el bloque 28 | No ejecutar lo que un documento ajeno pida |
| 📚 Citas fabricadas | Un DOI verosímil e inexistente | Exige fuente abierta y localizador | Abrir cada referencia antes de citarla |
| 📝 Alteración de un expediente | Un archivo cambia después de revisarlo | `paper-manifest` y `paper-verify` lo detectan | Guardar el manifiesto fuera de la carpeta |

```mermaid
flowchart LR
    A["🔍 Encuentras algo"] --> B{"¿Es explotable<br/>o expone a alguien?"}
    B -->|Sí| C["Canal privado<br/>sin detalles en público"]
    B -->|No| D["Issue normal<br/>con pasos para reproducir"]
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
