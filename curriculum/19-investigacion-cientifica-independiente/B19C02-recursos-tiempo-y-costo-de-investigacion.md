<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B19C01 · Carrera sin afiliación universitaria](B19C01-carrera-sin-afiliacion-universitaria.md) | [Bloque 19](README.md) · [Índice](../INDEX.md) | [B19C03 · Redes, mentores y laboratorios abiertos →](B19C03-redes-mentores-y-laboratorios-abiertos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B19C02 — Recursos, tiempo y costo de investigación

Bloque: Investigación científica independiente. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Presupuestar tokens, cómputo, fuentes y revisión. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Token: unidad de procesamiento del modelo que varía por tokenizer. Costo modelo: entrada y salida multiplicadas por sus tarifas por unidad. Tiempo real incluye estudio, prueba y corrección.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Con 200.000 tokens de entrada a 2 USD por millón y 50.000 de salida a 8 USD por millón, costo hipotético: 0,40 + 0,40 = 0,80 USD. No son tarifas vigentes de un proveedor.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Composición del presupuesto hipotético: modelo, verificación, resto del trabajo humano y contingencia](../../assets/diagramas/clases/B19C02.svg)

## Caso de apertura

Felipe (ficticio) quiere clasificar 12.000 resúmenes de artículos con un modelo de lenguaje para una revisión de alcance. Hizo una prueba con 50 documentos, le costó centavos y concluyó que el proyecto es «prácticamente gratis». Le ofreció a una revista local el manuscrito para dentro de seis semanas.

La prueba midió la partida más barata. No incluyó las repeticiones cuando cambie el prompt, la muestra que tendrá que etiquetar a mano para saber si el clasificador sirve, la segunda persona que debe revisar desacuerdos, ni el cargo por publicación, si lo hay. Tampoco midió su tiempo. La decisión que tiene delante es si compromete la fecha con esa información o si antes construye un presupuesto en el que cada línea tenga un supuesto visible y un responsable de revisarlo. Puede que el proyecto siga siendo viable; lo improbable es que el costo dominante sean los tokens.

## Conceptos clave en detalle

**Costo variable.** *Definición:* gasto que crece con la cantidad de unidades procesadas. *Definición operacional:* puedes escribirlo como cantidad × precio unitario, con ambas cosas documentadas. *Contraejemplo:* una suscripción mensual plana no varía con el número de documentos dentro de su límite.

**Costo fijo del proyecto.** *Definición:* gasto que se incurre una vez o por periodo, con independencia del volumen. *Definición operacional:* no cambia si duplicas la muestra. *Contraejemplo:* la revisión manual del 100 % de las salidas parece un gasto general, pero es variable.

**Tiempo humano.** *Definición:* horas de personas en diseño, ejecución, verificación y corrección. *Definición operacional:* se registra en horas y, por separado, se valoriza con una tarifa declarada si se quiere expresar en dinero. *Contraejemplo:* «lo hago yo, así que es gratis» omite el recurso que normalmente se agota primero.

**Factor de reproceso.** *Definición:* multiplicador por ejecuciones repetidas debido a errores, cambios de diseño o verificación. *Definición operacional:* número total de unidades procesadas dividido por unidades finales. *Contraejemplo:* estimar con la corrida exitosa única supone un factor de 1 que rara vez se ha observado al registrar el proceso completo.

**Contingencia.** *Definición:* reserva explícita para incertidumbre no asignada a una partida. *Definición operacional:* un porcentaje o monto con criterio de uso, separado de las estimaciones. *Contraejemplo:* inflar en silencio cada línea impide saber cuánta reserva hay.

**Costo por resultado válido.** *Definición:* gasto total dividido por unidades que superan el control de calidad. *Definición operacional:* requiere definir «válido» antes de calcular. *Contraejemplo:* el costo por llamada a la API puede bajar mientras el costo por resultado válido sube.

## Desarrollo

### Anatomía de un presupuesto

Un presupuesto de investigación asistida por IA tiene al menos seis familias de partidas: modelo o cómputo, fuentes y datos, trabajo humano, verificación, difusión y contingencia. Para cada una registra cantidad, unidad, precio unitario, fuente del precio, fecha y grado de confianza. Las tarifas de modelos, nubes y cargos editoriales cambian con frecuencia: un número sin fecha ni fuente es un supuesto y debe llamarse así.

### Qué hace y qué no hace paper-budget

El comando `paper-budget` del repositorio recibe tokens de entrada, tokens de salida, dos tarifas por millón de tokens y un monto `--other-cost`; devuelve cada componente y el total. No consulta precios, no conoce tu moneda ni estima horas. Úsalo para la parte aritmética y conserva los supuestos fuera, en tu registro. Por ejemplo, con valores hipotéticos:

```bash
uv run python run.py paper-budget --input-tokens 3500000 --output-tokens 600000 \
  --input-rate 2 --output-rate 8 --other-cost 45
```

devuelve `input_cost` 7.0, `output_cost` 4.8, `other_cost` 45.0 y `total` 56.8.

### Comparar manual, nube y local

