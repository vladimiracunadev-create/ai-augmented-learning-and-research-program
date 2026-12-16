# Respuesta a revisión
| Revisor real o simulación IA (identificar) | Observación | Severidad | Respuesta | Evidencia o cambio | Estado |
|---|---|---|---|---|---|
| | | | | | pendiente |

Declara conflictos, límites y motivos de desacuerdo. No presentes revisión simulada como arbitraje humano. Mantén versiones y resultados negativos.

## Cómo completar esta plantilla
- **Revisor real o simulación IA:** identifica el origen en cada fila, por ejemplo "R1, persona" o "S1, simulación IA". Nunca dejes que el formato sugiera un arbitraje que no existió.
- **Observación:** cita o parafrasea con fidelidad. Si un comentario contiene tres pedidos, divídelo en tres filas.
- **Severidad:** crítica si afecta a la conclusión central, alta si exige un análisis o reduce el alcance, media si mejora la solidez, baja si es de forma.
- **Respuesta:** qué harás o por qué no. Responde a lo preguntado antes de argumentar.
- **Evidencia o cambio:** sección, página, commit o análisis nuevo donde se puede comprobar.
- **Estado:** pendiente, hecho, hecho en parte o desacuerdo razonado. "Hecho" requiere que el cambio exista en la versión que vas a entregar.

Ordena por severidad, resuelve primero lo que puede cambiar resultados y deja la redacción para el final. Guarda la versión recibida por los revisores sin modificar.

## Ejemplo ficticio completado
Observaciones y revisores inventados.

| Revisor real o simulación IA (identificar) | Observación | Severidad | Respuesta | Evidencia o cambio | Estado |
|---|---|---|---|---|---|
| R1, persona (ficticia) | La conclusión usa lenguaje causal con grupos no aleatorizados | Crítica | De acuerdo; reformulamos como asociación | Resumen y sección 5, v3 | hecho |
| R1, persona (ficticia) | Falta incertidumbre en la tabla 2 | Alta | Añadimos intervalos; uno incluye el cero y lo decimos en el texto | Tabla 2 y script de análisis | hecho |
| R2, persona (ficticia) | Eliminar el subgrupo sin efecto | Alta | No lo eliminamos: estaba en el plan de análisis y quitarlo sesgaría el reporte | Protocolo v1, sección de análisis | desacuerdo razonado |
| S1, simulación IA | Sigla sin definir en p. 2 | Baja | Se define | p. 2, v3 | pendiente |

Conflictos: ninguno declarado en el ejemplo. Límite: la simulación IA no cuenta como revisión externa.

## Errores frecuentes
- **Responder "corregido" sin decir dónde.** Obliga a buscar y erosiona la confianza.
- **Ceder ante un pedido incorrecto** para cerrar rápido. El desacuerdo documentado es una respuesta legítima.
- **Omitir observaciones incómodas.** Cada comentario recibido tiene su fila.
- **Hacer desaparecer un resultado negativo** entre una versión y otra.
- **Compartir informes confidenciales con una herramienta de IA** sin comprobar que la política del proceso lo permite.
