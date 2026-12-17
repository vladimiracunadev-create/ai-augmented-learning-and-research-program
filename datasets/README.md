<!-- cabecera:inicio -->
<div align="center">

# 🗃️ Datos de ejemplo

**AI-Augmented Learning and Research Program · 44 bloques · 209 clases · 788 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-209-7c5cff?style=flat-square)](../curriculum/INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[📋 Clases](../curriculum/INDEX.md) ·
[🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../docs/README.md) ·
[📚 Fuentes](../docs/FUENTES.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Datos de ejemplo](../assets/diagramas/paginas/datasets--readme.svg)
<!-- figura:fin -->


Los nueve registros son completamente sintéticos. No proceden de participantes ni representan un estudio. `mode` identifica el tipo de práctica; `hours` son horas de práctica ficticias, **no tiempo observado hasta alcanzar un criterio**, por lo que no permiten estimar ahorro real. `pre`, `assisted`, `autonomous` y `retention30` son puntuaciones 0–100; para sin IA, assisted es idéntico a autonomous. Las comparaciones de puntajes requieren dificultades equivalentes. Los campos no contienen datos personales.

## Corpus curricular
`knowledge-fragments.jsonl`: 3471 fragmentos textuales con ID, título, ID de clase y ruta fuente. Se generó con el comando export de la versión 0.1.0. Sirve como insumo para recuperación o indexación vectorial posterior; no contiene embeddings y no representa datos de participantes. Regenera al modificar clases.

## Diccionario de `synthetic_learning.csv`

| Columna | Tipo | Significado | ¿La usa `report`? |
|---|---|---|---|
| `participant` | texto | Etiqueta de fila, de S01 a S09. No identifica a nadie | No en los cálculos |
| `mode` | categoría | `sin_ia`, `ia_directa` o `ia_socratica`; otro valor se rechaza | Sí, para agrupar |
| `hours` | número positivo | Horas de práctica ficticias | Sí, media por grupo |
| `pre` | 0–100 | Puntaje inicial ficticio | Sí |
| `assisted` | 0–100 | Puntaje ficticio con la ayuda propia del modo | Sí |
| `autonomous` | 0–100 | Puntaje ficticio sin ayuda | Sí |
| `retention30` | 0–100 | Puntaje ficticio a 30 días | Sí |

El comando deriva tres magnitudes por fila y luego las promedia: `gap` = `assisted` − `autonomous`, `gain` = `autonomous` − `pre` y `loss` = `autonomous` − `retention30`. Además informa `n` y `sd_autonomous`, la desviación estándar muestral del puntaje autónomo.

## Procedimiento de uso
1. Desde la raíz, ejecuta `python run.py report datasets/synthetic_learning.csv`.
2. Elige un grupo y recalcula a mano una de las tres magnitudes derivadas.
3. Para experimentar, copia el archivo a una carpeta de trabajo y edita la copia: las pruebas del repositorio comprueban valores del original.
4. Anota qué cambiaste y por qué antes de volver a ejecutar.

## Ejemplo comprobado
Para la fila `S07,ia_socratica,9,44,87,81,78`:

- `gap` = 87 − 81 = 6
- `gain` = 81 − 44 = 37
- `loss` = 81 − 78 = 3

Con S08 (gap 4) y S09 (gap 6), la brecha media del grupo es (6 + 4 + 6) / 3 = 5,33, que coincide con la salida del comando.

## Cómo trabajar con el corpus curricular
El archivo JSONL tiene un objeto por línea con los campos `id`, `lesson_id`, `title`, `source` y `text`. El `id` combina el ID de clase y la posición de la sección dentro del archivo. La partición se hace en cada encabezado de nivel 2, de modo que añadir o quitar secciones en las clases cambia la cantidad de fragmentos y puede cambiar sus IDs.

Para generar una versión nueva sin tocar la existente:

```bash
python run.py export --out work/fragmentos.jsonl
```

El comando no sobrescribe: si el archivo de destino existe, se detiene. Compara la salida antes de decidir reemplazar el corpus versionado.

## Errores frecuentes
- **Citar estos puntajes como resultados.** Fueron inventados para practicar cálculos; no hay población detrás.
- **Calcular ahorro de tiempo con `hours`.** No registra tiempo hasta alcanzar un criterio.
- **Interpretar `gap` = 0 en `sin_ia` como hallazgo.** Ambas columnas se definieron iguales.
- **Guardar la referencia a un fragmento solo por su `id`.** Tras editar una clase, ese ID puede apuntar a otra sección; conserva también `source` y la versión.
- **Añadir datos reales a esta carpeta.** Es un espacio para material sintético; los datos de personas requieren permisos, minimización y otro lugar de custodia.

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