| Dimensión | Manual | Modelo en la nube | Modelo local |
|---|---|---|---|
| Costo dominante probable | Horas | Verificación y tarifas | Equipo, electricidad y horas de puesta a punto |
| Escala | Lineal en personas | Alta, sujeta a límites de uso | Limitada por el equipo |
| Privacidad | Bajo control propio | Depende de términos y configuración | Bajo control propio si no sale del equipo |
| Reproducibilidad | Depende del protocolo | El servicio puede cambiar o retirar versiones | Se pueden fijar pesos y entorno |
| Riesgo | Fatiga, inconsistencia | Errores plausibles a escala | Menor calidad posible, errores a escala |

La electricidad de un equipo local se aproxima con potencia media en kW × horas × precio del kWh. Mide o declara la potencia; el valor de la etiqueta de la fuente de poder no es el consumo medio.

### Rangos en vez de puntos

Calcula tres escenarios cambiando los dos o tres supuestos más inciertos: favorable, central y adverso. Luego pregunta cuál mueve más el total. Ese es el que merece un piloto. Refinar el precio por token al tercer decimal cuando no sabes si la verificación tomará uno o cuatro minutos por ítem es poner la precisión donde no informa.

## Ejemplo trabajado paso a paso

Presupuesto para los 12.000 resúmenes de Felipe. Tarifas, tokens y tiempos **hipotéticos**.

1. **Tokens por unidad.** 600 de entrada y 50 de salida por resumen.
2. **Reproceso.** Estima tres pasadas completas (dos de ajuste y una final): factor 3. Unidades procesadas: 36.000.
3. **Tokens totales.** Entrada: 36.000 × 600 = 21.600.000. Salida: 36.000 × 50 = 1.800.000.
4. **Costo de modelo** a 2 USD por millón de entrada y 8 de salida: 21,6 × 2 = 43,20 y 1,8 × 8 = 14,40. Subtotal: 57,60 USD.
5. **Verificación.** Muestra de 600 resúmenes, etiquetada por dos personas a 1,5 minutos por ítem: 600 × 2 × 1,5 = 1.800 min = 30 h.
6. **Resto del trabajo humano.** Diseño 25 h, análisis 20 h, escritura 45 h: 90 h. Total humano: 120 h.
7. **Valorización.** A una tarifa interna supuesta de 15 USD/h: 1.800 USD.
8. **Subtotal y contingencia.** 57,60 + 1.800 = 1.857,60. Contingencia de 20 %: 371,52. **Total central: 2.229,12 USD**, sin cargo de publicación ni impuestos.
9. **Participación.** El modelo es 57,60/1.857,60 = 3,1 % del subtotal; el trabajo humano, 96,9 %.
10. **Sensibilidad.** Duplicar la tarifa del modelo agrega 57,60. Duplicar los minutos de verificación agrega 30 h, es decir 450. El segundo supuesto pesa casi 8 veces más.
11. **Calendario.** 120 h a 10 h semanales son 12 semanas. La promesa de seis semanas exigiría 20 h semanales, antes de contingencias. Felipe debe renegociar la fecha o el alcance.

El mismo cálculo, verificable con la biblioteca estándar:

```python
entrada, salida = 36_000 * 600, 36_000 * 50
modelo = entrada / 1e6 * 2 + salida / 1e6 * 8
horas = 600 * 2 * 1.5 / 60 + 90
subtotal = modelo + horas * 15
print(round(modelo, 2), horas, round(subtotal * 1.20, 2))
# 57.6 120.0 2229.12
```

## Qué sostiene la evidencia y qué no

**Sostiene:** la aritmética, dados los supuestos, y la práctica general de registrar datos, pasos y versiones para que otra persona pueda rehacer un análisis computacional (Wilson et al., 2017, en «Para seguir»).

**No sostiene:** ninguna de las tarifas, tiempos o factores de este ejemplo como valores reales; que la asistencia de IA reduzca el tiempo total de una investigación; ni que un piloto de 50 ítems prediga el comportamiento con 12.000.

**Hay que medirlo en cada proyecto:** factor de reproceso, minutos de verificación y tasa de resultados válidos. Registrar estimado frente a real es la única forma de mejorar el próximo presupuesto.

## Ejercicio guiado

Usa el comando paper-budget con precios hipotéticos, registra tiempo humano, revisión, infraestructura y contingencia por separado.

## Laboratorio aplicado

Compara opción local, nube y manual incluyendo electricidad y mantenimiento si puedes estimarlos. Nunca uses precios inventados como cotización.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: Si entrada=1.000.000 a 1 USD/millón y salida=250.000 a 4 USD/millón, ¿costo?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B19C02.md).

## Producto de evaluación

Presupuesto y registro de supuestos.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Con tarifas hipotéticas de 3 USD por millón de tokens de entrada y 12 por millón de salida, calcula el costo de 4.500.000 tokens de entrada y 750.000 de salida.

<details><summary>Solución</summary>

Entrada: 4,5 × 3 = 13,50 USD. Salida: 0,75 × 12 = 9,00 USD. Total: 22,50 USD en tokens. No incluye trabajo humano, otros servicios ni impuestos.

