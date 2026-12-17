<!-- cabecera:inicio -->
<div align="center">

# 🏗️ Arquitectura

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

[← README principal](../README.md) · [Metodología](METODOLOGIA.md) · [Pruebas](PRUEBAS.md) · [Glosario](GLOSARIO.md)

**En esta página:** [La idea en un minuto](#la-idea-en-un-minuto) · [Mapa del repositorio](#mapa-del-repositorio) · [Contratos](#contratos-que-no-se-rompen) · [Recorrido de un trabajo](#recorrido-de-un-trabajo-de-principio-a-fin) · [Qué hace cada comando](#qué-hace-cada-comando) · [Qué garantiza](#qué-garantiza-y-qué-no) · [Decisiones de diseño](#decisiones-de-diseño-y-su-costo) · [Cómo cambiar algo](#cómo-cambiar-algo-sin-romper-nada) · [Errores frecuentes](#errores-frecuentes)

> [!NOTE]
> Este documento es **técnico**: explica cómo están organizados los archivos, para quien quiera mantener o adaptar el repositorio. Si vienes a estudiar no lo necesitas; empieza por la [guía del estudiante](GUIA_DEL_ESTUDIANTE.md).

## La idea en un minuto

Este repositorio es, ante todo, **material de estudio en Markdown**. Se puede cursar entero leyendo archivos en GitHub, sin instalar nada. El código es pequeño y hace solo lo que conviene que haga una máquina: buscar, sumar, comprobar que no falten campos y detectar que un archivo cambió. Lo que requiere juicio (si una fuente sostiene una afirmación, si un aporte es original, si se puede publicar) queda para una persona.

Conviene pensarlo en tres capas.

![Tres capas del repositorio: contenido versionado, herramientas locales en Python que lo leen y la carpeta work donde escribe quien usa el programa](../assets/diagramas/docs/arquitectura-capas.svg)

El contenido no depende de las herramientas, y las herramientas no dependen de ningún servicio externo. Si mañana borras `src/`, las clases siguen sirviendo. El diagrama de texto que sigue es la vista original, organizada por actividad.

```text
curriculum + sources -> diagnóstico -> plan -> aprendizaje
                            |                    |
                       investigador humano <-> perfiles IA
                            |                    |
                 evidencias + protocolos -> evaluación
                            |
                   revisión externa -> publicación
                            |
                         integración
```

CLI Python sin paquetes externos: catálogo JSON, búsqueda por términos, exportación JSONL, cálculo de rúbrica, análisis descriptivo y preparación de expedientes manuales. La carpeta `work/` es local y excluida de Git. Las clases mantienen identificadores estables.

Ideas todavía no implementadas: búsqueda con citas sobre las clases, conexión opcional con modelos locales, versión web, revisión colaborativa y auditoría de accesibilidad. Hoy nada de eso existe y el programa se cursa completo sin ello.

El módulo papers.py prepara expedientes, audita registros declarados, calcula costo y citas, verifica hashes y condiciones de checklist; no llama APIs ni publica. Los perfiles editoriales y revisores adicionales se utilizan manualmente.

## Mapa del repositorio

| Carpeta | Contenido | Quién la lee | Qué la verifica |
|---|---|---|---|
| `curriculum/` | Clases por bloque, README de cada bloque, índice y `catalog.json` | Estudiantes, CLI | Tests de catálogo |
| `solutions/` | Una solución orientativa por clase | Estudiantes, después del intento | Revisión de enlaces |
| `assets/diagramas/` | SVG de apoyo, uno por clase | GitHub y lectores de Markdown | Validez XML |
| `agents/` | Perfiles de IA en Markdown | Personas; `workflow` copia ocho | Test de workflow |
| `templates/` | Plantillas de trabajo y de publicación | Personas; `paper-init` | Tests de papers |
| `src/`, `run.py` | CLI local | Terminal | `tests/` |
| `datasets/`, `labs/` | Datos sintéticos y prácticas | CLI y estudiantes | Tests de reporte |
| `docs/` | Guías, método y gobernanza | Todos | Revisión de enlaces |
| `scripts/` | Generadores: índices, figuras SVG de cada página (`generar_figuras.py`), PDF completo (`crear_pdf.py`) y comprobación del código de las clases | Mantenimiento | `tests/test_figuras.py`, CI |

## Contratos que no se rompen

- El identificador `BxxCyy` de una clase es permanente. Las clases nuevas toman el siguiente `Cyy` libre de su bloque.
- `catalog.json` es la fuente de verdad del orden, las horas y la ruta de cada clase.
- La exportación JSONL fragmenta por encabezados `##`: cambiar encabezados cambia los fragmentos, y obliga a regenerar `datasets/knowledge-fragments.jsonl`.
- Los comandos que escriben se niegan a sobrescribir un destino existente.

## Recorrido de un trabajo de principio a fin

La forma más corta de entender la arquitectura es seguir un caso. Ficticio: Marta quiere escribir un informe breve sobre si el repaso espaciado sirve para aprender vocabulario técnico.

```mermaid
sequenceDiagram
    participant M as Marta
    participant C as CLI local
    participant W as work/
    participant R as Persona revisora
    M->>C: search "práctica espaciada"
    C-->>M: clases que contienen esos términos
    M->>C: paper-init "Repaso espaciado" --out work/repaso
    C->>W: protocolo, manuscrito, claims.csv, checklist.json
    M->>W: completa protocolo y registra afirmaciones
    M->>C: paper-audit work/repaso/claims.csv
    C-->>M: filas sin localizador o sin verificar
    M->>W: abre las fuentes y corrige
    M->>C: paper-manifest work/repaso
    C->>W: manifest.json con hashes
    M->>R: entrega la carpeta
    R->>C: paper-verify work/repaso
    C-->>R: sin cambios, o lista de cambios
    R-->>M: juicio sobre el contenido
```

Hay tres cosas que observar en ese recorrido. Ninguna flecha sale a internet. Toda escritura cae en un destino que Marta nombró. Y la última flecha, la única que dice algo sobre la calidad del informe, la dibuja una persona.

## Qué hace cada comando

Todos se ejecutan con `python run.py <comando>` desde la raíz y responden en JSON.

| Comando | Lee | Escribe | Clase donde se usa la idea |
|---|---|---|---|
| `curriculum` | `catalog.json` | Nada | [B15C01](../curriculum/15-integraciones/B15C01-auditoria-curricular-no-destructiva.md) |
| `search "<términos>"` | Catálogo y texto de las clases | Nada | [B06C01](../curriculum/06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md) |
| `plan --hours N` | Horas del catálogo | Nada | [B19C02](../curriculum/19-investigacion-cientifica-independiente/B19C02-recursos-tiempo-y-costo-de-investigacion.md) |
| `assess <json>` | Puntajes y evidencias declaradas | Nada | [B08C01](../curriculum/08-evaluacion/B08C01-rubricas-y-anclajes.md) |
| `report <csv>` | Registros por modalidad | Nada | [B13C02](../curriculum/13-analitica-de-aprendizaje/B13C02-diseno-comparativo-de-intervencion.md) |
| `workflow "<pregunta>" --out D` | Ocho perfiles de `agents/` | Carpeta nueva `D` | [B05C01](../curriculum/05-agentes-e-ia/B05C01-roles-y-orquestacion-humana.md) |
| `export --out F` | Clases | Archivo JSONL nuevo `F` | [B06C02](../curriculum/06-motor-de-conocimiento/B06C02-rag-y-fragmentacion.md) |
| `paper-init "<título>" --out D` | Cinco plantillas | Carpeta nueva `D` | [B27C01](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C01-protocolo-datos-y-analisis-reproducible.md) |
| `paper-audit <csv>` | Registro de afirmaciones | Nada | [B27C02](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C02-laboratorio-de-citas-y-fuentes-verificables.md) |
| `paper-checklist <json>` | Lista de condiciones | Nada | [B28C03](../curriculum/28-agentes-de-investigacion-revision-y-publicacion/B28C03-seguridad-y-publicacion-supervisada.md) |
| `paper-budget ...` | Tokens y tarifas que tú ingresas | Nada | [B19C02](../curriculum/19-investigacion-cientifica-independiente/B19C02-recursos-tiempo-y-costo-de-investigacion.md) |
| `paper-metrics N N N` | Citas que tú ingresas | Nada | [B25C01](../curriculum/25-metricas-bibliometricas-citas-e-indice-h/B25C01-citas-indice-h-y-metricas-basicas.md) |
| `paper-manifest D` | Archivos de `D` | `D/manifest.json`, si no existe | [B27C03](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C03-empaquetado-y-deposito-preparado.md) |
| `paper-verify D` | Archivos y manifiesto de `D` | Nada | [B11C02](../curriculum/11-publicacion-cientifica/B11C02-replicacion-y-artefactos-abiertos.md) |

## El PDF con todos los contenidos

`scripts/crear_pdf.py` reúne todos los .md en el orden del curso, dibuja los diagramas mermaid, imprime cada parte con Chrome sin cabeza y las une en un solo PDF con marcadores y numeración. Los enlaces entre páginas quedan como enlaces internos. El PDF no incluye fuente de emojis, así que se omiten. Se crea en `dist/pdf/` (fuera de Git) y se adjuntará al release.

```bash
uv run --no-project --with markdown --with pypdf --with reportlab python scripts/crear_pdf.py
```

## Qué garantiza y qué no

![Seis pares enfrentados: lo que la CLI puede comprobar de forma mecánica y el juicio correspondiente que sigue dependiendo de una persona](../assets/diagramas/docs/arquitectura-garantias.svg)

La frontera se entiende con un ejemplo. Este registro de afirmaciones es ficticio:

```csv
id,claim,source,locator,status,reviewer_note
A1,El repaso espaciado mejora el recuerdo diferido,Fuente inventada,p. 12,verified,revisada
A2,Funciona igual en todas las edades,,,pending,
```

`paper-audit` marcará `A2` como no verificada y devolverá `complete_declared: false`. Sobre `A1` no dirá nada: tiene fuente, localizador y nota. Que la fuente sea inventada es invisible para el programa. Por eso el campo se llama *declared*: la herramienta certifica que alguien **declaró** haber verificado, y deja rastro de qué habría que ir a mirar.

## Decisiones de diseño y su costo

| Decisión | Qué se gana | Qué se paga |
|---|---|---|
| Solo biblioteca estándar de Python 3.11 | Funciona sin instalar paquetes ni crear cuentas | La búsqueda es por conteo de términos, sin semántica |
| Markdown como fuente del contenido | Se lee en GitHub, se compara con `git diff` | La estructura se sostiene con convenciones y revisión |
| Perfiles de IA como archivos, sin llamadas | Sirven con cualquier asistente; no hay claves ni gasto | Quien estudia copia, ejecuta y trae el resultado |
| Puntajes declarados en JSON | La regla de decisión es pública y comprobable | No hay verificación de la evidencia |
| Destinos nuevos obligatorios | No se pisa trabajo anterior por accidente | Hay que elegir otro nombre para repetir una corrida |
| Identificadores permanentes | Los enlaces y registros antiguos siguen valiendo | El orden de los `Cyy` deja de ser, por sí solo, el orden ideal de lectura |

## Cómo cambiar algo sin romper nada

1. Lee [CONTRIBUTING](../CONTRIBUTING.md) y ubica qué capa tocas.
2. Si es **contenido**: conserva identificador y ruta; comprueba que los enlaces relativos resuelvan.
3. Si es **catálogo**: cada entrada debe apuntar a un archivo que existe y cada clase debe tener su entrada.
4. Si es **código**: agrega o ajusta la prueba antes de dar el cambio por terminado.
5. Ejecuta la suite: `python -m unittest discover -s tests -v` (o su equivalente con `uv`).
6. Registra la limitación que el cambio no resuelve. Ver [pruebas](PRUEBAS.md).

## Errores frecuentes

- **Leer `complete_declared: true` como aprobación.** Solo significa que no faltan campos.
- **Ejecutar comandos fuera de la raíz sin `--root`.** La CLI busca `curriculum/` en el directorio actual; desde otro lugar, pasa `--root <ruta>` antes del nombre del comando.
- **Editar un expediente después de crear su manifiesto y asustarse con `paper-verify`.** Es el comportamiento esperado: detecta el cambio. Conserva el manifiesto anterior antes de generar otro.
- **Guardar datos personales en carpetas versionadas.** `work/` está excluida de Git; `datasets/` no. Ver [B14C02](../curriculum/14-etica-seguridad-y-gobernanza/B14C02-privacidad-permisos-y-seguridad.md).
- **Tratar el JSONL exportado como un RAG.** Son fragmentos de texto; no hay vectorización ni recuperación semántica implementada.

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
