<!-- cabecera:inicio -->
<div align="center">

# 🗃️ Licencias de datos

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

<!-- figura:inicio -->
![Mapa de la página: Licencias de datos](assets/diagramas/paginas/data_licenses.svg)
<!-- figura:fin -->


[← README principal](README.md) · [Contenido](LICENSE-CONTENT.md) · [Terceros](THIRD_PARTY_NOTICES.md) · [Auditoría](LICENSING_AUDIT.md)

Inventario a **16 de diciembre de 2026**.

## 📦 Datos incluidos en el repositorio

| Archivo | Origen | Contenido | Tratamiento |
|---|---|---|---|
| `datasets/synthetic_learning.csv` | Escrito para el programa | 9 participantes ficticios en 3 modalidades de estudio | Original, MIT. No describe a ninguna persona real |
| `examples/claims-synthetic.csv` | Escrito para el programa | Afirmaciones ficticias para el laboratorio de papers | Original, MIT |
| `examples/evaluation.json` | Escrito para el programa | Evaluación de ejemplo para la CLI | Original, MIT |
| `integrations/mapping.example.json` | Escrito para el programa | Ejemplo de mapeo entre programas | Original, MIT |
| `datasets/knowledge-fragments.jsonl` | Generado con `run.py export` | Texto de las clases, partido por secciones | Deriva de las clases: [CC BY-NC-SA 4.0](LICENSE-CONTENT.md) |
| `docs/REFERENCIAS.json` | Registro elaborado para el programa | Metadatos para localizar fuentes | La selección es original; las obras referidas conservan sus derechos |

No se versiona ningún dataset de terceros.

## ➕ Regla para incorporar datos

| Campo | Requisito |
|---|---|
| Nombre y versión | Identificación inequívoca del conjunto |
| Proveedor y URL canónica | Fuente primaria comprobable |
| Licencia | Identificador y enlace al texto aplicable |
| Alcance incorporado | Archivos, filas, columnas o transformación incluidos |
| Atribución | Texto exigido por el proveedor |
| Cambios | Limpieza, filtrado, agregación o imputación |
| Restricciones | Uso comercial, redistribución, privacidad u otras |
| Trazabilidad | Fecha de descarga y SHA-256 del archivo crudo |

Una URL pública no equivale a permiso de redistribución. Ni MIT ni CC BY-NC-SA 4.0 alcanzan a los datos de terceros,
y ningún dato personal entra al repositorio aunque su licencia lo permita.

## 📊 Datos de terceros en las prácticas

Los archivos de [`practicas/datos/`](practicas/datos/README.md) son extractos de datos públicos del Ministerio de Educación (CC BY), del Ministerio de Salud (CC0) y del Banco Mundial (CC BY 4.0). Conservan la licencia de su fuente: **no quedan cubiertos por la CC BY-NC-SA del contenido ni por la MIT del código**. Procedencia, transformaciones y enlaces en [su README](practicas/datos/README.md).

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
