# Datos de ejemplo
Los nueve registros son completamente sintéticos. No proceden de participantes ni representan un estudio. `mode` identifica el tipo de práctica; `hours` son horas de práctica ficticias, **no tiempo observado hasta alcanzar un criterio**, por lo que no permiten estimar ahorro real. `pre`, `assisted`, `autonomous` y `retention30` son puntuaciones 0–100; para sin IA, assisted es idéntico a autonomous. Las comparaciones de puntajes requieren dificultades equivalentes. Los campos no contienen datos personales.

## Corpus curricular
`knowledge-fragments.jsonl`: 810 fragmentos textuales con ID, título, ID de clase y ruta fuente. Se generó con el comando export de la versión 0.1.0. Sirve como insumo para recuperación o indexación vectorial posterior; no contiene embeddings y no representa datos de participantes. Regenera al modificar clases.
