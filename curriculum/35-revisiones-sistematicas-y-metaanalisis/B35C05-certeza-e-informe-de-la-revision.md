<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B35C04 · Combinar resultados: metaanálisis](B35C04-metaanalisis.md) | [Bloque 35](README.md) · [Índice](../INDEX.md) | [B36C01 · Del constructo a los ítems →](../36-construir-y-validar-instrumentos/B36C01-del-constructo-a-los-items.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B35C05 — Certeza de la evidencia e informe de la revisión

Bloque: Revisiones sistemáticas y metaanálisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Valorar con GRADE cuánto confiar en cada resultado de una revisión y redactar un informe completo según PRISMA 2020.

## Concepto y glosario
La certeza de la evidencia es el grado de confianza en que la estimación de un efecto, obtenida del conjunto de estudios, sea correcta. GRADE es un marco para juzgarla por desenlace, en cuatro niveles (alta, moderada, baja y muy baja) y con razones explícitas. El informe de la revisión es el texto que permite a otra persona ver qué se hizo, qué se encontró y por qué se le asigna esa confianza.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Valora la certeza del desenlace principal de un metaanálisis de tu área, dominio por dominio, y compara tu juicio con el de otra persona. Documenta decisiones y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Escala GRADE de cuatro niveles de certeza, con el punto de partida según diseño, cinco razones para bajar y tres para subir, aplicada a un caso ficticio que termina en certeza baja](../../assets/diagramas/clases/B35C05.svg)

## Caso de apertura

Javiera tiene su resultado: seis ensayos aleatorizados, 1.119 estudiantes, g = 0,30 con intervalo de 0,04 a 0,55 (caso y datos ficticios; viene de [B35C04](B35C04-metaanalisis.md)). Su resumen termina: «Existe evidencia sólida de que las tutorías entre pares mejoran el rendimiento».

Su comisión subraya «sólida» y pregunta. ¿Cuántos ensayos tienen problemas de sesgo? Cuatro de seis. ¿Coinciden entre sí? No mucho: el intervalo de predicción cruza el cero. Que sean ensayos aleatorizados dice dónde empieza la confianza, no dónde termina. Javiera tiene que decidir qué palabra puede firmar.

> 💡 **Ejemplo breve.** «El programa sube el puntaje en 0,30» contesta *cuánto*. «Certeza baja» contesta *cuánto le creo a ese 0,30*. Una revisión que da lo primero sin lo segundo deja que el lector suponga la confianza.

## Conceptos clave en detalle

**Certeza de la evidencia.** Confianza en la estimación del efecto para un desenlace, a partir del conjunto de estudios. *Definición operacional:* un nivel de cuatro, con los dominios que lo movieron y por qué. *Contraejemplo:* asignar un nivel a «la revisión» entera o a un solo artículo.

**Inconsistencia.** Resultados que difieren entre estudios sin explicación satisfactoria. *Definición operacional:* se juzga mirando efectos, solapamiento de intervalos, I², tau e intervalo de predicción. *Contraejemplo:* bajar automáticamente porque I² pasó de 50%.

**Evidencia indirecta.** Distancia entre lo que se quería saber y lo que los estudios examinaron. *Definición operacional:* se compara población, intervención, comparador y desenlace de los estudios con los de tu pregunta. *Contraejemplo:* responder sobre permanencia en la carrera con estudios que solo midieron un examen y no decirlo.

**Imprecisión.** Incertidumbre por pocos datos o intervalos anchos. *Definición operacional:* se pregunta si la decisión cambiaría entre un extremo y otro del intervalo. *Contraejemplo:* declarar precisión suficiente porque p < 0,05.

**Sesgo de publicación.** Distorsión porque los estudios disponibles no son una muestra justa de los realizados. *Definición operacional:* se argumenta con la búsqueda, los registros, la literatura no publicada y, si hay suficientes estudios, el gráfico de embudo. *Contraejemplo:* descartarlo porque una prueba de asimetría con seis estudios no fue significativa.

**Tabla de resumen de hallazgos.** Tabla con una fila por desenlace importante: estudios, participantes, efecto con intervalo, certeza y razones. *Definición operacional:* se entiende leída sola. *Contraejemplo:* esconder en el texto el desenlace que salió mal.

## Desarrollo

### Tres preguntas que no son la misma

| Pregunta | Objeto | Herramienta |
|---|---|---|
| ¿Este resultado puede estar sesgado? | Un resultado de un estudio | RoB 2, ROBINS-I ([B35C03](B35C03-extraccion-y-riesgo-de-sesgo.md)) |
| ¿Cuánto confío en el efecto? | El conjunto de estudios, para un desenlace | GRADE |
| ¿Está bien informada la revisión? | El manuscrito | PRISMA 2020 |

