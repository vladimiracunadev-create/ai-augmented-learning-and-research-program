<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B35C02 · Buscar y cribar con PRISMA](B35C02-buscar-y-cribar-con-prisma.md) | [Bloque 35](README.md) · [Índice](../INDEX.md) | [B35C04 · Combinar resultados: metaanálisis →](B35C04-metaanalisis.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B35C03 — Extracción de datos y riesgo de sesgo

Bloque: Revisiones sistemáticas y metaanálisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Extraer los datos de los estudios incluidos con trazabilidad y juzgar el riesgo de sesgo de cada resultado con la herramienta que corresponde a su diseño.

## Concepto y glosario
Extraer es pasar la información de cada estudio a un formulario común, con el lugar exacto de donde salió cada dato. Evaluar el riesgo de sesgo es juzgar si la forma en que se produjo un resultado pudo alejarlo sistemáticamente de la verdad, es decir, moverlo en una dirección aunque el estudio se repitiera con muchísimas personas.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Extrae dos estudios de tu tema en paralelo con otra persona, coteja campo por campo y evalúa el riesgo de sesgo del desenlace principal. Documenta decisiones y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Dos rutas para evaluar riesgo de sesgo: cinco dominios de RoB 2 para ensayos aleatorizados y siete dominios de ROBINS-I para estudios no aleatorizados, con sus categorías de juicio](../../assets/diagramas/clases/B35C03.svg)

## Caso de apertura

Javiera y su compañero Tomás extraen por separado los siete estudios sobre tutorías entre pares (caso y cifras ficticios; viene de [B35C02](B35C02-buscar-y-cribar-con-prisma.md)). En el estudio E03, ella calcula un efecto de 0,44 desviaciones estándar y él, 3,10. La tabla del artículo informaba errores estándar, avisados en una nota al pie, y Tomás los copió como desviaciones estándar.

Resuelto eso, aparece algo que ningún cotejo detecta: en ese estudio los alumnos eligieron si iban a tutoría. El 0,44 está bien copiado, pero quizá mide la diferencia entre quien va voluntariamente a estudiar más y quien no.

> 💡 **Ejemplo breve.** Un dato puede estar perfectamente extraído de un estudio muy sesgado, y un dato mal extraído puede venir de un ensayo impecable. Son dos controles distintos y ninguno reemplaza al otro.

## Conceptos clave en detalle

**Formulario de extracción.** Plantilla con los campos que se buscarán en todos los estudios. *Definición operacional:* cada campo tiene nombre, definición, unidad, valores admitidos y código para «no informado». *Contraejemplo:* una columna «resultados» donde cada día se escribe algo distinto.

**Trazabilidad.** Posibilidad de volver del dato a su origen. *Definición operacional:* cada cifra lleva informe, página y tabla o párrafo. *Contraejemplo:* «media = 62,4», sin más; en tres meses nadie sabrá si era la ajustada o la cruda.

**Riesgo de sesgo.** Posibilidad de un error sistemático en un resultado por cómo se diseñó, ejecutó, analizó o informó. *Definición operacional:* se juzga por dominios, para un resultado concreto, con una justificación citada. *Contraejemplo:* «el artículo es malo porque la revista es poco conocida».

**Pregunta orientadora.** Pregunta mayormente factual que conduce al juicio de un dominio (*signalling question* en las herramientas). *Definición operacional:* se contesta sí, probablemente sí, probablemente no, no o sin información, con apoyo textual. *Contraejemplo:* saltar directamente a «riesgo bajo» por impresión general.

**Confusión.** Situación en que un factor que predice el desenlace predice también quién recibe la intervención. *Definición operacional:* se listan de antemano los factores que deberían estar controlados y se comprueba estudio por estudio. *Contraejemplo:* aceptar «los grupos eran similares en edad» cuando lo que importa es la preparación previa en matemáticas.

## Desarrollo

### Diseñar el formulario

Parte del protocolo. PRISMA 2020 pide informar cuántas personas extrajeron y si fueron independientes (ítem 9), qué desenlaces se buscaron y cómo se eligió entre resultados múltiples (10a), y qué otras variables se recogieron y qué se supuso ante información faltante (10b). Un formulario mínimo tiene cinco bloques:

| Bloque | Campos para la revisión de Javiera |
|---|---|
| Identificación | ID de estudio, informes asociados, país, año, financiamiento |
| Diseño | Aleatorizado o no, unidad de asignación, cómo se formaron los grupos |
| Muestra | n asignado y n analizado por grupo, curso, puntaje de ingreso |
| Intervención y comparador | Quién tutoriza, sesiones, obligatoriedad, qué recibió el otro grupo |
| Resultado | Instrumento, momento, media, dispersión **y su tipo**, n, página y tabla |

