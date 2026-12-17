<!-- cabecera:inicio -->
<div align="center">

# 🔗 Integración no destructiva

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
![Mapa de la página: Integración no destructiva](../assets/diagramas/paginas/integrations--readme.svg)
<!-- figura:fin -->


El programa puede complementar otros itinerarios; no clones sus 209 clases en cada repositorio. Conserva la estructura, contenidos, convenciones, licencias, historial, identificadores y dependencias del repositorio destino.

1. Trabaja en una rama y registra el estado de tests inicial.
2. Lee README, AGENTS.md, programa, índice, clases, laboratorios, agentes, skills y fuentes.
3. Construye una matriz de cada competencia contra las lecciones existentes: cubierta, parcial, ausente o fuera de alcance.
4. Ampliar una clase existente es preferible si el nuevo material refuerza su objetivo; crea clases solo para brechas diferenciadas. No renumeres identificadores existentes.
5. Integra dificultad avanzada, laboratorio, tarea sin IA y evidencia con referencias a este programa. Adapta métodos a población, disciplina y restricciones.
6. Mantén licencias y no copies datos privados; añade referencias y metodología verificable.
7. Ejecuta tests, comprueba rutas, enlaces y consistencia del catálogo y entrega informe comparativo.
8. El responsable humano revisa antes de fusionar. No se modifica ningún repositorio externo en esta versión.

Ejemplos: academia de IA → metodología y reproducibilidad; blockchain → experimentación y crítica de supuestos; psicometría → validez de instrumentos y ética; educación escolar → adaptar nivel y edad, sin imponer exigencia doctoral.

`mapping.example.json` muestra un contrato mínimo (IDs ficticios).

## Procedimiento de una integración, paso a paso
1. **Fotografía inicial.** Anota commit del destino, comando de pruebas y su resultado. Si ya hay pruebas fallando, regístralo antes de tocar nada para no atribuírtelo después.
2. **Inventario.** Lista las lecciones del destino con su identificador y su objetivo real, leído de la lección y no inferido del título.
3. **Cruce.** Recorre las competencias de este programa usando los IDs de `curriculum/catalog.json` y clasifica cada una: cubierta, parcial, ausente o fuera de alcance.
4. **Acción por fila.** Cubierta: no se toca o se enlaza. Parcial: se amplía la lección existente. Ausente: se propone una lección nueva. Fuera de alcance: se deja escrito el motivo.
5. **Piloto.** Integra una sola competencia de principio a fin, con su tarea sin IA y su evidencia. Pide revisión humana antes de repetir el patrón.
6. **Verificación.** Vuelve a correr las pruebas, comprueba enlaces y compara identificadores antes y después.
7. **Informe.** Entrega matriz, cambios hechos, cambios descartados y pendientes.

## Cómo leer `mapping.example.json`
El archivo tiene `program_version`, `destination` y una lista `mappings`. Cada elemento lleva:

| Campo | Significado | Valor en el ejemplo |
|---|---|---|
| `competency` | ID de una clase de este programa | `B04C01`, `B07C01` |
| `existing_lesson` | Identificador en el destino, o `null` si no hay equivalente | `LESSON-001` (ficticio), `null` |
| `status` | Resultado del cruce | `partial`, `missing` |
| `action` | Qué se propone hacer | `extend`, `add` |
| `evidence` | Qué justifica o condiciona la acción | Texto breve |

Puedes comprobar que tu archivo es JSON válido con `python -m json.tool ruta/a/tu-mapping.json`. La CLI de este programa no lee ni aplica estos mapeos: son un documento de trabajo.

## Ejemplo ficticio
Destino inventado: un curso introductorio de análisis de datos con 12 lecciones.

| Competencia buscada | Lección del destino | Estado | Acción | Evidencia exigida |
|---|---|---|---|---|
| Formular hipótesis contrastables | L03 "Preguntas con datos" | parcial | Añadir una sección sobre condición de refutación | Ejercicio sin IA: reescribir tres preguntas irrefutables |
| Reproducir un análisis | ninguna | ausente | Proponer laboratorio nuevo | Otra persona obtiene la misma tabla desde una copia limpia |
| Leer gráficos descriptivos | L05 "Visualización" | cubierta | Ninguna | No aplica |
| Preparar una defensa doctoral | ninguna | fuera de alcance | Ninguna; el curso es introductorio | Motivo registrado |

Resultado: de cuatro filas, solo dos generan trabajo. Ese es el efecto buscado por una integración no destructiva.

## Errores frecuentes
- **Cruzar por títulos.** Dos lecciones llamadas "Método" pueden no compartir objetivo; hay que leer qué se le pide hacer al estudiante.
- **Crear una lección por cada competencia**, con lo que el destino se duplica y queda sin mantenedor.
- **Renumerar para intercalar.** Rompe enlaces, progreso guardado y referencias externas.
- **Trasladar la exigencia sin adaptarla.** Una rúbrica doctoral en un curso escolar no eleva la calidad: la vuelve inaplicable.
- **Copiar material sin revisar licencias** en ambos sentidos.
- **Declarar la integración terminada porque pasan las pruebas.** Las pruebas no evalúan si la lección enseña; para eso está la revisión humana.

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
