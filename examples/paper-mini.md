# Análisis descriptivo de un conjunto ilustrativo de aprendizaje asistido

**Estado:** ejemplo didáctico, no publicación ni estudio con participantes.

## Pregunta
¿Cómo se calculan brechas de autonomía y retención en un dataset sintético?

## Método
Se emplea el conjunto inventado de nueve filas `datasets/synthetic_learning.csv`. Los tres grupos tienen tres registros. El script `python run.py report datasets/synthetic_learning.csv` calcula medias descriptivas sin inferencia causal.

## Resultados
La brecha asistido-autónomo del grupo de IA directa es 23,67 puntos; el grupo sin IA tiene brecha de 0 porque ambas columnas fueron definidas iguales. Estos son cálculos de valores construidos, no mediciones empíricas.

## Discusión
El ejemplo muestra cómo calcular brechas, no demuestra que el uso de IA reduzca autonomía o mejore retención. Para estudiar esa pregunta se necesitarían instrumentos comparables, revisión ética pertinente y diseño adecuado.

## Transparencia
Datos sintéticos. Reproducibilidad local con Python. Ejemplo de redacción asistida por IA; requiere revisión humana antes de cualquier uso como manuscrito real.
