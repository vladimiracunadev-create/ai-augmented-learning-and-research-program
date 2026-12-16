<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C08 · Machine learning como método de investigación](../31-estadistica-aplicada/B31C08-machine-learning-como-metodo.md) | [Bloque 32](README.md) · [Índice](../INDEX.md) | [B32C02 · Análisis temático →](B32C02-analisis-tematico.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B32C01 — Codificación de datos cualitativos

Bloque: Investigación cualitativa a fondo · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Codificar material de entrevistas con un libro de códigos que otra persona pueda usar y auditar, sin exponer a quienes participaron.

## Concepto y glosario
Codificar es leer el material por partes y adjuntar a cada parte relevante una etiqueta, llamada **código**, que dice qué hay ahí de interés para tu pregunta. El **libro de códigos** es el documento que fija qué significa cada etiqueta, cuándo se usa y cuándo no.

**En palabras sencillas:** es ponerle separadores a una pila de conversaciones para juntar después todo lo que habla de lo mismo, dejando escrito por qué pusiste cada separador donde lo pusiste.

[B04C06](../04-metodologia-cientifica/B04C06-metodos-cualitativos-y-mixtos.md) ya define código y rastro de auditoría, y [B04C08](../04-metodologia-cientifica/B04C08-diseno-de-encuestas-y-entrevistas.md) enseña a entrevistar. Aquí se trabaja el oficio: cómo se corta el texto, cómo se escribe y corrige el libro y qué se hace antes de acercar una transcripción a una IA.

## Laboratorio guiado
Usa el fragmento ficticio del ejemplo trabajado o dos páginas propias sin datos de otras personas.

1. Escribe tu pregunta y numera los turnos de habla. Sin números no hay rastro.
2. Lee todo sin etiquetar y escribe un memo (una nota fechada sobre lo que estás pensando).
3. Codifica en abierto, depura hasta unos cinco códigos y defínelos.
4. Recodifica con esa versión y anota cada duda.
5. Recién entonces pide a una IA que aplique tu libro a un pasaje ficticio. Registra en qué discrepa y qué aceptaste.

## Caso de apertura
Valentina hace su tesis sobre cómo deciden los profesores de liceo si reportan una sospecha de copia. Tiene 14 entrevistas y 127 etiquetas, entre ellas «miedo», «temor», «susto» e «incomodidad». Su directora le pide todos los pasajes en que alguien decidió no reportar. Tarda una tarde y no está segura de haberlos encontrado.

Esa noche piensa pegar las transcripciones en un asistente de IA para que codifique. Tienen nombres de estudiantes menores de edad, el nombre del liceo y el relato de un profesor sobre un sumario en su contra.

Tiene dos problemas. Uno es técnico: sus etiquetas no forman un sistema. El otro es anterior: ese material no es suyo para entregarlo. El caso, la persona y los datos son ficticios.

> 💡 **Ejemplo breve.** Una profesora dice: «No supo explicarme el texto, pero preferí hablar con él a solas». Ponerle «copia» dice de qué habla. Ponerle «resolver en privado» dice qué hizo, y eso sí ayuda a contestar cómo se decide.

![Recorrido de un pasaje de entrevista ficticio: se anonimiza, se segmenta, recibe un código y ese código se busca en el libro de códigos, que se corrige cuando un caso no encaja](../../assets/diagramas/clases/B32C01.svg)

## Conceptos clave en detalle
**Segmento.** Tramo de material que recibe un código. *Definición operacional:* se entiende leído solo y el código habla de todo él. *Contraejemplo:* codificar la palabra «susto», sin saber quién se asustó ni de qué.

**Código descriptivo e interpretativo.** El primero nombra lo que está en la superficie; el segundo, lo que infieres. *Definición operacional:* si para justificarlo basta señalar las palabras, es descriptivo; si necesitas un «porque», es interpretativo. *Contraejemplo:* llamar descriptivo a «encubrimiento».

**Código deductivo e inductivo.** El deductivo viene de la teoría o la pregunta; el inductivo, del material (DeCuir-Gunby, Marshall y McCulloch, 2011, tratan ambos). *Definición operacional:* el libro registra el origen de cada código. *Contraejemplo:* presentar como «surgido de los datos» un código que ya estaba en tu marco teórico.

**Libro de códigos.** Documento versionado que define el sistema. *Definición operacional:* alguien que no estuvo en las entrevistas puede aplicarlo y justificar cada decisión citándolo. *Contraejemplo:* una lista de 40 nombres sin definiciones.

**Seudonimizar y anonimizar.** Lo primero reemplaza identificadores por claves reversibles; lo segundo exige que la persona ya no pueda identificarse por medios razonables. *Definición operacional:* si existe una tabla que une «P07» con un nombre, no es anónimo. *Contraejemplo:* borrar el nombre y dejar «el único profesor de física del liceo de la isla».

## Desarrollo
### Cortar y nombrar

Antes de decidir qué código poner hay que decidir a qué. Puedes codificar por **frase**, si importa cómo se dice; por **episodio** (un suceso contado de principio a fin), si preguntas por decisiones; o por **respuesta completa**, si la pauta es muy estructurada. Para Valentina, que pregunta cómo se decide, la unidad natural es el episodio.

Para nombrar, lee tu lista como respuesta a tu pregunta. «Evaluación», «estudiantes» y «reglamento» no contestan cómo se decide: son asuntos. «Pedir explicación» y «resolver en privado» sí. Si estudias acciones, empieza por un verbo; si estudias cómo alguien entiende algo, puedes usar sus palabras (código *in vivo*: «que no le arruine la vida»).

### Escribir el libro

MacQueen y colaboradores (1998) describen cómo un libro de estructura estandarizada sostiene un análisis que es dinámico y en equipo. Para una tesis, seis campos bastan:

| Campo | Ejemplo |
|---|---|
| Nombre | `RESOLVER-PRIVADO` |
| Definición | Manejar la sospecha con el estudiante sin activar el procedimiento formal |
| Usar cuando | Hay sospecha **y** una acción que la trata fuera del canal institucional |
| No usar cuando | Todavía está averiguando si hubo copia: ver `PEDIR-EXPLICACION` |
| Ejemplo | «Preferí hablar con él a solas» (P03, turno 14) |
| Versión y motivo | v2: se separa de `PEDIR-EXPLICACION` tras P06 |


### Corregir, con registro

Las operaciones habituales son cuatro: **fundir** dos códigos que no logras distinguir («miedo» y «temor»), **dividir** uno que junta cosas opuestas, **subordinar** uno a otro y **retirar** uno que no contesta la pregunta. Cada una se anota con fecha, motivo y material por recodificar. Si divides un código en la entrevista 11, las diez anteriores vuelven a la mesa.

### Comprobar con otra persona

Entrega el libro y 20 o 30 segmentos sin tus códigos puestos. Un desacuerdo puede deberse a una definición ambigua (se reescribe), a una lectura apurada (se conversa) o a un pasaje que admite de verdad dos lecturas (se anota). Si vas a informar un coeficiente, decide antes cuál y sobre qué muestra. O'Connor y Joffe (2020) revisan los argumentos a favor y en contra de medir la fiabilidad entre codificadores; la discusión sigue en [B32C02](B32C02-analisis-tematico.md) y [B32C06](B32C06-rigor-en-investigacion-cualitativa.md).

### Qué no subir a una IA

Pegar texto en un servicio de IA suele ser entregarlo a una empresa que lo procesa en sus servidores. No subas:

- **Audios ni videos de entrevistas.** La voz y la cara identifican.
- **Transcripciones crudas o solo sin nombres.** Cargo, lugar y una anécdota pueden bastar. Rocher, Hendrickx y de Montjoye (2019) mostraron, con datos demográficos, que se puede reidentificar personas incluso en conjuntos muy incompletos.
- **La tabla de claves** ni los consentimientos firmados.
- **Material sensible** (salud, sexualidad, creencias, sanciones) ni nada de menores de edad.
- **Cualquier cosa que tu consentimiento o tu comité no contemplen.**

Desactivar el uso para entrenamiento no lo resuelve: el texto igual salió de tu control. Qué puedes hacer depende del consentimiento, la aprobación ética, tu universidad y la ley; en Chile, parte por [B34C01](../34-investigar-con-personas-en-chile/B34C01-comites-de-etica.md) y [B34C02](../34-investigar-con-personas-en-chile/B34C02-proteccion-de-datos-personales-en-chile.md). Sí puedes pedirle que critique tu libro **sin citas reales**.

## Ejemplo trabajado paso a paso
Retomemos a Valentina. El fragmento es **íntegramente ficticio**; `E` es la entrevistadora, `P03` un profesor y los corchetes marcan reemplazos.

> **11 E:** Cuéntame la última vez que sospechaste que un trabajo no era de quien lo firmaba.
>
> **12 P03:** Un ensayo de [estudiante]. Estaba demasiado bien escrito, y es un cabro que me escribe los correos sin puntos.
>
> **13 E:** ¿Y qué hiciste?
>
> **14 P03:** Lo llamé y le pedí que me explicara el segundo párrafo. No supo. Pero preferí hablar con él a solas y que lo hiciera de nuevo en la sala, conmigo.
>
> **15 E:** ¿Pensaste en reportarlo?
>
> **16 P03:** Sí. Pero son tres reuniones, y si después no lo puedo probar, el que queda mal soy yo. Además él postula a una beca. No le voy a arruinar la vida por un ensayo.

1. **Segmentar.** Los turnos 12 a 16 son un episodio con varios movimientos.
2. **Codificar en abierto.** «Estilo raro», «conoce al alumno», «interrogar», «hablar a solas», «burocracia», «miedo a no probar», «beca», «compasión».
3. **Depurar contra la pregunta.** Las dos primeras son una sola operación: comparar el texto con lo que sabe de la persona. «Burocracia» y «miedo a no probar» son costos para el profesor; «beca» y «compasión», un costo para el estudiante.
4. **Aplicar la versión 1.**

   | Turno | Segmento | Código | Tipo |
   |---|---|---|---|
   | 12 | «demasiado bien escrito… sin puntos» | `DETECTAR-DISCREPANCIA` | Descriptivo |
   | 14 | «le pedí que me explicara» | `PEDIR-EXPLICACION` | Descriptivo |
   | 14 | «preferí hablar con él a solas» | `RESOLVER-PRIVADO` | Descriptivo |
   | 16 | «el que queda mal soy yo» | `COSTO-PARA-DOCENTE` | Interpretativo |
   | 16 | «No le voy a arruinar la vida» | `COSTO-PARA-ESTUDIANTE` | Interpretativo |

5. **Probar la frontera.** P06 dice: «Lo cité a solas para preguntarle cómo lo había escrito». Con la v1 caben `PEDIR-EXPLICACION` y `RESOLVER-PRIVADO`.
6. **Corregir y registrar.** En la v2, lo que define `RESOLVER-PRIVADO` es que la sospecha **se da por tratada** fuera del canal formal; preguntar para averiguar es `PEDIR-EXPLICACION`, sea en privado o no. Se anota: «v2, por P06; recodificar P01 a P05».
7. **Buscar lo que incomoda.** P09 reportó de inmediato porque callar le parecía injusto con el resto del curso. Ningún código lo recoge: nace `COSTO-PARA-TERCEROS`, inductivo, y se revisa lo ya codificado.
8. **Contestar a la directora.** Los pasajes en que alguien decidió no reportar se recuperan ahora en minutos, con entrevista y turno.
9. **Declarar la IA.** Valentina pidió a un asistente que revisara las definiciones de la v2, sin citas. Aceptó una regla de exclusión y lo anotó con fecha. Ninguna transcripción salió de su computador.

## Qué sostiene la evidencia y qué no
**Sostiene como práctica establecida** el uso de libros de códigos estructurados (MacQueen et al., 1998; DeCuir-Gunby, Marshall y McCulloch, 2011) y, **con evidencia en datos demográficos**, que desidentificar no garantiza el anonimato (Rocher, Hendrickx y de Montjoye, 2019). **Está en debate** si exigir fiabilidad entre codificadores en análisis interpretativos (O'Connor y Joffe, 2020).

**No sostiene** que exista un número correcto de códigos ni que un acuerdo alto pruebe que la interpretación es buena. Y el fragmento de esta clase no es evidencia sobre profesores.

## Ejercicios graduados
**Básico.** Para la pregunta «¿cómo deciden los profesores si reportan?», clasifica como código descriptivo, código interpretativo o mero asunto: (a) «reglamento»; (b) «consultar a un colega»; (c) «proteger su autoridad».

<details><summary>Solución</summary>

(a) Es un asunto: caben quien lo cita, quien lo ignora y quien se queja de él. (b) Descriptivo: se justifica señalando que la persona cuenta que consultó. (c) Interpretativo: lo infieres, así que la definición debe decir qué tiene que aparecer en el texto para aplicarlo.

</details>

**Intermedio.** Dos personas codifican 50 segmentos con `RESOLVER-PRIVADO`. Ambas lo aplican en 6, ninguna en 38, solo la primera en 5 y solo la segunda en 1. Calcula el acuerdo observado y el acuerdo sobre los segmentos que al menos una marcó. ¿Qué concluyes?

<details><summary>Solución</summary>

Acuerdo observado: (6 + 38)/50 = 88%. Entre los 12 segmentos que alguna marcó, coincidieron en 6: 50%. El 88% está inflado por los 38 segmentos en que el código no venía al caso, y la asimetría (5 contra 1) sugiere que la primera lee la regla de forma más amplia. Se leen los desacuerdos, se reescribe la regla y se prueba en segmentos nuevos.

</details>

**Avanzado.** Un compañero dice: «Reemplacé los nombres por P01, P02, así que puedo subir las transcripciones a una IA». Una dice: «Soy la única directora mujer que ha tenido esta escuela rural». El consentimiento limita el acceso «al equipo de investigación». ¿Qué le contestas?

<details><summary>Solución</summary>

La frase identifica sin nombrar. Si conserva la tabla de claves, el material está seudonimizado y no anonimizado. Y aunque lo limpiara, un servicio externo no es obviamente «el equipo»: se consulta al comité y puede requerir nuevo consentimiento. Hoy puede codificar él, probar su libro con pasajes inventados y preguntar si su universidad tiene una herramienta autorizada. Si ya subió algo, debe informarlo: borrar la conversación no deshace la entrega.

</details>

## Errores frecuentes
1. **Codificar por asuntos.** Terminas con carpetas tituladas como tu pauta.
2. **Acumular sinónimos.** Cien etiquetas sin definir no se pueden aplicar dos veces igual.
3. **Cambiar el libro sin recodificar.** El resultado pasa a depender de en qué semana leíste cada entrevista.
4. **Creer que sin nombre es anónimo.** La combinación de detalles identifica.

## Prueba de autonomía
Sin IA: un tesista ficticio estudia por qué estudiantes de enfermería no preguntan en sus prácticas. Tiene este pasaje: «La enfermera jefa ya me había dicho delante de todos que eso se aprendía en segundo. Así que cuando no entendí la dosis, se lo pregunté a la técnico en el pasillo». Propone un solo código, `MIEDO`. Escribe dos o tres mejores, con definición, inclusión, exclusión y origen; di qué cambiarías antes de citarlo y si lo pegarías en un asistente de IA.

## Producto evaluable
Libro de códigos de dos páginas: entre cinco y ocho códigos definidos, un fragmento ficticio o autorizado codificado con números de turno, dos cambios de versión con su motivo y declaración de uso de IA.

## Verificación
- ¿Otra persona podría aplicar tu libro sin preguntarte nada?
- ¿Recuperas en minutos los segmentos de un código, con entrevista y turno?
- ¿Sabes qué salió de tu computador y con qué autorización?

## Profundización
Lee completo uno de los dos textos sobre libros de códigos en las fuentes y compara su estructura con la de esta clase. Registra autor, fecha, DOI, sección y estado de verificación. En ruta avanzada, pide a otra persona que aplique tu libro sin tu ayuda.

## Rúbrica de la clase
| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Códigos | Asuntos o sinónimos | Contestan la pregunta | Declaran tipo y origen |
| Libro | Lista de nombres | Inclusión, exclusión y ejemplo | Probado por otra persona |
| Historial | Solo la versión final | Cambios con motivo | Indica qué se recodificó |
| Protección | Solo borra nombres | Trata identificadores indirectos | Vincula cada uso de IA con consentimiento y comité |

## Fuentes de apoyo

- MacQueen, K. M., McLellan, E., Kay, K. y Milstein, B. (1998). *Codebook development for team-based qualitative analysis*. CAM Journal, 10(2). [https://doi.org/10.1177/1525822X980100020301](https://doi.org/10.1177/1525822X980100020301) — Libro de códigos en equipo.
- DeCuir-Gunby, J. T., Marshall, P. L. y McCulloch, A. W. (2011). *Developing and using a codebook for the analysis of interview data: an example from a professional development research project*. Field Methods, 23(2). [https://doi.org/10.1177/1525822X10388468](https://doi.org/10.1177/1525822X10388468) — Construir y enseñar a usar un libro.
- O'Connor, C. y Joffe, H. (2020). *Intercoder reliability in qualitative research: debates and practical guidelines*. International Journal of Qualitative Methods, 19. [https://doi.org/10.1177/1609406919899220](https://doi.org/10.1177/1609406919899220) — Léelo antes de decidir si vas a informar un coeficiente.
- Rocher, L., Hendrickx, J. M. y de Montjoye, Y.-A. (2019). *Estimating the success of re-identifications in incomplete datasets using generative models*. Nature Communications, 10. [https://doi.org/10.1038/s41467-019-10933-3](https://doi.org/10.1038/s41467-019-10933-3) — Por qué quitar nombres no basta; trata de datos demográficos, no de entrevistas.

## Para seguir

- [B32C02 — Análisis temático](B32C02-analisis-tematico.md): cómo se pasa de estos códigos a una respuesta.
- [B32C06 — Rigor en investigación cualitativa](B32C06-rigor-en-investigacion-cualitativa.md): con qué criterios se juzga el análisis.
- [B14C02 — Privacidad, permisos y seguridad](../14-etica-seguridad-y-gobernanza/B14C02-privacidad-permisos-y-seguridad.md): la protección de datos más allá de las entrevistas.
- [Solución orientativa de esta clase](../../solutions/B32C01.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C08 · Machine learning como método de investigación](../31-estadistica-aplicada/B31C08-machine-learning-como-metodo.md) | [Bloque 32](README.md) · [Índice](../INDEX.md) | [B32C02 · Análisis temático →](B32C02-analisis-tematico.md) |
<!-- /nav -->