El campo «dispersión y su tipo» existe por el caso de apertura. Desviación estándar, error estándar e intervalo de confianza se parecen en la página y no son intercambiables. Para un grupo de tamaño n, el error estándar de la media es la desviación estándar dividida por la raíz de n.

### Extraer de a dos

Buscemi et al. (2006) compararon, en un piloto, extracción simple y doble: la simple produjo más errores (diferencia relativa de 21,7%) y tomó 36,1% menos de tiempo. Si no puedes duplicar todo, duplica al menos las cifras que entran al cálculo y los juicios de sesgo, y declara qué se hizo una sola vez. Pilota el formulario antes y concilia mirando el artículo, no votando.

### Cuando falta un dato

En orden: búscalo en suplementos; escribe a los autores y anota fecha y respuesta; calcúlalo desde otros estadísticos, guardando la fórmula; si nada funciona, el estudio queda en la revisión y fuera de esa síntesis. Nunca un valor «razonable» sin declarar.

### Elegir la herramienta según el diseño

**Ensayos aleatorizados: RoB 2** (Sterne et al., 2019). Evalúa cinco dominios; cada uno termina en «riesgo bajo», «algunas preocupaciones» o «riesgo alto»:

1. Sesgo originado en el proceso de aleatorización.
2. Sesgo por desviaciones de la intervención prevista.
3. Sesgo por datos faltantes del desenlace.
4. Sesgo en la medición del desenlace.
5. Sesgo en la selección del resultado informado.

**Estudios no aleatorizados de intervenciones: ROBINS-I** (Sterne et al., 2016). Compara el estudio con el ensayo aleatorizado hipotético que intenta emular y evalúa siete dominios; la versión de 2016 usa las categorías bajo, moderado, serio y crítico, además de «sin información»:

1. Sesgo por confusión.
2. Sesgo en la selección de participantes hacia el estudio.
3. Sesgo en la clasificación de las intervenciones.
4. Sesgo por desviaciones de las intervenciones previstas.
5. Sesgo por datos faltantes.
6. Sesgo en la medición de los desenlaces.
7. Sesgo en la selección del resultado informado.

