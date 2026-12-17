<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B39C05 · Investigación en ingeniería](B39C05-investigacion-en-ingenieria.md) | [Bloque 39](README.md) · [Índice](../INDEX.md) | [B40C01 · Divulgación científica →](../40-sacar-la-investigacion-afuera/B40C01-divulgacion-cientifica.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B39C06 — Investigación en salud

Bloque: Métodos de otras disciplinas · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Distinguir cohortes, casos y controles y ensayos clínicos, calcular la medida que cada diseño permite y revisar su informe con STROBE o CONSORT.

> [!WARNING]
> Esta clase enseña a leer y diseñar estudios. **No es consejo médico**: nada de lo que aparece aquí sirve para diagnosticar, tratar ni cambiar el cuidado de ninguna persona. Si la duda es sobre tu salud, consulta a un profesional. Los requisitos legales y éticos de Chile están en [B34C03](../34-investigar-con-personas-en-chile/B34C03-ley-20120-e-investigacion-en-salud.md) y no se repiten aquí.

## Concepto y glosario
La investigación clínica y epidemiológica compara personas para saber si una **exposición** (algo que les ocurre o hacen) o una **intervención** (algo que el equipo les asigna) se relaciona con un **desenlace** (lo que les pasa después: enfermar, mejorar, hospitalizarse). Los diseños se distinguen por dos preguntas: ¿quién decidió la exposición? y ¿desde dónde se empieza a mirar?

Seis términos:

- **Estudio observacional:** el equipo no asigna la exposición; la registra.
- **Cohorte:** grupos definidos por su exposición y seguidos hacia el desenlace.
- **Casos y controles:** grupos definidos por tener o no el desenlace, en los que se indaga la exposición anterior.
- **Ensayo clínico aleatorizado:** el equipo asigna la intervención al azar y compara los desenlaces.
- **Riesgo:** proporción de personas que presenta el desenlace en un período declarado.
- **Confusión:** mezcla del efecto de la exposición con el de otro factor relacionado con ella y con el desenlace.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Busca tres noticias que digan que algo «aumenta el riesgo de» o «protege contra», abre el artículo original y responde: ¿quién decidió la exposición?, ¿se partió de la exposición o del desenlace?, ¿el verbo del titular es el que permite el diseño?

Documenta insumos, decisiones, método, resultados y una limitación. Trabaja con publicaciones o datos sintéticos, nunca con fichas clínicas. Cuando uses una IA, pide pistas, no le entregues información de pacientes y registra el aporte humano.

![Tres diseños de investigación en salud: la cohorte parte de la exposición y avanza hacia el desenlace, el estudio de casos y controles parte del desenlace y mira hacia atrás, y el ensayo clínico asigna la intervención al azar antes de seguir a los grupos](../../assets/diagramas/clases/B39C06.svg)

## Caso de apertura

Antonia cursa un magíster en salud pública. Tiene permiso para trabajar con una base anonimizada de mil trabajadores de una empresa, seguidos cinco años: 400 en turno de noche y 600 en turno de día, todos sin hipertensión al comienzo. Desarrollaron hipertensión 48 de cada grupo (personas, empresa y cifras ficticias).

«Mismo número de casos, así que el turno de noche no tiene nada que ver», dice un compañero. Antonia divide: 48 de 400 es 12% y 48 de 600 es 8%. Ahora escribe en su borrador: «El turno de noche aumenta en 50% el riesgo de hipertensión». Su profesora le pide una tabla más, por edad. Los trabajadores de noche resultan ser bastante mayores, y dentro de cada tramo de edad la diferencia se achica.

El compañero se equivocó por no usar denominadores. Antonia, por usar un verbo causal en un estudio donde nadie asignó los turnos.

> 💡 **Ejemplo breve.** La gente que usa bastón se cae más que la que no lo usa. Antes de quitarle el bastón a alguien, pregúntate por qué lo estaba usando.

## Conceptos clave en detalle

**Cohorte.** Puede ser prospectiva (se sigue desde hoy) o retrospectiva (se reconstruye con registros). Sirve para estimar incidencia y es poco eficiente con desenlaces raros o que tardan mucho (Grimes y Schulz, 2002). *Contraejemplo:* llamar cohorte a una encuesta aplicada una sola vez; eso es un estudio transversal.

**Casos y controles.** Es rápido, útil con desenlaces raros y más susceptible a sesgos que otros diseños comparativos (Schulz y Grimes, 2002). *Definición operacional:* los controles salen de la misma población que produjo los casos y se eligen con independencia de la exposición. *Contraejemplo:* casos de un hospital de referencia y controles reclutados en un gimnasio.

**Ensayo clínico aleatorizado.** *Definición operacional:* secuencia aleatoria, ocultamiento de la asignación (quien incluye a una persona no puede saber a qué grupo irá) y desenlace principal fijado antes. *Contraejemplo:* dar la terapia nueva a quienes llegan los lunes; la asignación se puede prever.

**Riesgo relativo y diferencia de riesgos.** El primero divide dos riesgos; la segunda los resta. *Definición operacional:* se informan ambos, con período e intervalo de confianza. *Contraejemplo:* «duplica el riesgo» cuando pasó de 1 a 2 personas por cada 100.000.

**Odds ratio.** Razón de chances; la chance (*odds*) es cuántas veces algo ocurre dividido por cuántas no. Es la medida natural de casos y controles. *Contraejemplo:* calcular ahí el riesgo de enfermar; la proporción de enfermos la fijaste al decidir cuántos controles reclutar.

## Desarrollo

### La tabla de dos por dos

Casi todo empieza en cuatro celdas. Con los datos de Antonia:

| | Hipertensión | Sin hipertensión | Total |
|---|---:|---:|---:|
| Turno de noche | 48 | 352 | 400 |
| Turno de día | 48 | 552 | 600 |

- Riesgo en noche: 48/400 = 12%. Riesgo en día: 48/600 = 8%.
- **Riesgo relativo:** 12/8 = 1,5.
- **Diferencia de riesgos:** 12% − 8% = 4 puntos porcentuales en cinco años.

«50% más» y «4 personas más de cada 100 en cinco años» describen los mismos datos. La primera frase impresiona; la segunda permite decidir.

### Los mismos datos, mirados desde el desenlace

Supón que no tienes la base completa: solo puedes entrevistar. Tomas los 96 casos y sorteas 192 controles entre quienes no enfermaron. Te salen 75 de noche y 117 de día.

| | Casos | Controles |
|---|---:|---:|
| Turno de noche | 48 | 75 |
| Turno de día | 48 | 117 |

**Odds ratio:** (48 × 117) / (48 × 75) = 1,56. Entrevistaste a 288 personas en lugar de seguir a mil y llegaste a una cifra parecida. Fíjate en lo que ya no puedes decir: 48 de 123 expuestos enfermos no es un riesgo de nada, porque el 1 a 2 entre casos y controles lo elegiste tú.

El odds ratio se aproxima al riesgo relativo cuando el desenlace es poco frecuente, y bajo ciertas formas de elegir controles estima otras medidas. Cuando el desenlace es común, leer un odds ratio como «tantas veces más riesgo» exagera. Para modelarlo con covariables, sigue en [B31C02](../31-estadistica-aplicada/B31C02-regresion-logistica.md).

### Qué puede salir mal en cada diseño

| Diseño | Amenaza principal | Pregunta que le haces |
|---|---|---|
| Cohorte | Confusión y pérdidas de seguimiento | ¿En qué más difieren los expuestos? ¿Quiénes desaparecieron? |
| Casos y controles | Selección de controles y sesgo de recuerdo | ¿Salen de la misma población? ¿Recuerda igual quien enfermó? |
| Ensayo | Pérdidas tras asignar y conocimiento del grupo | ¿Se analizó a todos los asignados? ¿Sabía el grupo quien midió? |

Ningún diseño gana siempre: no puedes aleatorizar a personas a fumar. Para razonar sobre causas sin asignación, sigue en [B04C05](../04-metodologia-cientifica/B04C05-inferencia-causal.md).

### STROBE: informar un estudio observacional

**STROBE** (*Strengthening the Reporting of Observational Studies in Epidemiology*) es una guía de informe para cohortes, casos y controles y estudios transversales. Su declaración (von Elm y colaboradores, 2007) propone una lista de **22 ítems**: 18 comunes a los tres diseños y 4 con versiones específicas (los ítems 6, 12, 14 y 15). Las listas, combinadas y por diseño, están en [strobe-statement.org](https://www.strobe-statement.org).

Los autores advierten que **no es un instrumento para evaluar la calidad** de un estudio: un trabajo malo puede estar informado por completo.

### CONSORT: informar un ensayo

**CONSORT** (*Consolidated Standards of Reporting Trials*) hace lo propio con ensayos aleatorizados. La versión vigente es **CONSORT 2025** (Hopewell y colaboradores, 2025), que reemplaza a la de 2010: una lista de **30 ítems**, con una sección nueva de ciencia abierta, y un diagrama de flujo que muestra cómo pasaron los participantes por el ensayo. Está en [consort-spirit.org](https://www.consort-spirit.org).

En el mismo sitio está **SPIRIT**, su par para el **protocolo**, es decir, para el plan antes de ejecutar. La regla práctica: SPIRIT cuando escribes qué vas a hacer, CONSORT cuando informas qué hiciste. Usa la lista desde el diseño, no al final.

### Registrar antes

Un ensayo se inscribe en un registro público antes de comenzar, con su pregunta y sus desenlaces. La OMS mantiene la [Plataforma de Registros Internacionales de Ensayos Clínicos (ICTRP)](https://www.who.int/tools/clinical-trials-registry-platform), que permite buscar ensayos; la propia plataforma no inscribe, eso se hace en un registro primario. Para leer un ensayo publicado, abre su registro y compara: si el desenlace principal cambió, el artículo debe explicar por qué.

### Lo que cabe en una tesis

Un ensayo clínico rara vez cabe en un magíster. Sí suelen caber un análisis secundario de una cohorte con acceso autorizado, el protocolo de un ensayo o una revisión sistemática ([B35C01](../35-revisiones-sistematicas-y-metaanalisis/B35C01-protocolo-de-revision-sistematica.md)). Si usas una IA para cotejar tu borrador con STROBE o CONSORT, comprueba cada ítem en la lista oficial: puede inventarlos o darte los de 2010.

## Ejemplo trabajado paso a paso

Volvamos a la tesis de Antonia. Todo es **ficticio**.

1. **Nombrar el diseño.** La exposición ya existía, nadie la asignó, y las personas se siguieron desde ella hacia el desenlace con registros pasados: cohorte retrospectiva.
2. **Fijar la pregunta.** «Entre trabajadores de esta empresa sin hipertensión al inicio, ¿difiere la incidencia a cinco años entre turno de noche y de día?».
3. **Calcular lo crudo.** 12% frente a 8%: riesgo relativo 1,5 y diferencia de 4 puntos.
4. **Sospechar.** La edad se relaciona con la hipertensión y podría relacionarse con el turno. Era una covariable prevista en su plan, antes de mirar.
5. **Estratificar**, es decir, comparar dentro de cada tramo:

   | | Noche | Día | Riesgo relativo |
   |---|---:|---:|---:|
   | Menores de 45 | 12/160 = 7,5% | 22/400 = 5,5% | 1,36 |
   | 45 o más | 36/240 = 15% | 26/200 = 13% | 1,15 |
   | **Todos** | 48/400 = 12% | 48/600 = 8% | 1,50 |

6. **Leer.** El 60% del grupo nocturno tiene 45 años o más, frente a un tercio del diurno. Parte de la asociación cruda era edad. Dentro de los tramos queda una diferencia menor, de unos 2 puntos en ambos, con pocos casos por celda: faltan los intervalos de confianza antes de afirmarla.
7. **Listar lo que sigue abierto.** Peso, tabaco, antecedentes. Y una selección posible: quienes toleran mal la noche se cambian al día o renuncian, de modo que el grupo nocturno que permanece puede ser más sano.
8. **Cotejar con STROBE.** Usa la lista para cohortes y descubre que no había escrito cuántas personas se excluyeron por tener hipertensión al inicio ni cuántas se perdieron en el seguimiento.
9. **Redactar con el verbo que corresponde.** «En esta cohorte retrospectiva, el turno de noche se asoció con mayor incidencia de hipertensión a cinco años (12% frente a 8%); la asociación se atenuó al estratificar por edad. El diseño no permite atribuir la diferencia al turno y puede haber confusión residual y selección por permanencia».

## Qué sostiene la evidencia y qué no

Lo dicho sobre cohortes y casos y controles sigue a Grimes y Schulz; lo dicho sobre STROBE y CONSORT 2025, a sus declaraciones y sitios oficiales. Que un informe siga una guía **no prueba que sus conclusiones sean correctas**. La clase no cubre pruebas diagnósticas ni análisis de supervivencia, y las cifras de Antonia se escribieron para mostrar la confusión: no son evidencia sobre el trabajo nocturno.

## Ejercicios graduados

**Básico.** Identifica el diseño (todos ficticios): (a) se comparan 80 personas con un cáncer poco frecuente y 160 sin él, preguntando por su trabajo de hace veinte años; (b) se sortea entre dos programas de ejercicio a 120 personas tras una cirugía de rodilla; (c) se sigue durante diez años a docentes que usan y no usan amplificación de voz, registrando disfonías.

<details><summary>Solución</summary>

(a) Casos y controles: se partió del desenlace. (b) Ensayo aleatorizado: el equipo asignó por sorteo. (c) Cohorte: se partió de la exposición, no asignada, y se siguió hacia el desenlace. En (c) conviene preguntar enseguida quién decide usar amplificación; si la usa quien ya tenía molestias, hay causalidad inversa.

</details>

**Intermedio.** En una cohorte ficticia, 30 de 1.000 personas expuestas y 10 de 1.000 no expuestas presentan el desenlace en tres años. Calcula riesgo relativo, diferencia de riesgos y odds ratio, y escribe la frase que pondrías en un resumen.

<details><summary>Solución</summary>

Riesgos: 3% y 1%. Riesgo relativo: 3,0. Diferencia: 2 puntos porcentuales, es decir, 20 personas más por cada 1.000 en tres años. Odds ratio: (30 × 990) / (970 × 10) ≈ 3,06, cercano al riesgo relativo porque el desenlace es poco frecuente. Frase: «El desenlace ocurrió en 30 de cada 1.000 personas expuestas y en 10 de cada 1.000 no expuestas en tres años (riesgo relativo 3,0)». Faltarían los intervalos y, por ser observacional, se evita «causó».

</details>

**Avanzado.** Un artículo ficticio concluye que un suplemento «reduce las hospitalizaciones». Método: se comparó a quienes lo compraban en la farmacia de una clínica privada con pacientes de un hospital público que no lo tomaban; de 500 usuarios iniciales se analizó a los 310 que completaron un año. El artículo declara «seguimos STROBE». Haz la revisión.

<details><summary>Solución</summary>

El verbo es causal y el diseño es observacional. Los grupos vienen de poblaciones distintas, con diferencias probables de ingreso, acceso y gravedad. Se excluyó al 38% de los usuarios, y entre quienes no completaron pueden estar los que se hospitalizaron o murieron. Comprar el suplemento de forma sostenida puede ser marca de mejor salud previa. Declarar STROBE permite exigir que informe flujo, pérdidas, confusores y limitaciones, pero no certifica calidad. Conclusión defendible: no puede atribuirse ningún efecto al suplemento con estos datos.

</details>

## Errores frecuentes

1. **Comparar números de casos sin denominadores.** Cuarenta casos pueden ser muchos o poquísimos según entre cuántas personas.
2. **Informar solo la medida relativa.** Sin riesgos absolutos, «el doble» no tiene tamaño.
3. **Calcular riesgos en un estudio de casos y controles.** La proporción de casos la fijó el diseño.
4. **Usar STROBE o CONSORT como sello de calidad.** Son guías para informar; juzgar el riesgo de sesgo es otra tarea ([B35C03](../35-revisiones-sistematicas-y-metaanalisis/B35C03-extraccion-y-riesgo-de-sesgo.md)).

## Prueba de autonomía
Un tesista ficticio de kinesiología revisa registros anonimizados: de 200 corredores que hacían fuerza dos veces por semana, 24 tuvieron una lesión de rodilla en un año; de 300 que no hacían fuerza, 60. Escribe en su conclusión: «El entrenamiento de fuerza previene las lesiones de rodilla». Sin IA, nombra el diseño, calcula riesgos, riesgo relativo y diferencia de riesgos, propone dos explicaciones alternativas, di qué guía de informe corresponde y reescribe la conclusión.

## Producto evaluable
Ficha de una página de un artículo real de salud: diseño, tabla de dos por dos o su equivalente, medida relativa y absoluta cuando el diseño lo permita, tres amenazas concretas, cinco ítems cotejados con STROBE o CONSORT 2025 indicando la página, y una conclusión con el verbo que el diseño autoriza.

## Verificación
- ¿El producto cumple el objetivo «distinguir los diseños, calcular la medida que cada uno permite y revisar su informe»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Lee la declaración STROBE, de acceso abierto, y aplica la lista de tu diseño a un artículo de tu área, anotando página o «no informado» para cada ítem. Después busca un ensayo en la ICTRP, encuentra su publicación y compara el desenlace principal registrado con el publicado. Si estás en ruta avanzada, pide a otra persona que haga el mismo cotejo por separado y resuelvan las discrepancias.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Diseño | Lo nombra por cómo se llama el artículo | Lo identifica por asignación y dirección | Explica por qué ese diseño para esa pregunta |
| Medidas | Cuenta casos | Riesgos, razón y diferencia con período | Distingue qué medida no permite el diseño |
| Amenazas | «Puede haber sesgos» | Nombra confusores o sesgos concretos | Predice en qué dirección moverían el resultado |
| Informe | No usa guía | Coteja con STROBE o CONSORT | Separa calidad del informe y calidad del estudio |
| Conclusión | Verbo causal sin base | Verbo ajustado al diseño | Añade qué estudio resolvería lo pendiente |

## Fuentes de apoyo

- von Elm, E., Altman, D. G., Egger, M., Pocock, S. J., Gøtzsche, P. C. y Vandenbroucke, J. P. (2007). *The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies*. PLoS Medicine, 4(10), e296. [https://doi.org/10.1371/journal.pmed.0040296](https://doi.org/10.1371/journal.pmed.0040296) — La declaración y su lista de 22 ítems. Acceso abierto.
- Hopewell, S. et al. (2025). *CONSORT 2025 statement: updated guideline for reporting randomised trials*. BMJ, 389, e081123. [https://doi.org/10.1136/bmj-2024-081123](https://doi.org/10.1136/bmj-2024-081123) — La versión de 30 ítems y qué cambió.
- Grimes, D. A. y Schulz, K. F. (2002). *Cohort studies: marching towards outcomes*. The Lancet, 359(9303), 341-345. [https://doi.org/10.1016/S0140-6736(02)07500-1](https://doi.org/10.1016/S0140-6736(02)07500-1) — Introducción breve a las cohortes.
- Schulz, K. F. y Grimes, D. A. (2002). *Case-control studies: research in reverse*. The Lancet, 359(9304), 431-434. [https://doi.org/10.1016/S0140-6736(02)07605-5](https://doi.org/10.1016/S0140-6736(02)07605-5) — Elección de casos y controles, recuerdo y confusión.
- World Health Organization (s. f.). *International Clinical Trials Registry Platform (ICTRP)*. [https://www.who.int/tools/clinical-trials-registry-platform](https://www.who.int/tools/clinical-trials-registry-platform) — Qué es el registro de ensayos y dónde buscar.

## Para seguir

- [B34C03 — Ley 20.120 e investigación en salud](../34-investigar-con-personas-en-chile/B34C03-ley-20120-e-investigacion-en-salud.md): qué exige Chile antes de tocar datos o personas.
- [B04C04 — Validez y amenazas a la inferencia](../04-metodologia-cientifica/B04C04-validez-y-amenazas-a-la-inferencia.md): el mapa general de lo que puede fallar.
- [B31C02 — Regresión logística](../31-estadistica-aplicada/B31C02-regresion-logistica.md): odds ratios con varias variables.
- [Solución orientativa de esta clase](../../solutions/B39C06.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B39C05 · Investigación en ingeniería](B39C05-investigacion-en-ingenieria.md) | [Bloque 39](README.md) · [Índice](../INDEX.md) | [B40C01 · Divulgación científica →](../40-sacar-la-investigacion-afuera/B40C01-divulgacion-cientifica.md) |
<!-- /nav -->
