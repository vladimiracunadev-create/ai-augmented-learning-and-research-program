# [Título del trabajo]
Tipo: Meta-análisis

Finalidad: Combinar efectos compatibles con método explícito.

Autoría humana: [completar]
Afiliación real: [completar]
Fecha y versión: [completar]
ORCID/DOI: [real o pendiente]

## Pregunta y población
precisa medidas.
[Completar con evidencia.]

## Revisión sistemática
documenta selección.
[Completar con evidencia.]

## Modelo
describe efecto, heterogeneidad y supuestos.
[Completar con evidencia.]

## Resultados
estima efectos e incertidumbre.
[Completar con evidencia.]

## Sensibilidad
examina sesgos y robustez.
[Completar con evidencia.]

## Referencias y datos
permite reproducción.
[Completar con evidencia.]

## Declaraciones
Declaraciones: contribuciones, asistencia IA, conflictos, permisos, ética y datos/código (según corresponda). Estado: borrador hasta recibir revisión pertinente.

## Lista de verificación
- [ ] Fuentes abiertas y verificadas
- [ ] Métodos y resultados reproducibles cuando corresponda
- [ ] Identidad, permisos, datos y licencias correctos
- [ ] Revisión humana y política del destino comprobadas

## Guía de este tipo

Material de orientación: bórralo de tu copia antes de entregar. Prevalecen siempre los requisitos vigentes de tu institución o del destino.

### Cuándo elegirlo

Elige el meta-análisis cuando dispones de varios estudios que estiman efectos suficientemente comparables, con información para calcular cada efecto y su varianza, y cuando esos estudios proceden de una búsqueda sistemática. La decisión previa es sustantiva: ¿tiene sentido un promedio de estas cosas? Si poblaciones, intervenciones o desenlaces difieren tanto que el número combinado no describe ninguna situación real, haz una síntesis sin agregación.

### Con qué no confundirlo

- **Revisión sistemática:** es el procedimiento de encontrar y valorar estudios. El meta-análisis es uno de sus posibles métodos de síntesis y no la reemplaza.
- **Replicación:** produce una nueva estimación recolectando o reanalizando. El meta-análisis combina estimaciones ya existentes.
- **Paper empírico con datos agrupados:** juntar bases individuales en un solo análisis es otra operación, con otros supuestos.

### Qué espera un revisor

- Población, comparación y desenlace definidos, y justificación de la comparabilidad.
- Métrica de efecto declarada y método de conversión para cada estudio.
- Modelo elegido por razones explícitas: efecto común o efectos aleatorios, con el estimador usado.
- Estimación combinada con intervalo, medida de heterogeneidad e interpretación de qué significa esa dispersión.
- Análisis de sensibilidad: exclusión de estudios influyentes, de alto riesgo de sesgo y variantes del modelo.
- Examen de sesgo de publicación con cautela, en especial con pocos estudios.
- Tabla de datos extraídos y código disponibles.

### Errores frecuentes

- **Confundir error estándar con desviación estándar** al calcular efectos, lo que distorsiona los pesos de manera drástica.
- **Signos mezclados:** en unos estudios un valor mayor es mejor y en otros peor, sin armonizar.
- **Dependencia ignorada:** varios efectos de la misma muestra o un grupo control compartido entran como independientes.
- **Elegir efectos aleatorios o fijos según cuál da significativo.**
- **Reportar solo el diamante:** un promedio con heterogeneidad alta puede ocultar efectos de signo opuesto.
- **Subgrupos posteriores** presentados como hallazgos confirmatorios.
- **Salida de software o de un asistente sin recálculo** de ningún estudio a mano.

### Control previo

1. Recalcula manualmente el efecto y la varianza de al menos dos estudios desde el artículo original.
2. Verifica dirección, unidades y n de cada fila de la tabla de extracción contra su fuente.
3. Ejecuta el análisis desde una copia limpia con versiones de paquetes registradas.
4. Repite excluyendo cada estudio por turno y anota si cambia la conclusión.
5. Cuenta muestras independientes y compáralas con el número de efectos.
6. Lee la conclusión y comprueba que mencione heterogeneidad y calidad de la evidencia junto al efecto combinado.
