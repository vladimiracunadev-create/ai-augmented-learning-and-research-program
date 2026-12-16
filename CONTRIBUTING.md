<!-- cabecera:inicio -->
<div align="center">

# 🤝 Cómo contribuir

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

[← README](README.md)

Las contribuciones más valiosas, en orden: corregir un error de contenido, corregir o mejorar una fuente, aportar un ejemplo o ejercicio mejor, mejorar la accesibilidad y, por último, el código.

## Antes de empezar

Lee [AGENTS.md](AGENTS.md), la [metodología](docs/METODOLOGIA.md) y los [estándares de evidencia](docs/ESTANDARES_DE_EVIDENCIA.md).

## Reglas de contenido

- Se amplía sin eliminar. Los identificadores de clase (`B04C02`) son estables y no se renumeran.
- Ninguna referencia sin comprobar que existe y que sostiene lo que se le atribuye.
- Los datos de ejemplo inventados se rotulan como ficticios o sintéticos.
- No se promete acreditación, grados ni resultados de aprendizaje no medidos.
- Español claro; los términos técnicos se definen la primera vez.

## Agregar una clase

1. Crea `curriculum/<bloque>/BxxCyy-slug.md` con la [estructura común](docs/METODOLOGIA.md#estructura-común-de-una-clase).
2. Crea su diagrama en `assets/diagramas/clases/BxxCyy.svg`, con `<title>` y `<desc>`.
3. Crea su solución en `solutions/BxxCyy.md`.
4. Regístrala en `curriculum/catalog.json`.
5. Actualiza el README del bloque, el [índice](curriculum/INDEX.md) y la navegación anterior/siguiente.
6. Ajusta los totales que verifican los tests.

## Antes de abrir un pull request

```bash
uv run --no-project python -m unittest discover -s tests -v
```

Describe qué cambiaste, por qué y cómo lo verificaste. Si usaste IA para producir contenido, decláralo e indica qué comprobaste personalmente.

## Versiones

El proyecto permanece en 0.1.0 durante la construcción inicial. No incluyas cambios de versión ni releases en un pull request.

## 🔄 El recorrido de una contribución

```mermaid
flowchart LR
    A["💡 Issue<br/>qué y por qué"] --> B["🌿 Rama"]
    B --> C["✍️ Cambio<br/>con fuentes"]
    C --> D["🧪 Pruebas<br/>en local"]
    D --> E["🔎 Pull request"]
    E --> F["✅ CI + revisión"]
```

## 📄 Bajo qué licencia entra tu aporte

| Aportas | Se publica bajo |
|---|---|
| Código, pruebas, plantillas, perfiles de IA, skills | [MIT](LICENSE) |
| Clases, soluciones, guías, diagramas | [CC BY-NC-SA 4.0](LICENSE-CONTENT.md) |
| Material de otra persona | Solo si su licencia lo permite, identificando autor, fuente y licencia |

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