En esa versión, un estudio juzgado en riesgo crítico se considera demasiado problemático para aportar evidencia útil y no debería entrar en ninguna síntesis. El sitio oficial de ambas herramientas es [riskofbias.info](https://www.riskofbias.info/); en diciembre de 2026 ofrece también una versión 2 de ROBINS-I, ROBINS-E para estudios de exposiciones y ROB ME para sesgo por evidencia faltante en una síntesis. Comprueba qué versión usas y nómbrala.

Ambas nacieron en salud y no sirven para evaluar estudios cualitativos ni encuestas descriptivas.

### Cómo se aplica bien

Se juzga **por resultado** (el mismo ensayo puede tener riesgo bajo para un examen corregido a ciegas y alto para la satisfacción autorreportada), con la guía abierta, de a dos, con la cita que sostiene cada juicio y sin sumar puntos: un fallo grave no se compensa con cuatro dominios buenos. Esto juzga un resultado de un estudio; la certeza del conjunto se ve en [B35C05](B35C05-certeza-e-informe-de-la-revision.md).

Un modelo de lenguaje puede proponer en qué página está cada campo, pero puede tomar la columna equivocada o completar con una cifra plausible lo que no está. Toda cifra se verifica contra el PDF, y su juicio de sesgo no cuenta como el de un segundo revisor.

## Ejemplo trabajado paso a paso

El estudio E03 de Javiera, completo. Todo es ficticio.

1. **Cotejar.** Guarda esto como `cotejo.py`. Solo usa la biblioteca estándar.

   ```python
   from math import sqrt

   # Dos extracciones independientes del mismo estudio ficticio (E03)
   javiera = {"n_t": 48, "media_t": 62.4, "de_t": 11.8,
              "n_c": 51, "media_c": 57.1, "de_c": 12.3, "semana": 17}
   tomas = {"n_t": 48, "media_t": 62.4, "de_t": 1.7,
            "n_c": 51, "media_c": 57.1, "de_c": 1.72, "semana": 17}


   def smd(x):
       gl = x["n_t"] + x["n_c"] - 2
       s = sqrt(((x["n_t"] - 1) * x["de_t"] ** 2 + (x["n_c"] - 1) * x["de_c"] ** 2) / gl)
       return (x["media_t"] - x["media_c"]) / s


   dif = [k for k in javiera if javiera[k] != tomas[k]]
   print(f"campos comparados: {len(javiera)}; discrepancias: {len(dif)}")
   for k in dif:
       print(f"  {k}: Javiera {javiera[k]} | Tomás {tomas[k]}")
   print(f"diferencia estandarizada según Javiera: {smd(javiera):.2f}")
   print(f"diferencia estandarizada según Tomás:   {smd(tomas):.2f}")
   for g in ("t", "c"):
       print(f"error estándar de Tomás x raíz de n, grupo {g}: "
             f"{tomas['de_' + g] * sqrt(tomas['n_' + g]):.1f}")
   ```

2. **Leer la salida.** `uv run --no-project python cotejo.py` imprime:

   ```text
   campos comparados: 7; discrepancias: 2
     de_t: Javiera 11.8 | Tomás 1.7
     de_c: Javiera 12.3 | Tomás 1.72
   diferencia estandarizada según Javiera: 0.44
   diferencia estandarizada según Tomás:   3.10
   error estándar de Tomás x raíz de n, grupo t: 11.8
   error estándar de Tomás x raíz de n, grupo c: 12.3
   ```

3. **Diagnosticar.** Coinciden en n, medias y semana, y difieren justo en las dos dispersiones. Las de Tomás, multiplicadas por la raíz de n, devuelven exactamente las de Javiera: eran errores estándar. La nota de la tabla 2, página 9, lo confirma.
4. **Conciliar.** Se guarda 11,8 y 12,3, con la anotación «DE; la tabla 2 (p. 9) informa EE, convertido como EE × √n». La discrepancia y su resolución quedan en la bitácora.
5. **Elegir herramienta.** Los alumnos decidieron si asistir. No hubo aleatorización: corresponde ROBINS-I.
6. **Evaluar confusión.** El protocolo listaba dos factores que debían controlarse: puntaje de ingreso en matemáticas y motivación o hábitos de estudio. El estudio ajusta por el primero y no mide el segundo (p. 7: «participation was voluntary»). Juicio propuesto por ambos: riesgo serio, con dirección probable a favor de la tutoría.
7. **Evaluar el resto.** Intervención registrada por lista de asistencia; examen común corregido por docentes que no sabían quién asistió; 6% sin examen, similar entre grupos. Ningún otro dominio llega a serio.
8. **Juicio global.** Serio, por el dominio de confusión. No se promedia con los dominios que salieron bien.
9. **Redactar la fila.** «E03. No aleatorizado. Examen final, semana 17. DME = 0,44 (n = 48 y 51). ROBINS-I (2016): riesgo serio por confusión (autoselección, sin medida de motivación; p. 7); probable sobreestimación». DME es diferencia de medias estandarizada: la diferencia de medias dividida por la desviación estándar combinada.

## Qué sostiene la evidencia y qué no

Que la extracción por una persona genera más errores tiene respaldo de un estudio piloto, que no halló diferencias sustanciales en la estimación para la mayoría de los desenlaces (Buscemi et al., 2006). No se sostiene que dos personas con la misma herramienta lleguen al mismo juicio, ni que «riesgo bajo» signifique resultado verdadero. Y trasladar estas herramientas a educación o ciencias sociales exige adaptaciones que debes declarar.

## Ejercicios graduados

**Básico.** ¿Qué herramienta usarías para cada estudio? (a) Se sortearon 120 alumnos a tutoría o lista de espera. (b) Se compararon dos facultades, una con programa y otra sin él. (c) Se entrevistó a 15 tutores sobre su experiencia.

<details><summary>Solución</summary>

(a) RoB 2. (b) ROBINS-I, atendiendo en especial a la confusión: las facultades difieren en muchas cosas y, con solo dos unidades, el programa es casi indistinguible de la facultad. (c) Ninguna de las dos: es un estudio cualitativo, no estima el efecto de una intervención y se evalúa con criterios propios de ese diseño.

</details>

**Intermedio.** Un ensayo informa, para el grupo de tratamiento, media 70,0, error estándar 1,5 y n = 64; para control, media 64,0, error estándar 1,5 y n = 64. Calcula la diferencia de medias estandarizada. ¿Cuánto habría dado tomando los errores estándar por desviaciones?

<details><summary>Solución</summary>

La desviación estándar de cada grupo es 1,5 × √64 = 12. DME = 6/12 = 0,50. Confundiéndolas: 6/1,5 = 4,0, ocho veces más, porque √64 = 8. Un efecto educativo de 4 desviaciones estándar debe hacerte volver a la nota de la tabla antes que celebrar.

</details>

**Avanzado.** Un ensayo aleatorizó a 200 alumnos. Rindieron el examen final 95 de 100 en tutoría y 62 de 100 en control; los autores comparan solo a quienes rindieron. Juzga el dominio pertinente de RoB 2 y di qué dirección podría tener el sesgo.

<details><summary>Solución</summary>

Es el dominio de datos faltantes: falta 5% en un grupo y 38% en el otro, y es verosímil que faltar dependa de cómo le iba al alumno. Riesgo alto salvo evidencia en contrario. Si en control desertaron los más débiles, el efecto se subestima; si se ausentaron los fuertes, se sobreestima. El sorteo no protege de lo que ocurrió después.

</details>

## Errores frecuentes

1. **Copiar la dispersión sin leer su tipo.** Puede multiplicar el efecto por cinco o por diez.
2. **Calificar estudios en vez de resultados.** El sesgo depende del desenlace.
3. **Sumar dominios en un puntaje.** Oculta que un solo fallo puede invalidar el resultado.
4. **Evaluar y no usar la evaluación.** Si no afecta la síntesis ni la conclusión, fue decoración.

## Prueba de autonomía
Un artículo ficticio dice: «Ofrecimos tutorías a todos los alumnos de cálculo. Asistieron 140 y no asistieron 210. Aprobaron el 81% y el 58%, respectivamente. No se registraron otras variables. Los alumnos que abandonaron el curso antes del examen (n = 90) fueron excluidos. Las tutorías elevan la aprobación en 23 puntos». Sin IA, diseña la fila de extracción, elige la herramienta, juzga los tres dominios que te parezcan más comprometidos con su justificación y escribe qué harías con el estudio en la síntesis.

## Producto evaluable
Tabla de extracción de al menos tres estudios con página y tabla de origen, bitácora de discrepancias y tabla de riesgo de sesgo por dominio con una cita por juicio.

## Verificación
- ¿El producto cumple el objetivo de la clase?
- ¿La explicación distingue hechos de suposiciones?
- ¿Puedes aplicarlo en un caso distinto sin IA?
- ¿Identificaste una limitación y un paso de mejora?

## Profundización
Aplica un dominio completo de RoB 2 o de ROBINS-I, con sus preguntas orientadoras, a un estudio real de tu tema. Registra herramienta, versión, fecha y la cita que sostiene tu juicio.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Formulario | Campos libres | Campos definidos con unidad | Pilotado y con tipo de dispersión explícito |
| Trazabilidad | Cifras sin origen | Página y tabla por cifra | Conversiones con fórmula y bitácora |
| Herramienta | Puntaje inventado | La adecuada al diseño | Versión declarada y adaptaciones justificadas |
| Juicios | Impresión general | Por dominio, con cita | Por resultado, de a dos, con dirección probable argumentada |
| Consecuencias | Ninguna | Se informan | Entran en sensibilidad y en la conclusión |

## Fuentes de apoyo

- Buscemi, N., Hartling, L., Vandermeer, B., Tjosvold, L. y Klassen, T. P. (2006). *Single data extraction generated more errors than double data extraction in systematic reviews*. Journal of Clinical Epidemiology, 59(7). [https://doi.org/10.1016/j.jclinepi.2005.11.010](https://doi.org/10.1016/j.jclinepi.2005.11.010) — Extracción simple frente a doble.
- Sterne, J. A. C., Savović, J., Page, M. J. et al. (2019). *RoB 2: a revised tool for assessing risk of bias in randomised trials*. BMJ, 366. [https://doi.org/10.1136/bmj.l4898](https://doi.org/10.1136/bmj.l4898) — Ensayos aleatorizados; los cinco dominios.
- Sterne, J. A. C., Hernán, M. A., Reeves, B. C. et al. (2016). *ROBINS-I: a tool for assessing risk of bias in non-randomised studies of interventions*. BMJ, 355. [https://doi.org/10.1136/bmj.i4919](https://doi.org/10.1136/bmj.i4919) — Estudios no aleatorizados; los siete dominios.
- Page, M. J., McKenzie, J. E., Bossuyt, P. M. et al. (2021). *The PRISMA 2020 statement: an updated guideline for reporting systematic reviews*. BMJ, 372. [https://doi.org/10.1136/bmj.n71](https://doi.org/10.1136/bmj.n71) — Ítems 9 a 11: qué informar de esta etapa.
- Risk of bias tools (sitio oficial; consultado en diciembre de 2026). [https://www.riskofbias.info/](https://www.riskofbias.info/) — Versiones vigentes, guías y plantillas.

## Para seguir

- [B35C04 — Combinar resultados: metaanálisis](B35C04-metaanalisis.md): qué se hace con las cifras extraídas.
- [B35C01 — Protocolo de una revisión sistemática](B35C01-protocolo-de-revision-sistematica.md): donde se fijaron desenlaces y herramienta.
- [B07C07 — Estadística inferencial](../07-laboratorios/B07C07-estadistica-inferencial.md): si error estándar o intervalo aún no te son familiares.
- [Solución orientativa de esta clase](../../solutions/B35C03.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B35C02 · Buscar y cribar con PRISMA](B35C02-buscar-y-cribar-con-prisma.md) | [Bloque 35](README.md) · [Índice](../INDEX.md) | [B35C04 · Combinar resultados: metaanálisis →](B35C04-metaanalisis.md) |
<!-- /nav -->