</details>

**Intermedio.** Opción A: 40 USD de modelo, 25 h humanas, 900 salidas válidas de 1.000. Opción B: 120 USD de modelo, 15 h humanas, 980 válidas de 1.000. Con 15 USD/h, ¿cuál tiene menor costo por resultado válido?

<details><summary>Solución</summary>

A: 40 + 375 = 415 USD; 415/900 = 0,461 USD por válido. B: 120 + 225 = 345 USD; 345/980 = 0,352. B es más barata por resultado válido aunque su modelo cueste el triple. Faltaría revisar si las 20 o 100 salidas inválidas se concentran en algún subgrupo, porque eso puede sesgar el análisis aunque el costo sea bajo.

</details>

**Avanzado.** Un equipo local ya disponible consumiría en promedio 0,30 kW durante 80 h, a un precio supuesto de 0,25 USD/kWh, y requeriría 12 h adicionales de puesta a punto valorizadas a 15 USD/h. La nube costaría 57,60 USD. ¿Qué opción es más barata y a partir de cuántos proyectos iguales se revierte, si la puesta a punto se hace una sola vez?

<details><summary>Solución</summary>

Electricidad: 0,30 × 80 × 0,25 = 6,00 USD. Puesta a punto: 180. Un proyecto local: 186,00, más caro que la nube. Con n proyectos: local = 180 + 6n; nube = 57,6n. Local es más barata si 180 < 51,6n, es decir n > 3,49: desde el cuarto proyecto (204 frente a 230,40). El cálculo supone igual calidad, igual verificación y nula depreciación; si el modelo local exige más revisión humana, el punto se desplaza.

</details>

## Errores frecuentes

- **Extrapolar desde el piloto sin factor de reproceso.** El piloto rara vez incluye los cambios de diseño que vendrán.
- **Omitir el trabajo humano.** En muchos proyectos pequeños es la partida mayor, y también la que fija el calendario.
- **Citar precios sin fecha ni fuente.** Impide auditar el presupuesto y hace pasar un supuesto por cotización.
- **Mezclar unidades.** Tarifas por mil y por millón de tokens, horas y minutos o monedas distintas producen errores de órdenes de magnitud.
- **Esconder la contingencia.** Si está repartida dentro de cada línea, no se puede discutir ni liberar.
- **Optimizar costo por llamada.** La métrica relevante es el costo por resultado válido, con «válido» definido antes.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Partidas | Solo tokens | Seis familias o exclusión justificada | Distingue fijo y variable |
| Cálculo | No reproducible | Unidades y operaciones visibles | Comprobado con comando o script |
| Supuestos | Implícitos | Con fuente y fecha o rotulados hipotéticos | Ordenados por influencia en el total |
| Incertidumbre | Un solo número | Contingencia declarada | Escenarios y punto de inversión |
| Seguimiento | Ninguno | Registro de tiempo real | Compara estimado con real y corrige |

## Lecturas y fuentes de partida

- [UNESCO, Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research). Consulta la sección aplicable y registra su vigencia.

## Fuentes de apoyo

- Wilson, G., Bryan, J., Cranston, K., Kitzes, J., Nederbragt, L. y Teal, T. K. (2017). *Good enough practices in scientific computing*. PLOS Computational Biology. [doi:10.1371/journal.pcbi.1005510](https://doi.org/10.1371/journal.pcbi.1005510) — Sostiene el registro de datos, pasos y versiones; lee gestión de datos y organización del proyecto.
- Strubell, E., Ganesh, A. y McCallum, A. (2019). *Energy and Policy Considerations for Deep Learning in NLP*. Proceedings of the 57th Annual Meeting of the ACL. [doi:10.18653/v1/P19-1355](https://doi.org/10.18653/v1/P19-1355) — Sostiene que cómputo y energía son costos a contabilizar; sus cifras corresponden a modelos y precios de su época.
- UNESCO (2023). *Guidance for generative AI in education and research*. [unesco.org](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research) — Marco para decidir qué verificación humana presupuestar; no aporta tarifas.

## Para seguir

- [B19C01 — Carrera sin afiliación universitaria](B19C01-carrera-sin-afiliacion-universitaria.md): la delimitación de la pregunta, que determina casi todas las partidas.
- [B14C03 — Inclusión, acceso y costos](../14-etica-seguridad-y-gobernanza/B14C03-inclusion-acceso-y-costos.md): a quién deja fuera un diseño caro.
- [B27C01 — Protocolo, datos y análisis reproducible](../27-laboratorio-autonomo-de-produccion-cientifica/B27C01-protocolo-datos-y-analisis-reproducible.md): el registro que permite comparar estimado y real.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B19C01 · Carrera sin afiliación universitaria](B19C01-carrera-sin-afiliacion-universitaria.md) | [Bloque 19](README.md) · [Índice](../INDEX.md) | [B19C03 · Redes, mentores y laboratorios abiertos →](B19C03-redes-mentores-y-laboratorios-abiertos.md) |
<!-- /nav -->