Existe todavía una cuarta, la de quien lee revisiones ajenas: ¿puedo fiarme de cómo se hizo esta revisión? Para revisiones de intervenciones en salud está AMSTAR 2, una herramienta de valoración crítica que cubre revisiones con estudios aleatorizados, no aleatorizados o ambos (Shea et al., 2017).

### Cómo funciona GRADE

El esquema básico es el siguiente (Guyatt et al., 2008; Balshem et al., 2011).

1. **Elige los desenlaces** críticos o importantes, incluidos los posibles daños. Cada uno recibe su propia valoración.
2. **Fija el punto de partida.** Los ensayos aleatorizados parten en certeza alta; los estudios observacionales, en baja.
3. **Considera cinco razones para bajar:** riesgo de sesgo, inconsistencia, evidencia indirecta, imprecisión y sesgo de publicación.
4. **Considera los factores que pueden subir la confianza,** entre ellos un efecto grande, un gradiente dosis-respuesta y que la confusión residual plausible actuara en contra del efecto observado.
5. **Asigna el nivel y escribe por qué.** Otra persona debe poder discrepar de un paso concreto.

GRADE ordena juicios; no los calcula. Dos equipos pueden llegar a niveles distintos, y por eso la justificación importa más que la etiqueta. Cuando uses ROBINS-I o trabajes con casos no estándar, revisa la orientación vigente del [GRADE Working Group](https://www.gradeworkinggroup.org/) antes de fijar el punto de partida.

GRADE también separa la certeza de la evidencia de la fuerza de una recomendación. «Deberían financiarse tutorías» depende además de costos, valores, alternativas y contexto. Una tesis puede llegar hasta la certeza y decir con claridad que la recomendación es otra discusión.

Al juzgar, no cuentes dos veces el mismo problema: si el intervalo es ancho solo porque los estudios discrepan, decide en qué dominio lo anotas y dilo.

### Del nivel a la frase

El verbo de la conclusión tiene que corresponder a la certeza. Una convención de trabajo útil:

| Certeza | Redacción posible |
|---|---|
| Alta | «Las tutorías mejoran el rendimiento» |
| Moderada | «Las tutorías probablemente mejoran el rendimiento» |
| Baja | «Las tutorías podrían mejorar el rendimiento» |
| Muy baja | «No sabemos si las tutorías mejoran el rendimiento» |

«No hay evidencia de efecto» y «hay evidencia de que no hay efecto» son frases distintas. La primera puede corresponder a certeza muy baja; la segunda exige un intervalo estrecho alrededor del cero.

### El informe

La lista de PRISMA 2020 tiene 27 ítems y sirve de índice del manuscrito (Page et al., 2021):

| Sección | Ítems | Lo que se olvida con más facilidad en una tesis |
|---|---|---|
| Título y resumen | 1–2 | Identificarla como revisión sistemática; usar la lista para resúmenes |
| Introducción | 3–4 | La pregunta explícita |
| Métodos | 5–15 | Estrategias completas (7), herramientas de automatización (8, 9, 11), método de certeza (15) |
| Resultados | 16–22 | Excluidos que parecían elegibles (16b), sesgo por resultados faltantes (21), certeza por desenlace (22) |
| Discusión | 23 | Separar límites de la evidencia (23b) de límites de tu proceso (23c) |
| Otra información | 24–27 | Enmiendas (24c), financiamiento (25), conflictos (26), datos y código disponibles (27) |

Adjunta la lista con la página de cada ítem. PRISMA dice qué informar; no otorga calidad.

Un asistente de IA puede contrastar tu borrador con la lista o encontrar cifras que no coinciden entre resumen y tablas. No debe asignar la certeza ni redactar las conclusiones por ti.

## Ejemplo trabajado paso a paso

Valoremos el desenlace principal de Javiera. Todo es ficticio.

1. **Desenlace.** Puntaje en el examen de contenido al cierre del semestre.
2. **Punto de partida.** Seis ensayos aleatorizados: alta. El estudio no aleatorizado se valora aparte.
3. **Riesgo de sesgo.** Dos ensayos en riesgo bajo, dos con algunas preocupaciones y dos en riesgo alto por datos faltantes. Sin los dos de riesgo alto, el efecto disminuye de manera apreciable. Juicio: baja un nivel.
4. **Inconsistencia.** I² de 56%, tau de 0,17 e intervalo de predicción de −0,25 a 0,84, sin explicación prevista que dé cuenta de la variación. Juicio: baja un nivel.
5. **Evidencia indirecta.** Primer año, tutoría entre pares, examen de contenido: coincide con la pregunta. Juicio: no baja.
6. **Imprecisión.** El intervalo HKSJ va de 0,04 a 0,55 e incluye efectos menores que 0,20, el mínimo que la comisión consideró relevante antes del análisis. Pero la amplitud se debe en parte a la heterogeneidad ya penalizada. Juicio: preocupación anotada, sin bajar un tercer nivel, con la razón escrita. Otro equipo podría bajar.
7. **Sesgo de publicación.** Se buscaron tesis y actas; con seis estudios el gráfico de embudo informa muy poco. Juicio: no se baja; no se declara ausente.
8. **Factores para subir.** Efecto modesto, sin dosis-respuesta examinada: ninguno.
9. **Nivel.** Alta, menos dos: **baja**.
10. **Fila de la tabla de hallazgos.**

    | Desenlace | Estudios (participantes) | Efecto (IC 95%) | Certeza | Razones |
    |---|---|---|---|---|
    | Examen de contenido al cierre del semestre | 6 ECA (1.119) | g = 0,30 (0,04 a 0,55) | Baja | Riesgo de sesgo (−1), inconsistencia (−1) |
    | Permanencia al año siguiente | Ninguno | No estimable | Sin evidencia | Ningún estudio incluido la midió |

    ECA es ensayo controlado aleatorizado. La segunda fila se queda: era un desenlace del protocolo y su ausencia es un resultado.

11. **Reescribir la conclusión.** Antes: «Existe evidencia sólida de que las tutorías mejoran el rendimiento». Después: «Las tutorías entre pares podrían mejorar el puntaje en exámenes de matemáticas de primer año (g = 0,30; IC 95%: 0,04 a 0,55; certeza baja, por riesgo de sesgo e inconsistencia). El efecto en una facultad particular es incierto y ningún estudio informó permanencia en la carrera».

## Qué sostiene la evidencia y qué no

Es descripción del marco, y se puede comprobar en sus documentos, que GRADE usa cuatro niveles, los aplica a un conjunto de evidencia y no a estudios individuales, y separa la certeza de la fuerza de las recomendaciones (Balshem et al., 2011). La estructura de PRISMA 2020 es igualmente comprobable (Page et al., 2021).

No se sigue que usar GRADE haga objetivo el juicio, ni que «certeza baja» signifique que la intervención no funciona. Las frases por nivel de la tabla de redacción son una convención. Y GRADE se desarrolló para evidencia en salud: su uso en educación, políticas públicas o ingeniería es posible, pero el punto de partida por diseño y el peso de cada dominio pueden discutirse en tu disciplina, y esa discusión pertenece a tu sección de métodos.

## Ejercicios graduados

**Básico.** ¿Qué dominio de GRADE está en juego en cada caso? (a) Todos los estudios se hicieron en liceos y tu pregunta es sobre universidades. (b) Tres ensayos, 90 participantes en total, intervalo de −0,30 a 0,90. (c) Un registro muestra ocho ensayos terminados hace cinco años y solo tres publicados.

<details><summary>Solución</summary>

(a) Evidencia indirecta, por la población. (b) Imprecisión: el intervalo va de un daño apreciable a un beneficio grande. (c) Sesgo de publicación: hay indicio directo de que lo disponible puede no representar lo realizado.

</details>

**Intermedio.** Reescribe con el verbo adecuado y completa lo que falte: «El aula invertida no tiene ningún efecto en la deserción (2 ensayos, 110 estudiantes, razón de riesgos 0,95; IC 95%: 0,50 a 1,80; certeza muy baja)».

<details><summary>Solución</summary>

«No sabemos si el aula invertida cambia la deserción (2 ensayos, 110 estudiantes; razón de riesgos 0,95; IC 95%: 0,50 a 1,80; certeza muy baja)». El intervalo admite reducirla a la mitad o casi duplicarla: eso no es ausencia de efecto. Faltan además las razones de la calificación, que deben acompañar el nivel.

</details>

**Avanzado.** Cuatro estudios observacionales grandes, bien conducidos y concordantes encuentran que asistir a más sesiones de un taller se asocia con mayor aprobación, con un gradiente claro por número de sesiones. Un compañero propone certeza alta «porque hay dosis-respuesta». Evalúa la propuesta.

<details><summary>Solución</summary>

Se parte en baja. Un gradiente dosis-respuesta es un factor que puede subir la confianza, pero aquí tiene una explicación rival directa: quien está más motivado asiste a más sesiones y aprueba más, de modo que la misma confusión produce el gradiente. Antes de subir hay que ver qué se controló y el riesgo de sesgo por confusión. Con confusión seria, no corresponde subir y podría corresponder bajar. Saltar de baja a alta por ese solo argumento no se sostiene.

</details>

## Errores frecuentes

1. **Dar certeza alta porque hay ensayos aleatorizados.** Ese es solo el punto de partida.
2. **Poner la etiqueta sin las razones.** Sin dominios no se puede auditar.
3. **Escribir la conclusión antes que la tabla.** El verbo lo fija el entusiasmo.
4. **Omitir los desenlaces sin datos.** Que nadie haya medido algo importante es un resultado.

## Prueba de autonomía
Una revisión ficticia sobre mentorías y titulación oportuna informa: 4 estudios no aleatorizados, 2.600 estudiantes, todos con participación voluntaria; razón de riesgos combinada 1,40 (IC 95%: 1,28 a 1,53), I² = 8%; se buscó solo en revistas en inglés. Su conclusión dice: «Evidencia robusta demuestra que las mentorías aumentan en 40% la titulación; recomendamos hacerlas obligatorias». Sin IA, valora la certeza dominio por dominio, escribe la fila de la tabla de hallazgos y reescribe la conclusión, incluida la parte de la recomendación.

## Producto evaluable
Capítulo de resultados y conclusión de una revisión, real o sintética: tabla de resumen de hallazgos con razones por desenlace, conclusión calibrada a la certeza y lista PRISMA 2020 completada con la ubicación de cada ítem.

## Verificación
- ¿El producto cumple el objetivo de la clase?
- ¿La explicación distingue hechos de suposiciones?
- ¿Puedes aplicarlo en un caso distinto sin IA?
- ¿Identificaste una limitación y un paso de mejora?

## Profundización
Aplica AMSTAR 2 (Shea et al., 2017) a una revisión publicada que pensabas citar como respaldo central en tu tesis. Anota qué encontraste y si cambia la manera en que la citarás. Registra DOI, versión de la herramienta y fecha.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Desenlaces | Solo los favorables | Todos los del protocolo | Incluye daños y desenlaces sin datos |
| Juicio | Etiqueta suelta | Cinco dominios con razones | Evita contar dos veces y declara casos discutibles |
| Conclusión | Más segura que la evidencia | Verbo acorde a la certeza | Separa certeza de recomendación |
| Informe | «Se siguió PRISMA» | Lista completada | Cada ítem con ubicación y datos disponibles |

## Fuentes de apoyo

- Guyatt, G. H., Oxman, A. D., Vist, G. E., Kunz, R., Falck-Ytter, Y., Alonso-Coello, P. y Schünemann, H. J. (2008). *GRADE: an emerging consensus on rating quality of evidence and strength of recommendations*. BMJ, 336(7650). [https://doi.org/10.1136/bmj.39489.470347.AD](https://doi.org/10.1136/bmj.39489.470347.AD) — Presentación del sistema.
- Balshem, H., Helfand, M., Schünemann, H. J. et al. (2011). *GRADE guidelines: 3. Rating the quality of evidence*. Journal of Clinical Epidemiology, 64(4). [https://doi.org/10.1016/j.jclinepi.2010.07.015](https://doi.org/10.1016/j.jclinepi.2010.07.015) — Los cuatro niveles, el punto de partida y qué los mueve.
- GRADE Working Group (sitio oficial; consultado en diciembre de 2026). [https://www.gradeworkinggroup.org/](https://www.gradeworkinggroup.org/) — Dominios, publicaciones y acceso al manual vigente.
- Page, M. J., McKenzie, J. E., Bossuyt, P. M. et al. (2021). *The PRISMA 2020 statement: an updated guideline for reporting systematic reviews*. BMJ, 372. [https://doi.org/10.1136/bmj.n71](https://doi.org/10.1136/bmj.n71) — La lista de 27 ítems para el informe.
- Shea, B. J., Reeves, B. C., Wells, G. et al. (2017). *AMSTAR 2: a critical appraisal tool for systematic reviews that include randomised or non-randomised studies of healthcare interventions, or both*. BMJ, 358. [https://doi.org/10.1136/bmj.j4008](https://doi.org/10.1136/bmj.j4008) — Para valorar revisiones, incluida la tuya.

## Para seguir

- [B35C04 — Combinar resultados: metaanálisis](B35C04-metaanalisis.md): de dónde salen el efecto y su heterogeneidad.
- [B35C03 — Extracción de datos y riesgo de sesgo](B35C03-extraccion-y-riesgo-de-sesgo.md): el insumo del primer dominio.
- [B04C02 — Revisión del estado del arte](../04-metodologia-cientifica/B04C02-revision-del-estado-del-arte.md): cómo usar el resultado para enunciar la brecha de tu propio estudio.
- [Solución orientativa de esta clase](../../solutions/B35C05.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B35C04 · Combinar resultados: metaanálisis](B35C04-metaanalisis.md) | [Bloque 35](README.md) · [Índice](../INDEX.md) | [B36C01 · Del constructo a los ítems →](../36-construir-y-validar-instrumentos/B36C01-del-constructo-a-los-items.md) |
<!-- /nav -->
