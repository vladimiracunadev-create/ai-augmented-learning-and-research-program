<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B15C03 · Integración de agentes y laboratorios](../15-integraciones/B15C03-integracion-de-agentes-y-laboratorios.md) | [Bloque 16](README.md) · [Índice](../INDEX.md) | [B16C02 · Preregistro y replicación →](B16C02-preregistro-y-replicacion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B16C01 — Piloto y verificación de instrumentos

Bloque: Validación del programa · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Probar antes de afirmar eficacia.

## Concepto y glosario
Un piloto evalúa viabilidad y calidad de instrumentos; no prueba eficacia general.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Un equipo construyó una prueba de 12 preguntas para medir si la gente sabe verificar una cita bibliográfica. La pilotaron con cinco colegas y el resultado fue magnífico: promedio 11,4 de 12. El borrador del informe dice «el instrumento fue validado».

Miras las grabaciones. En la pregunta 3, cuatro de los cinco preguntaron en voz alta «¿puedo usar internet?» y alguien del equipo les contestó que sí. En la 9, dos acertaron porque la opción correcta era la más larga. Y los cinco trabajan en la oficina de al lado y ayudaron a discutir el temario.

El piloto no salió bien: salió inútil, porque no tuvo ocasión de salir mal. La decisión es qué se hace con dos semanas disponibles antes de la aplicación real: ¿se corrige lo visto y se sigue, se repite el piloto con otra gente o se reformula la pregunta del estudio? Y, sobre todo, qué frase puede escribirse en el informe. El caso es ficticio.

> 💡 **Ejemplo breve.** Cinco participantes pueden revelar instrucciones ambiguas, pero no demostrar superioridad estadística.

![Probabilidad de observar al menos una vez un problema según el tamaño del piloto](../../assets/diagramas/clases/B16C01.svg)

## Conceptos clave en detalle

**Piloto.** Ensayo a escala reducida cuyo objetivo es averiguar si un estudio puede hacerse y cómo mejorarlo. *Definición operacional:* sus preguntas son de viabilidad (¿se entiende?, ¿cuánto tarda?, ¿se registra bien?, ¿la gente termina?). *Contraejemplo:* comparar dos grupos de ocho personas para decidir qué método enseña más.

**Verificación del instrumento.** Comprobación de que la prueba, pauta o registro funciona como se diseñó. *Definición operacional:* se ejecutan casos con respuesta conocida, incluidos casos que deben fallar, y se observa qué hace el instrumento. *Contraejemplo:* leer la prueba y opinar que está clara.

**Acuerdo entre evaluadores.** Grado en que dos personas, con la misma pauta y por separado, asignan la misma puntuación. *Definición operacional:* se calcula sobre un conjunto puntuado de forma independiente antes de conversar. *Contraejemplo:* puntuar juntos y reportar que no hubo desacuerdos.

**Criterio de avance.** Condición escrita antes del piloto que decide entre seguir, modificar o no seguir. *Definición operacional:* indicador, umbral y acción. *Contraejemplo:* «avanzaremos si el piloto es satisfactorio».

**Incidencia.** Desvío entre lo planeado y lo ocurrido. *Definición operacional:* se registra con momento, qué pasó, a cuántas personas afectó, gravedad y qué se hizo. *Contraejemplo:* recordar al final que «hubo algunos problemas con el formulario».

## Desarrollo

### Tres ensayos en orden

Conviene pilotar en tres pasadas, de barata a cara. **Con datos sintéticos:** se inventan respuestas, incluidas respuestas vacías, absurdas y perfectas, y se corre todo el flujo hasta la tabla final; aquí aparecen errores de puntuación, columnas que faltan y divisiones por cero, sin molestar a nadie. **Con lectura en voz alta:** dos o tres personas resuelven la tarea diciendo lo que entienden; aquí aparecen instrucciones ambiguas y pistas involuntarias. **En condiciones reales:** personas parecidas a la población final, sin ayuda del equipo; aquí aparecen los tiempos, los abandonos y los dispositivos que no cargan. Las dos últimas involucran personas y pueden requerir revisión ética previa, según se trató en [B14C04](../14-etica-seguridad-y-gobernanza/B14C04-investigacion-con-participantes.md).

```mermaid
flowchart TD
    A[Datos sintéticos] --> B{¿El flujo produce la tabla correcta?}
    B -->|No| A
    B -->|Sí| C[Lectura en voz alta]
    C --> D{¿Se entiende sin explicación?}
    D -->|No| C
    D -->|Sí| E[Piloto en condiciones reales]
    E --> F{Criterios de avance}
    F -->|Verde| G[Estudio]
    F -->|Ámbar| H[Modificar y repetir la parte afectada]
    F -->|Rojo| I[No seguir con este diseño]
```

### Qué puede ver un piloto pequeño

Si un problema afecta a una fracción p de las personas, y estas se comportan de forma independiente, la probabilidad de verlo al menos una vez con n participantes es 1 − (1 − p)ⁿ.

| Problema que afecta a | n = 5 | n = 10 | n = 20 |
|---:|---:|---:|---:|
| 30 % | 83,2 % | 97,2 % | 99,9 % |
| 20 % | 67,2 % | 89,3 % | 98,8 % |
| 10 % | 41,0 % | 65,1 % | 87,8 % |

La lectura es doble. Cinco personas son muy valiosas para problemas frecuentes. Y «no vimos ningún problema con cinco» es compatible con uno que afecte a una de cada diez: con p = 10 %, eso ocurre el 59 % de las veces.

### Qué no puede decir

Thabane et al. (2010) distinguen los objetivos legítimos de un piloto y advierten contra usarlo para probar hipótesis de eficacia; la extensión de CONSORT para pilotos (Eldridge et al., 2016) pide reportar objetivos de viabilidad y criterios de progresión. La traducción al informe es un cambio de verbos. Puede decirse «se detectó», «tardó», «se corrigió». No puede decirse «mejora», «es eficaz» ni, por sí solo, «está validado».

## Ejemplo trabajado paso a paso

Acuerdo entre dos evaluadoras sobre 20 respuestas **sintéticas**, puntuadas «logrado» o «no logrado».

1. **Puntúan por separado.** Ambas dicen logrado en 12 casos; ambas dicen no logrado en 4; solo A dice logrado en 3; solo B dice logrado en 1.
2. **Acuerdo bruto.** (12 + 4)/20 = 80 %.
3. **Marginales.** A marca logrado 15 veces (75 %) y B, 13 veces (65 %).
4. **Acuerdo esperado por azar** con esos marginales: 0,75 × 0,65 + 0,25 × 0,35 = 0,4875 + 0,0875 = 0,575.
5. **Kappa de Cohen:** (0,80 − 0,575)/(1 − 0,575) = 0,225/0,425 ≈ 0,53. El 80 % lucía mejor porque, con tantos «logrado», coincidir era fácil.
6. **Lee los cuatro desacuerdos.** Tres ocurren en respuestas que citan la fuente correcta sin indicar página. La pauta no decía si eso bastaba.
7. **Corrige la pauta, no a las evaluadoras.** Se agrega: «logrado exige localizar el pasaje». Se puntúan 20 respuestas **nuevas**; recalcular sobre las mismas, ya discutidas, inflaría el acuerdo.
8. **Aplica el criterio de avance** fijado antes: acuerdo bruto ≥ 85 % en el segundo lote y ninguna pregunta con más de 20 % de consultas de aclaración. Si se cumple, se avanza; si no, otra iteración.

## Qué sostiene la evidencia y qué no

**Sostiene** que los pilotos son útiles para viabilidad, procedimientos e instrumentos, y que existen guías de reporte que separan esos fines de la evaluación de eficacia.

**No sostiene** que haya un n universal para pilotar, ni que la fórmula de detección valga cuando las personas se influyen o se parecen mucho entre sí, ni que un kappa determinado sea «suficiente» con independencia de lo que se decidirá con las puntuaciones. El 85 % del ejemplo es una elección ilustrativa.

## Laboratorio guiado
Diseña un piloto con criterios de seguridad, tareas claras y registro de incidencias; usa datos sintéticos primero.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Identifica qué datos faltan para una evaluación confirmatoria.

## Producto evaluable
Protocolo y criterios de avance.

## Verificación
- ¿El producto cumple el objetivo «probar antes de afirmar eficacia»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica como pregunta de piloto o de estudio confirmatorio: (a) ¿la prueba cabe en 25 minutos?; (b) ¿el tutor mejora la retención?; (c) ¿se guardan bien las respuestas desde un teléfono?

<details><summary>Solución</summary>

(a) y (c) son de piloto: viabilidad y procedimiento. (b) es de eficacia y requiere un diseño comparativo con precisión suficiente, asignación defendible y análisis fijado antes.

</details>

**Ejercicio 2 (intermedio).** Sospechas que un fallo de carga afecta al 15 % de los dispositivos. ¿Cuántas personas independientes necesitas para verlo al menos una vez con probabilidad de 90 % o más?

<details><summary>Solución</summary>

Se busca el menor n con 1 − 0,85ⁿ ≥ 0,90, es decir, 0,85ⁿ ≤ 0,10. Con n = 14, 0,85¹⁴ ≈ 0,103, todavía no. Con n = 15, 0,85¹⁵ ≈ 0,087. Se necesitan 15. En la práctica, para un fallo de dispositivo conviene además elegir deliberadamente dispositivos distintos en vez de confiar en el muestreo.

</details>

**Ejercicio 3 (avanzado).** Dos evaluadores puntúan 50 entregas: ambos aprueban 44, ambos reprueban 1, solo el primero aprueba 3 y solo el segundo aprueba 2. Calcula acuerdo bruto y kappa, y explica qué le dirías a quien quiere reportar solo el primero.

<details><summary>Solución</summary>

Acuerdo bruto: 45/50 = 90 %. Marginales de aprobación: 47/50 = 0,94 y 46/50 = 0,92. Acuerdo esperado: 0,94 × 0,92 + 0,06 × 0,08 = 0,8648 + 0,0048 = 0,8696. Kappa: (0,90 − 0,8696)/(1 − 0,8696) = 0,0304/0,1304 ≈ 0,23. El 90 % se obtiene casi solo porque ambos aprueban a casi todos. Para la decisión que importa, detectar entregas que no alcanzan, coincidieron en 1 de las 6 que alguno reprobó. Hay que reportar la tabla completa y enriquecer el lote con casos dudosos.

</details>

## Errores frecuentes

1. **Pilotar con el propio equipo.** Conoce la intención de cada pregunta y completa mentalmente lo que falta.
2. **Ayudar durante la sesión.** Cada aclaración oral es un defecto del instrumento que quedó sin registrar.
3. **Reportar solo acuerdo bruto.** Con categorías desbalanceadas puede ser alto por azar.
4. **Mezclar los datos del piloto con los del estudio.** Se recogieron con otro instrumento, el anterior a las correcciones.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Preguntas | De eficacia | De viabilidad | Cada una con indicador |
| Secuencia | Directo a personas | Sintéticos primero | Tres pasadas documentadas |
| Criterios de avance | Posteriores | Escritos antes, con umbral | Con acción para verde, ámbar y rojo |
| Informe | «Validado» | Describe hallazgos de viabilidad | Cuantifica qué no podría haberse visto |

## Fuentes de apoyo

- Thabane, L. et al. (2010). *A tutorial on pilot studies: the what, why and how*. BMC Medical Research Methodology. [DOI 10.1186/1471-2288-10-1](https://doi.org/10.1186/1471-2288-10-1) — Sostiene para qué sirve y para qué no un piloto. Lee objetivos, criterios de éxito y errores de interpretación.
- Eldridge, S. M. et al. (2016). *CONSORT 2010 statement: extension to randomised pilot and feasibility trials*. BMJ. [DOI 10.1136/bmj.i5239](https://doi.org/10.1136/bmj.i5239) — Guía de reporte para pilotos aleatorizados. Lee la lista de comprobación y los criterios de progresión.

## Para seguir

- [B16C02 — Preregistro y replicación](B16C02-preregistro-y-replicacion.md): el paso siguiente, fijar el análisis del estudio real.
- [B13C02 — Diseño comparativo de intervención](../13-analitica-de-aprendizaje/B13C02-diseno-comparativo-de-intervencion.md): qué exige la pregunta de eficacia.
- [B16C04 — Medir si el programa enseña](B16C04-medir-si-el-programa-ensena.md): instrumentos puestos al servicio de evaluar el programa.
- [Solución orientativa de B16C01](../../solutions/B16C01.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B15C03 · Integración de agentes y laboratorios](../15-integraciones/B15C03-integracion-de-agentes-y-laboratorios.md) | [Bloque 16](README.md) · [Índice](../INDEX.md) | [B16C02 · Preregistro y replicación →](B16C02-preregistro-y-replicacion.md) |
<!-- /nav -->
