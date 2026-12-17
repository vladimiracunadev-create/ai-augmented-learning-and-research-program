<!-- cabecera:inicio -->
<div align="center">

# 📄 Laboratorio autónomo local

**AI-Augmented Learning and Research Program · 38 bloques · 180 clases · 672 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-180-7c5cff?style=flat-square)](../curriculum/INDEX.md)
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

[← README principal](../README.md) · [Índice de clases](../curriculum/INDEX.md) · [Publicación científica](PUBLICACION-CIENTIFICA.md) · [Estándares de evidencia](ESTANDARES_DE_EVIDENCIA.md)

## Índice

- [Qué es esto, desde cero](#qué-es-esto-desde-cero)
- [Laboratorio autónomo local](#-laboratorio-autónomo-local)
- [Ejercicio integrador](#ejercicio-integrador)
- [Cómo leer las salidas](#cómo-leer-las-salidas)
- [Secuencia sugerida con las clases](#secuencia-sugerida-con-las-clases)
- [El flujo completo en un diagrama](#el-flujo-completo-en-un-diagrama)
- [Recorrido guiado con salidas reales](#recorrido-guiado-con-salidas-reales)
- [Qué hago según lo que salió](#qué-hago-según-lo-que-salió)
- [Desafíos graduados](#desafíos-graduados)
- [Errores frecuentes](#errores-frecuentes)
- [Lista de control del expediente](#lista-de-control-del-expediente)
- [Fuentes verificadas](#fuentes-verificadas)

## Qué es esto, desde cero

En un laboratorio de química hay un cuaderno: qué se iba a hacer, qué se hizo, con qué reactivos y qué salió. Sin el cuaderno, un resultado es una anécdota. Este laboratorio es el equivalente para un trabajo escrito con datos: **una carpeta que permite a otra persona saber qué afirmas, en qué te apoyas y si lo que recibe es lo que tú congelaste**.

Cinco palabras bastan para entenderlo:

| Término | En simple | En preciso | Ejemplo |
|---|---|---|---|
| Expediente | La carpeta del trabajo | Directorio con protocolo, manuscrito, afirmaciones y lista de control | `work/paper/` |
| Afirmación | Una frase que podría ser falsa | Fila de `claims.csv` con fuente, localizador, estado y nota | «El grupo tiene 3 filas» |
| Localizador | Dónde mirar exactamente | Página, tabla, fila o sección dentro de la fuente | «filas S04–S06» |
| Manifiesto | La foto de la carpeta | `manifest.json` con el SHA-256 de cada archivo | `"algorithm": "sha256"` |
| Verificar | Comparar con la foto | Recalcular los hashes y listar archivos agregados, quitados o cambiados | `paper-verify` |

Un *hash* SHA-256 es un resumen de longitud fija calculado a partir de los bytes de un archivo (lo implementa [`hashlib`](https://docs.python.org/3/library/hashlib.html), de la biblioteca estándar). Si cambia un solo byte, en la práctica el resumen cambia. Sirve para detectar modificaciones; no dice nada sobre si el contenido es correcto.


No instala servicios de pago ni llama modelos remotos. Ejecuta desde la raíz:

```bash
python run.py paper-init "Piloto sintético de aprendizaje asistido" --out work/paper
python run.py report datasets/synthetic_learning.csv
python run.py paper-audit work/paper/claims.csv
python run.py paper-checklist work/paper/checklist.json
python run.py paper-budget --input-tokens 200000 --output-tokens 50000 --input-rate 2 --output-rate 8 --other-cost 0
python run.py paper-metrics 12 8 4 3 1
python run.py paper-manifest work/paper
python run.py paper-verify work/paper
```

Las tarifas son hipotéticas, por millón de tokens, en moneda consistente. El primer audit y checklist deben detectar pendientes. Los CSV de afirmaciones contienen una fila por afirmación, fuente, localizador, estado y nota de revisión. Un resultado completo solo indica que el registro declara estar completo; comprueba personalmente las fuentes.

## Ejercicio integrador
- Copia datasets/synthetic_learning.csv al expediente, guarda el informe JSON y completa protocolo y manuscrito. Afirma explícitamente que los datos son inventados.
- Registra una fuente real en claims.csv; abre el documento y coteja la afirmación antes de declarar verified.
- Completa listas de integridad, ética, autoría y revisión humana. Puedes documentar "no aplica" con explicación verificada cuando corresponda.
- Genera el manifiesto solo después de congelar la versión. Cambia una copia de un archivo y verifica detección. No elimines el manifiesto anterior para ocultar cambios; crea nueva versión y conserva el historial.
- Este laboratorio no concede revisión ética ni certificación científica. Nunca envía resultados a plataformas.

## Cómo leer las salidas

| Comando | Qué comprueba | Qué no comprueba |
|---|---|---|
| `paper-audit` | Que cada afirmación tenga fuente, localizador y estado declarados | Que la fuente diga eso |
| `paper-checklist` | Que cada control tenga confirmación y referencia escritas | Que el control se haya hecho bien |
| `paper-budget` | Aritmética de tokens por tarifa, más otros costos | Que las tarifas estén vigentes |
| `paper-metrics` | Indicadores a partir de la lista de citas que entregas | Calidad de los trabajos ni cobertura de la base |
| `paper-manifest` / `paper-verify` | Que los archivos no hayan cambiado desde el manifiesto | Autoría, fecha cierta ni corrección del contenido |

## Secuencia sugerida con las clases

1. [B27C01](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C01-protocolo-datos-y-analisis-reproducible.md): crea el expediente y escribe el protocolo.
2. [B27C02](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C02-laboratorio-de-citas-y-fuentes-verificables.md): llena `claims.csv` hasta que `paper-audit` no reporte pendientes, abriendo cada fuente.
3. [B27C03](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C03-empaquetado-y-deposito-preparado.md): congela con `paper-manifest`.
4. Entrega la carpeta a otra persona y pídele que ejecute `paper-verify` y rehaga un resultado.

## El flujo completo en un diagrama

![Flujo del laboratorio: paper-init, trabajo humano, paper-audit, revisión humana, paper-manifest y paper-verify, distinguiendo pasos automáticos y pasos humanos](../assets/diagramas/docs/laboratorio-papers-flujo.svg)

El mismo recorrido, con los puntos en los que se vuelve atrás:

```mermaid
flowchart TD
    A[paper-init] --> B[Escribir protocolo]
    B --> C[Ejecutar análisis]
    C --> D[Registrar afirmaciones en claims.csv]
    D --> E{¿paper-audit sin pendientes?}
    E -->|No| F[Abrir la fuente, cotejar, corregir o marcar refuted]
    F --> D
    E -->|Sí| G{¿paper-checklist completo?}
    G -->|No| H[Hacer el control que falta y anotar la referencia]
    H --> G
    G -->|Sí| I[Congelar: paper-manifest]
    I --> J{¿paper-verify da verified true?}
    J -->|No| K[Averiguar qué cambió; si fue a propósito, nueva versión]
    K --> B
    J -->|Sí| L[Entregar a otra persona para que rehaga un resultado]
```

## Recorrido guiado con salidas reales

Lo que sigue se ejecutó con el código de este repositorio en diciembre de 2026. Las salidas están abreviadas. Los datos son **sintéticos**.

### 1. Crear el expediente

```bash
python run.py paper-init "Piloto sintético de aprendizaje asistido" --out work/paper
```

Aparecen `protocol.md`, `manuscript.md`, `ai-disclosure.md`, `literature.md`, `defense.md`, `project.json`, `claims.csv` (solo cabecera) y `checklist.json` (todo en `false`). Si repites el comando con la misma ruta falla a propósito: nunca sobrescribe un expediente.

### 2. Mirar los datos antes de afirmar nada

```bash
python run.py report datasets/synthetic_learning.csv
```

| Grupo (n = 3) | Con ayuda | Sin ayuda, después | Brecha | Retención a 30 días |
|---|---:|---:|---:|---:|
| `sin_ia` | 81,00 | 81,00 | 0,00 | 78,00 |
| `ia_directa` | 93,33 | 69,67 | 23,67 | 62,67 |
| `ia_socratica` | 87,33 | 82,00 | 5,33 | 78,67 |

![Barras con los promedios del conjunto sintético del repositorio: desempeño con ayuda y sin ayuda por modalidad, con brechas de 0, 23,67 y 5,33 puntos](../assets/diagramas/docs/laboratorio-papers-brecha-sintetica.svg)

La tentación es escribir «la IA directa perjudica el aprendizaje». Compara tres redacciones:

- **Falsa:** «La IA directa reduce la retención». Los datos fueron inventados para un ejercicio; no hay estudiantes.
- **Excesiva aun con datos reales:** «La IA directa reduce la retención». Con tres personas por grupo, sin asignación aleatoria descrita y con horas de estudio distintas (8 frente a 12), hay explicaciones rivales.
- **Sostenible:** «En el conjunto sintético incluido en el repositorio, el grupo `ia_directa` presenta la mayor diferencia entre puntaje asistido y autónomo (23,67 puntos)».

### 3. Registrar dos afirmaciones y auditar

Agrega a `work/paper/claims.csv`:

```csv
A01,"En los datos ficticios, ia_directa tiene n=3",datasets/synthetic_learning.csv,filas S04-S06,verified,"Conté las filas"
A02,"La IA directa reduce la retención en estudiantes",,,pending,
```

```bash
python run.py paper-audit work/paper/claims.csv
```

```json
{
  "claims": 2,
  "issues": [{"line": 3, "issue": "Afirmación no verificada: pending"}],
  "complete_declared": false
}
```

El auditor señala la línea 3 (la 1 es la cabecera). Para A02 hay tres salidas honestas: buscar un estudio real que la sostenga y acotarla a lo que ese estudio muestre; reformularla como hipótesis fuera del registro de resultados; o quitarla del manuscrito. Cambiar `pending` por `verified` para que el comando quede en verde sería falsear el registro.

### 4. Leer la lista de control

Recién creada, `paper-checklist` devuelve ocho pendientes: `human_review`, `sources_checked`, `data_permissions`, `ethics_review_if_required`, `ai_policy_checked`, `authorship_confirmed`, `reproducibility_checked`, `venue_policy_checked`. Cada uno se cierra con `"confirmed": true` **y** una `reference` no vacía. Una buena referencia permite ir a mirar:

| Control | Referencia débil | Referencia útil |
|---|---|---|
| `sources_checked` | «ok» | «Cotejadas las 6 filas de claims.csv el 2026-12-10; notas en literature.md, sección 2» |
| `ethics_review_if_required` | «no» | «No aplica: datos sintéticos, sin personas. Ver protocol.md, sección Datos» |
| `reproducibility_checked` | «funciona» | «R. ejecutó report en otro equipo el 2026-12-12 y obtuvo brecha 23,67 en ia_directa» |

### 5. Presupuesto y métricas: rehacer a mano

`paper-budget` con 200.000 tokens de entrada a 2 por millón y 50.000 de salida a 8 por millón devuelve un total de `0.8`. A mano: 200.000 × 2 / 1.000.000 = 0,4 y 50.000 × 8 / 1.000.000 = 0,4.

`paper-metrics 12 8 4 3 1` devuelve índice h = `3`. A mano: ordenadas de mayor a menor, hay tres trabajos con al menos 3 citas (12, 8, 4); no hay cuatro con al menos 4, porque el cuarto tiene 3. Si no puedes reproducir a mano un número pequeño, no confíes en el grande.

### 6. Congelar, verificar y romper a propósito

```bash
python run.py paper-manifest work/paper
python run.py paper-verify work/paper
```

```json
{"verified": true, "added": [], "removed": [], "changed": []}
```

Ahora agrega un salto de línea al final de `manuscript.md` y vuelve a verificar:

```json
{"verified": false, "added": [], "removed": [], "changed": ["manuscript.md"]}
```

![Comparación del expediente al congelarlo y después de agregar un salto de línea a manuscript.md: solo cambia el hash de ese archivo y la verificación falla](../assets/diagramas/docs/laboratorio-papers-manifiesto.svg)

Un cambio invisible en pantalla bastó. Fíjate también en el límite: quien pueda reescribir `manifest.json` puede producir otro que dé verde. Por eso el manifiesto se entrega o se archiva por una vía distinta (un commit, un correo fechado a la contraparte, un depósito).

## Qué hago según lo que salió

| Ves | Probable causa | Qué hacer | Qué no hacer |
|---|---|---|---|
| `Sin afirmaciones registradas` | Solo está la cabecera | Registrar la primera afirmación central | Meter una trivial para pasar |
| `ID ausente o duplicado` | Copiaste una fila | Dar un ID nuevo | Reutilizar IDs de afirmaciones eliminadas |
| `Estado inválido` | Estado fuera de `pending`, `verified`, `refuted` | Corregir el valor | Inventar estados intermedios |
| `Afirmación no verificada: refuted` | La fuente dice otra cosa | Quitar o reescribir la frase en el manuscrito; conservar la fila | Borrar la fila para ocultarla |
| `Falta fuente, localizador o nota de revisión` | Marcaste `verified` sin completar | Abrir la fuente y completar | Poner «ver artículo» como localizador |
| `FileExistsError` en `paper-manifest` | Ya existe un manifiesto | Conservar la versión anterior y crear un expediente o versión nueva | Borrar el manifiesto |
| `changed` con archivos | Edición posterior al congelamiento | Revisar el diff y decidir si hay versión nueva | Regenerar sin mirar |

## Desafíos graduados

**Básico.** Crea un expediente, registra tres afirmaciones verificables sobre `datasets/synthetic_learning.csv` y déjalo con `paper-audit` sin pendientes.

<details><summary>Una solución posible</summary>

Por ejemplo: «el archivo tiene 9 participantes» (localizador: filas S01–S09), «hay tres modalidades» (columna `mode`), «S05 tiene `retention30` igual a 65» (fila S05). Cada fila con `verified` y una nota que diga cómo se comprobó. El criterio de éxito es que otra persona llegue al dato en menos de un minuto usando solo tu localizador.
</details>

**Intermedio.** Escribe una afirmación que el conjunto de datos contradiga y regístrala correctamente. ¿Qué devuelve el auditor?

<details><summary>Una solución posible</summary>

«`ia_directa` tuvo la mayor retención a 30 días». El reporte da 62,67, la menor de los tres grupos. Se registra con estado `refuted`, localizador y nota. El auditor la lista como `Afirmación no verificada: refuted` y `complete_declared` queda en `false`: la fila se conserva como historia, y la decisión sobre el manuscrito es tuya.
</details>

**Avanzado.** Demuestra un caso en que `paper-verify` dé `verified: true` y el trabajo esté mal.

<details><summary>Una solución posible</summary>

Escribe en `manuscript.md` que la brecha de `ia_directa` es 32,67 (dígitos traspuestos), genera después el manifiesto y verifica: da verde, porque el archivo es idéntico al congelado. El manifiesto garantiza identidad de bytes, no corrección. El control que sí lo detecta es que otra persona ejecute `report` y compare.
</details>

## Errores frecuentes

1. **Congelar antes de auditar.** El manifiesto queda certificando una versión que ya sabes que cambiará.
2. **Tratar `complete_declared: true` como aprobación.** La palabra clave es *declared*: alguien lo escribió.
3. **Guardar datos personales en el expediente.** El laboratorio está pensado para datos sintéticos o con permiso; ver [ética](ETICA.md).
4. **Copiar resultados al manuscrito a mano.** Es la vía habitual de los números que no coinciden. Si lo haces, registra la cifra como afirmación con localizador.
5. **Citar lo que sugirió un modelo.** Una fuente entra en `claims.csv` como `verified` solo después de abrirla.
6. **Borrar lo que salió mal.** Filas `refuted`, manifiestos anteriores y análisis descartados son parte de la evidencia del proceso.

## Lista de control del expediente

- [ ] El protocolo se escribió antes de mirar los resultados, o declara que no fue así.
- [ ] Los datos tienen procedencia, permiso y, si son inventados, lo dicen.
- [ ] Cada afirmación central del manuscrito tiene una fila en `claims.csv`.
- [ ] Cada `verified` tiene localizador que funciona.
- [ ] Los ocho controles tienen una referencia que permite ir a mirar.
- [ ] `ai-disclosure.md` dice qué se delegó y cómo se comprobó.
- [ ] El manifiesto se generó después del último cambio deliberado y se guardó aparte.
- [ ] Otra persona ejecutó `paper-verify` y rehízo un resultado.

## Fuentes verificadas

DOI comprobados contra Crossref en diciembre de 2026.

- Sandve, G. K., Nekrutenko, A., Taylor, J. y Hovig, E. (2013). *Ten simple rules for reproducible computational research*. PLoS Computational Biology. [10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285) — La lectura más directa para acompañar este laboratorio.
- Wilson, G., Bryan, J., Cranston, K., Kitzes, J., Nederbragt, L. et al. (2017). *Good enough practices in scientific computing*. PLOS Computational Biology. [10.1371/journal.pcbi.1005510](https://doi.org/10.1371/journal.pcbi.1005510) — Cómo organizar datos, código y carpetas sin ser especialista.
- Peng, R. D. (2011). *Reproducible research in computational science*. Science. [10.1126/science.1213847](https://doi.org/10.1126/science.1213847) — Por qué la reproducibilidad es un estándar mínimo cuando no se puede replicar.
- Broman, K. W. y Woo, K. H. (2018). *Data organization in spreadsheets*. The American Statistician. [10.1080/00031305.2017.1375989](https://doi.org/10.1080/00031305.2017.1375989) — Útil antes de llenar `claims.csv` o cualquier CSV propio.
- [The Turing Way](https://the-turing-way.netlify.app/). Guía comunitaria abierta sobre investigación reproducible.
- Python Software Foundation. [hashlib](https://docs.python.org/3/library/hashlib.html). Documentación de la función que usa el manifiesto.

Clases con más práctica: [B27C04 — Notebooks y pipelines reproducibles](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C04-notebooks-y-pipelines-reproducibles.md), [B27C05 — Replicar un paper ajeno](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C05-replicar-un-paper-ajeno.md) y [B07C06 — Control de versiones para investigación](../curriculum/07-laboratorios/B07C06-control-de-versiones-para-investigacion.md).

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
