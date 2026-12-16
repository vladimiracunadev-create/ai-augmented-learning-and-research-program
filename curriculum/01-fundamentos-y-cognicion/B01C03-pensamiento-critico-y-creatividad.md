<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B01C02 · Metacognición y objetivos](B01C02-metacognicion-y-objetivos.md) | [Bloque 01](README.md) · [Índice](../INDEX.md) | [B01C04 · Lógica y argumentación →](B01C04-logica-y-argumentacion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B01C03 — Pensamiento crítico y creatividad

Bloque: Fundamentos y cognición · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Proponer y refutar alternativas.

## Concepto y glosario
El pensamiento crítico evalúa razones y evidencia; la creatividad genera alternativas útiles que después se contrastan.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura
El cierre contable nocturno de una cooperativa (caso ficticio) tardaba 40 minutos y desde hace dos semanas tarda tres horas. La persona de guardia le describe el síntoma a un asistente de IA y recibe una respuesta fluida: falta un índice en la tabla de movimientos. Encaja. La tabla creció, los índices ausentes producen lentitud y crear uno cuesta una línea.

Antes de ejecutarla nota algo. El proceso no se fue degradando: el 14 tardó 41 minutos y el 15 tardó 178. Una tabla que crece poco a poco no explica bien un escalón. Y el 15 ocurrieron al menos tres cosas: se actualizó el motor de base de datos, se movió la copia de seguridad a la madrugada y se incorporó una sucursal.

Tiene una ventana de mantenimiento esta noche y puede probar una sola cosa en producción. Si aplica la primera idea y el proceso sigue lento, habrá gastado la ventana y añadido un cambio más a un sistema que ya tiene demasiados. Si se dedica a enumerar posibilidades hasta el amanecer, tampoco habrá arreglado nada. Necesita generar alternativas de verdad distintas y elegir la observación más barata que elimine la mayor cantidad de ellas.

> 💡 **Ejemplo breve.** Un proceso lento puede depender de disco, consultas, red o carga; una hipótesis alternativa evita una conclusión apresurada.

![Matriz de predicciones de cuatro hipótesis frente a tres pruebas](../../assets/diagramas/clases/B01C03.svg)

## Conceptos clave en detalle

**Pensamiento divergente.** Fase en que se amplía el conjunto de explicaciones o soluciones candidatas. *Definición operacional:* produces al menos cuatro candidatas que difieren en el mecanismo, sin evaluarlas todavía. *Contraejemplo:* «falta un índice en A, en B, en C y en D» son cuatro frases y una sola idea.

**Pensamiento convergente.** Fase en que se eliminan y ordenan candidatas con criterios explícitos. *Definición operacional:* cada descarte queda asociado a una observación o a un criterio escrito. *Contraejemplo:* quedarse con la opción que mejor suena no converge; solo deja de divergir.

**Predicción discriminante.** Resultado que se espera bajo una hipótesis y no bajo sus rivales. *Definición operacional:* en una tabla de hipótesis por observaciones, la fila de esa observación tiene valores distintos entre columnas. *Contraejemplo:* «el proceso estará lento esta noche» lo predicen todas las hipótesis y no discrimina ninguna.

**Contraejemplo.** Caso en que se cumplen las condiciones de una regla y falla su conclusión. *Definición operacional:* puedes exhibirlo y otra persona puede verificar ambas cosas. *Contraejemplo de contraejemplo:* un caso en que la tabla no creció y el proceso va rápido no refuta «si la tabla crece, el proceso se ralentiza», porque no cumple el antecedente.

**Hipótesis auxiliar.** Supuesto adicional que conecta la hipótesis principal con la observación. *Definición operacional:* responde a «¿qué más tendría que ser cierto para que esta prueba signifique lo que digo?». *Contraejemplo:* si concluyes que no es el disco porque el monitor marca poca actividad, «el monitor mide el volumen correcto» es auxiliar; no es la hipótesis que estabas probando.

**Rescate ad hoc.** Modificación de una hipótesis introducida solo para que sobreviva a un resultado adverso, sin añadir predicciones nuevas. *Definición operacional:* tras el cambio, ya no puedes nombrar ninguna observación que la derribe. *Contraejemplo:* revisar la hipótesis y obtener de la revisión una predicción nueva y comprobable es investigación normal.

## Desarrollo

### Cómo generar alternativas que no sean la misma
Pedirse «más ideas» suele producir variantes de la primera. Funciona mejor forzar ejes distintos:

- **Por capa:** aplicación, datos, infraestructura, red, personas y procedimientos.
- **Por cronología:** qué cambió justo antes, qué coincide en el tiempo, qué es periódico.
- **Por inversión:** si quisiera provocar este síntoma a propósito, ¿qué haría?
- **Por artefacto:** ¿y si no está ocurriendo y lo que cambió es la forma de medir?

Un asistente de IA puede ser útil en esta fase si le pides candidatas por eje y después de haber escrito las tuyas. Si le pides primero, tu lista tenderá a orbitar la suya.

### Cómo refutar con economía
John Platt describió en 1964, con el nombre de inferencia fuerte, una secuencia: formular hipótesis alternativas, idear un experimento cuyos resultados posibles excluyan una o más, ejecutarlo limpiamente y repetir sobre lo que queda. Traducida a trabajo diario, la pregunta deja de ser «¿cómo confirmo mi idea?» y pasa a ser «¿qué observación barata deja menos ideas en pie?».

La salida «ninguna hipótesis sobrevive» es legítima. Significa que la causa no estaba en tu lista, y es información valiosa.

### El mapa de argumentos
El producto de esta clase es un mapa. Una forma suficiente tiene cinco campos por hipótesis: enunciado, razón a favor, predicción discriminante, contraejemplo o dato en contra, y estado (viva, debilitada, descartada). El estado siempre lleva fecha y la observación que lo cambió.

### Variantes y límites
La eliminación limpia supone que actúa una causa dominante. Cuando dos causas se combinan (la copia de seguridad solo estorba con la versión nueva del motor), probar de a una puede absolver a ambas; ahí conviene cruzar factores en un entorno de prueba. Supone también que puedes intervenir: en historia, epidemiología o economía muchas veces solo puedes comparar casos, y la predicción discriminante se busca en registros ya existentes. Y supone un costo de error tolerable: cuando hay personas en riesgo, primero se contiene el daño y después se investiga la causa.

## Ejemplo trabajado paso a paso
Datos **ficticios** del caso de apertura.

1. **Describe la anomalía.** Cierre nocturno: mediana de 40 min hasta el día 14; 178 min el 15 y en torno a 180 desde entonces.
2. **Genera cuatro rivales por ejes distintos.** H1, falta un índice (datos). H2, la actualización del motor cambió planes de ejecución (infraestructura). H3, la copia de seguridad compite por el disco (cronología). H4, la sucursal nueva multiplicó el volumen (personas y procedimientos).
3. **Escribe qué predice cada una** ante tres pruebas:

| Prueba | Costo | H1 | H2 | H3 | H4 |
|---|---|---|---|---|---|
| P1. Ejecutar el cierre a las 14:00 en una réplica con el motor actual y sin copia | 3 h como máximo | Lento | Lento | Rápido | Lento |
| P2. Ejecutar en réplica con el motor anterior, mismos datos | 3 h más preparación | Lento | Rápido | Rápido | Lento |
| P3. Contar filas procesadas antes y después del 15 | 5 min | Sin salto | Sin salto | Sin salto | Salto grande |

4. **Ordena por costo y poder.** P3 cuesta cinco minutos y aísla H4. Va primero.
5. **Ejecuta P3.** Resultado: 1,02 millones de filas el 14 y 1,05 millones el 15, un 2,9 % más. H4 queda debilitada: ese aumento no explica por sí solo multiplicar el tiempo por más de cuatro.
6. **Ejecuta P1.** Resultado: 174 minutos sin copia de seguridad. H3 queda descartada como causa suficiente.
7. **Ejecuta P2.** Resultado: 43 minutos con el motor anterior. H1 predecía «lento» y falla como explicación principal. H2 queda viva.
8. **Intenta derribar la superviviente.** H2 predice además que alguna consulta tendrá un plan distinto entre versiones. Comparar los planes cuesta diez minutos; si fueran idénticos, habría que buscar otro efecto de la actualización.
9. **Decide la intervención.** La ventana de esta noche se usa para fijar o corregir el plan afectado, con reversión preparada. El índice sugerido al principio queda como mejora posible, no como arreglo del incidente.

## Qué sostiene la evidencia y qué no
**Se sostiene** como argumento lógico que una observación compatible con todas las hipótesis no ayuda a elegir entre ellas, y que probar alternativas en paralelo reduce el riesgo de confirmar la primera idea por inercia.

**Es discutible** la tesis fuerte de Platt de que este método explique por qué unos campos avanzan más que otros. El progreso científico depende también de instrumentos, financiación, madurez teórica y de lo manipulable que sea el objeto de estudio.

**No se sostiene** que sobrevivir a tres pruebas demuestre una hipótesis, ni que exista una técnica de creatividad que garantice que la explicación correcta estará en tu lista. El método ordena la búsqueda; no la completa.

## Laboratorio guiado
Formula cuatro explicaciones de una anomalía y diseña una prueba que discrimine cada una.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Defiende la alternativa menos intuitiva sin pedir ideas a IA.

## Producto evaluable
Mapa de argumentos, contraejemplos y criterios.

## Verificación
- ¿El producto cumple el objetivo «proponer y refutar alternativas»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**1. Básico.** «Bajaron las inscripciones al taller». Escribe cuatro explicaciones que difieran en el mecanismo, una por eje.

<details><summary>Solución</summary>

Por capa: el formulario falla en móviles. Por cronología: la convocatoria coincidió con semana de exámenes. Por personas y procedimientos: cambió quién difunde y el correo dejó de enviarse a una lista. Por artefacto: se inscriben igual, pero ahora los registros van a otra hoja y el conteo lee la antigua. Si tus cuatro respuestas son variantes de «hay menos interés», vuelve a intentarlo.
</details>

**2. Intermedio.** Con tus cuatro hipótesis (o las anteriores), elige la primera prueba. Indica su costo y qué concluyes con cada uno de sus dos resultados posibles.

<details><summary>Solución</summary>

Con las anteriores, la primera prueba razonable es contar inscripciones en el destino real de los envíos y compararlas con el conteo publicado: cuesta minutos y es reversible. Si no coinciden, gana fuerza el artefacto y se corrige antes de investigar nada más. Si coinciden, se descarta el artefacto y la siguiente prueba es enviar el formulario desde un móvil. Una respuesta que empieza por encuestar a 300 personas elige la prueba cara antes que la barata.
</details>

**3. Avanzado.** Tu hipótesis era «el formulario falla en móviles». Lo pruebas en tres teléfonos y funciona. Un colega responde: «falla en otros modelos». Lo pruebas en cinco más y funciona. Responde: «falla solo cuando la red es mala». Decide si esto es revisión legítima o rescate ad hoc y qué pedirías.

<details><summary>Solución</summary>

El primer giro era razonable pero amplió la hipótesis sin decir qué modelos. El segundo puede ser legítimo solo si se convierte en predicción arriesgada antes de mirar: «con conexión limitada a una velocidad fijada, fallará más de 1 de cada 5 envíos, y el servidor mostrará peticiones incompletas en las fechas de la caída». Si esa prueba sale negativa y la respuesta es otra condición nueva sin predicción, es rescate ad hoc. Pide dos cosas: el resultado que haría abandonar la hipótesis y un presupuesto de tiempo acordado para esta línea antes de pasar a las rivales.
</details>

## Errores frecuentes
- **Contar variantes como alternativas.** Cuatro versiones del mismo mecanismo caen juntas ante la misma prueba.
- **Buscar la prueba que confirma.** Es psicológicamente más cómoda y suele ser compatible también con las rivales.
- **Cambiar varias cosas a la vez en producción.** Si el síntoma desaparece, no sabrás por qué ni qué conservar.
- **Olvidar la hipótesis de artefacto.** A veces cambió el instrumento y no el fenómeno.
- **Borrar las descartadas.** Sin ellas nadie puede auditar el razonamiento, y alguien volverá a probarlas.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Diversidad | Variantes de una idea | Cuatro mecanismos distintos | Incluye artefacto de medición o causas combinadas |
| Predicciones | Compatibles con todo | Una discriminante por hipótesis | Matriz completa de pruebas por hipótesis |
| Economía | Orden arbitrario | Ordena por costo | Ordena por costo, poder discriminante y reversibilidad |
| Refutación | Solo confirma | Intenta derribar la favorita | Declara antes qué resultado la haría abandonar |
| Mapa | Solo la conclusión | Estados con fecha y observación | Otra persona puede auditarlo sin preguntar |

## Fuentes de apoyo
- Platt, J. R. (1964). *Strong inference*. Science, 146(3642), 347–353. [DOI](https://doi.org/10.1126/science.146.3642.347) — Base del método de hipótesis rivales y pruebas excluyentes.
- Nickerson, R. S. (1998). *Confirmation bias*. Review of General Psychology, 2(2), 175–220. [DOI](https://doi.org/10.1037/1089-2680.2.2.175) — Revisa por qué se buscan pruebas que confirman; lee las secciones sobre prueba de hipótesis.

## Para seguir
- [B01C01 — Epistemología y conocimiento](B01C01-epistemologia-y-conocimiento.md): el supuesto puente y el refutador que este método operacionaliza.
- [B04C03 — Diseño y análisis de investigación](../04-metodologia-cientifica/B04C03-diseno-y-analisis-de-investigacion.md): elegir el diseño cuando la prueba no cabe en una tarde.
- [B05C03 — Verificación y colaboración crítica](../05-agentes-e-ia/B05C03-verificacion-y-colaboracion-critica.md): qué hacer cuando tus fuentes de ideas comparten los mismos errores.
- [Solución orientativa de la prueba de autonomía](../../solutions/B01C03.md). Ábrela solo después de defender tu alternativa por escrito.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B01C02 · Metacognición y objetivos](B01C02-metacognicion-y-objetivos.md) | [Bloque 01](README.md) · [Índice](../INDEX.md) | [B01C04 · Lógica y argumentación →](B01C04-logica-y-argumentacion.md) |
<!-- /nav -->
