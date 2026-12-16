<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B22C03 · Ciencia como trayectoria acumulativa](../22-identidad-reputacion-y-trayectoria-cientifica/B22C03-ciencia-como-trayectoria-acumulativa.md) | [Bloque 23](README.md) · [Índice](../INDEX.md) | [B23C02 · LaTeX, Markdown, Word y referencias →](B23C02-latex-markdown-word-y-referencias.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B23C01 — Arquitectura del manuscrito e IMRaD

Bloque: Ingeniería de papers asistida por IA. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Redactar un texto científico a partir de evidencias. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

IMRaD: introducción, métodos, resultados, discusión; resumen condensa pregunta, método y hallazgos; referencias sustentan afirmaciones y no se inventan.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

En un benchmark de recuperación, métodos describen consultas y criterios; resultados presentan métricas observadas; discusión reconoce sesgos y límites.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Cadena del manuscrito: de los artefactos a la tabla afirmación-evidencia y a las secciones IMRaD, con las cifras del ejemplo de 40 consultas](../../assets/diagramas/clases/B23C01.svg)

## Caso de apertura

Tienes un viernes libre, una convocatoria de taller que cierra el lunes y esta carpeta: un script que compara dos buscadores sobre la documentación de una biblioteca, una hoja con 40 consultas juzgadas a mano, y notas sueltas de tres semanas. El buscador nuevo acertó en 31 consultas y el de referencia en 27. Le pides a un asistente de IA que «arme el paper» y en dos minutos recibes seis páginas impecables. El texto afirma que el sistema nuevo «supera significativamente» al anterior, menciona que dos anotadores juzgaron la relevancia y reporta un tiempo medio de respuesta de 180 ms.

Ninguna de esas tres cosas ocurrió: no hiciste ninguna prueba estadística, juzgaste tú solo y nunca mediste latencia. El manuscrito es plausible porque los papers de ese género suelen contener esas frases. La decisión difícil no es estilística. Puedes borrar las tres frases y enviar el resto, gastar el fin de semana reconstruyendo el texto desde la evidencia que sí tienes, o no enviar. Y si reconstruyes, tienes que decidir qué título merece un resultado de 31 contra 27. Esta clase te da el procedimiento para esa segunda opción: diseñar la arquitectura del manuscrito antes de redactar su prosa.

## Conceptos clave en detalle

**Afirmación trazable.** Enunciado del manuscrito que puede seguirse hasta un artefacto concreto. *Definición operacional:* a cada frase con contenido empírico le corresponde un archivo, una fila, una figura o una referencia, con ubicación escrita. *Contraejemplo:* «el método es robusto» sin ninguna prueba bajo condiciones alteradas; no hay artefacto al que apuntar.

**Métodos.** Descripción suficiente para que otra persona repita lo hecho o juzgue si fue adecuado. *Definición operacional:* un lector que no habló contigo puede responder qué datos entraron, qué se excluyó, qué se comparó y con qué criterio se decidió un acierto. *Contraejemplo:* «evaluamos con métricas estándar» nombra una familia de decisiones sin tomar ninguna.

**Resultado.** Lo observado al aplicar los métodos, antes de explicar por qué ocurrió. *Definición operacional:* la frase seguiría siendo verdadera aunque tu teoría favorita fuera falsa. *Contraejemplo:* «el sistema nuevo acierta más porque entiende la intención del usuario» mezcla un conteo con una explicación no contrastada.

**Discusión.** Interpretación de los resultados, explicaciones rivales y alcance. *Definición operacional:* contiene al menos una explicación alternativa y la observación que permitiría distinguirla de la propia. *Contraejemplo:* una discusión que repite los resultados con adjetivos más grandes.

**Análisis confirmatorio y exploratorio.** El primero contrasta algo decidido antes de mirar los datos; el segundo busca patrones después. *Definición operacional:* existe, o no, un registro fechado anterior al análisis que contiene la hipótesis. *Contraejemplo:* redactar la introducción como si siempre hubieras predicho el efecto que encontraste. Kerr (1998) llamó a esa práctica HARKing: formular hipótesis cuando los resultados ya se conocen y presentarlas como previas.

**Resumen.** Versión comprimida del argumento completo. *Definición operacional:* toda cifra y toda conclusión del resumen aparece, con la misma fuerza o mayor cautela, en el cuerpo. *Contraejemplo:* un resumen que dice «mejora la recuperación» cuando el cuerpo dice «en 40 consultas de una sola biblioteca se observaron cuatro aciertos más».

## Desarrollo

### IMRaD como contrato de preguntas

IMRaD no es un índice de capítulos. Cada sección promete responder una pregunta distinta, y la mayoría de los manuscritos defectuosos fallan porque una sección responde la pregunta de otra.

| Sección | Pregunta que responde | Evidencia que la sostiene | Falla típica |
|---|---|---|---|
| Introducción | ¿Qué no se sabe y por qué importa? | Literatura leída y verificada | Citar lo que no se leyó |
| Métodos | ¿Qué se hizo exactamente? | Protocolo, código, versiones | Describir lo que se suele hacer |
| Resultados | ¿Qué se observó? | Tablas, figuras, registros | Colar explicaciones |
| Discusión | ¿Qué significa y hasta dónde? | Argumento y rivales | Generalizar fuera de la muestra |
| Resumen | ¿Qué debe saber quien no leerá más? | Todo lo anterior | Prometer más que el cuerpo |

No todo género científico usa IMRaD. Una prueba matemática, un ensayo teórico o una revisión narrativa tienen otras arquitecturas; la tipología del [bloque 20](../20-tipologia-de-articulos-tesis-y-publicaciones/B20C02-papers-empiricos-teoricos-y-de-revision.md) ayuda a decidir antes de forzar el molde.

### El orden de escritura no es el orden de lectura

El lector empieza por el resumen; tú deberías terminar por él. Una secuencia que reduce la invención es esta: tablas y figuras primero, porque fijan qué existe; después métodos, porque explican cómo se produjeron; luego resultados en prosa; a continuación discusión; la introducción casi al final, cuando ya sabes qué pregunta puedes responder; el resumen y el título al cierre.

```mermaid
flowchart LR
    A[Artefactos: datos, logs, codigo] --> B[Tabla afirmacion-evidencia]
    B --> C[Figuras y tablas]
    C --> D[Metodos]
    D --> E[Resultados]
    E --> F[Discusion y limites]
    F --> G[Introduccion]
    G --> H[Resumen y titulo]
    H -->|cada frase vuelve a| B
```

### La tabla afirmación-evidencia como control

Antes de pedir prosa a un modelo, escribe una tabla de cuatro columnas: afirmación, artefacto que la sostiene, ubicación y estado (`observado`, `interpretado`, `pendiente`). El estado `pendiente` es el más valioso, porque convierte un hueco en una tarea visible. La regla de trabajo con IA se deriva de ahí: el modelo recibe solo filas `observado` e `interpretado`, se le prohíbe introducir cifras nuevas, y después comparas mecánicamente cada número del borrador contra la tabla. La plantilla [MANUSCRIPT.md](../../templates/MANUSCRIPT.md) y la de [EVIDENCE.md](../../templates/EVIDENCE.md) sirven de punto de partida.

### Dónde ayuda la IA y dónde degrada el texto

Ayuda en tareas cuyo resultado puedes verificar contra algo que ya tienes: detectar frases de resultados que contienen explicaciones, proponer títulos alternativos, acortar un párrafo, encontrar términos usados con dos sentidos, simular las preguntas de un lector hostil. Degrada el texto cuando debe rellenar un espacio para el que no hay insumo: participantes, parámetros, pruebas estadísticas, referencias, aprobaciones éticas. El límite práctico es la verificabilidad posterior. Además, muchas revistas y congresos tienen políticas sobre declaración del uso de IA; cambian con frecuencia, así que comprueba la vigente en el destino concreto y registra tu uso con [AI-DISCLOSURE.md](../../templates/AI-DISCLOSURE.md).

## Ejemplo trabajado paso a paso

Datos sintéticos, construidos para esta clase: 40 consultas, dos buscadores A (nuevo) y B (referencia), acierto si el documento correcto aparece entre los cinco primeros.

1. **Fija lo observado.** A acierta 31/40 = 77,5 %. B acierta 27/40 = 67,5 %. Diferencia: 10 puntos porcentuales, es decir, 4 consultas.
2. **Mira la estructura pareada.** Las mismas 40 consultas pasan por ambos sistemas. Ambos aciertan en 24, ambos fallan en 6, solo A acierta en 7 y solo B acierta en 3. Comprobación: 24 + 7 = 31 y 24 + 3 = 27.
3. **Pregunta cuánto sostiene la diferencia.** La información está en las 10 consultas discordantes. Si no hubiera diferencia real, cada una caería a favor de A o de B con probabilidad 1/2. Un test de signos exacto bilateral da 2 × (1 + 10 + 45 + 120) / 1024 = 0,344.
4. **Escribe resultados sin interpretar.** «A recuperó el documento correcto entre los cinco primeros en 31 de 40 consultas y B en 27. Discreparon en 10 consultas, 7 a favor de A (test de signos exacto bilateral, p = 0,34; análisis decidido después de obtener los datos)».
5. **Escribe la discusión con una rival.** «La diferencia es compatible con variación por la selección de consultas. Una explicación alternativa es que el autor, único anotador y desarrollador de A, redactara consultas cercanas al vocabulario que A maneja mejor. Un conjunto de consultas escrito por terceros permitiría distinguirlas».
6. **Elige el título que la evidencia paga.** Se descarta «A supera a B en recuperación de documentación». Se acepta «Comparación piloto de dos buscadores sobre 40 consultas de documentación técnica».
7. **Audita el resumen.** Cada cifra del resumen se busca en el paso 1, 2 o 3. Latencia y acuerdo entre anotadores no existen: pasan a «trabajo pendiente» o desaparecen.

## Qué sostiene la evidencia y qué no

Está bien establecido que la estructura IMRaD es una convención dominante en muchas ciencias empíricas y biomédicas, y que separar observación de interpretación facilita la evaluación por terceros. También está documentado el riesgo de presentar hipótesis posteriores como previas (Kerr, 1998) y el de que los modelos de lenguaje generen referencias inexistentes o con errores (Walters y Wilder, 2023).

No está demostrado que seguir IMRaD mejore la calidad de la investigación subyacente: un estudio mal diseñado puede estar impecablemente seccionado. Tampoco hay una proporción universal correcta entre secciones, ni una tabla afirmación-evidencia garantiza que la evidencia enlazada sea buena: solo garantiza que puedes ir a mirarla. El procedimiento de esta clase es una práctica de trabajo razonada, no un protocolo validado experimentalmente por este programa.

## Ejercicio guiado

Usa el laboratorio y la plantilla de paper empírico para redactar un resumen, introducción, métodos y resultados. Cita datos sintéticos como sintéticos.

## Laboratorio aplicado

Crea tabla afirmación-evidencia antes de escribir; separa lo observado, interpretado y pendiente.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Puede la IA completar resultados que no he medido?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B23C01.md).

## Producto de evaluación

Borrador con trazabilidad de cada resultado.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Clasifica cada frase como métodos, resultados o discusión: (a) «Se excluyeron 12 registros sin fecha»; (b) «La caída se debe probablemente al cambio de interfaz»; (c) «El 18 % de las sesiones terminó antes de un minuto»; (d) «Se definió abandono como inactividad superior a 30 minutos».

<details><summary>Solución</summary>

(a) Métodos: es una regla de exclusión aplicada, aunque algunos manuscritos reportan el conteo también en resultados. (b) Discusión: propone una causa. (c) Resultados: es una observación. (d) Métodos: es una definición operacional. La prueba útil es preguntar si la frase seguiría en pie con otra teoría: (b) no, (c) sí.

</details>

**Intermedio.** Un borrador generado con IA dice en su resumen: «En 120 estudiantes, la retroalimentación automática mejoró notablemente la escritura». Tu tabla de evidencia (ficticia) contiene: 120 inscritos, 74 con ensayo inicial y final, puntaje medio inicial 5,8 y final 6,3 en escala 1–10, sin grupo de comparación. Reescribe la frase.

<details><summary>Solución</summary>

Una versión defendible: «De 120 estudiantes inscritos, 74 entregaron ensayo inicial y final; en ellos el puntaje medio pasó de 5,8 a 6,3 (escala 1–10). Sin grupo de comparación, el cambio no puede atribuirse a la retroalimentación automática, y los 46 casos incompletos pueden sesgar la diferencia». Tres correcciones: el denominador real es 74, «mejoró» atribuía causalidad y «notablemente» no tenía criterio.

</details>

**Avanzado.** Analizaste ocho subgrupos y en uno (usuarios móviles) apareció un efecto llamativo. Tu coautor propone reescribir la introducción alrededor de la hipótesis de que el efecto es mayor en móviles. Diseña la alternativa: qué va en cada sección y qué estudio propondrías.

<details><summary>Solución</summary>

La introducción conserva la pregunta original. Métodos declara que se examinaron ocho subgrupos sin hipótesis previa. Resultados reporta los ocho, incluidos los nulos, y marca el análisis como exploratorio. Discusión presenta el efecto en móviles como hipótesis generada, con la advertencia de que entre ocho comparaciones es esperable que alguna destaque por azar, y con al menos una explicación rival. El estudio siguiente registra la hipótesis antes de recolectar datos nuevos y fija de antemano el desenlace y la prueba. Reescribir la introducción como propone el coautor sería HARKing.

</details>

## Errores frecuentes

- **Empezar por el resumen.** Fija una conclusión antes de saber qué permiten los datos, y el resto del texto se deforma para justificarla.
- **Pedir a la IA «completa la sección de métodos».** La instrucción solicita exactamente el contenido que el modelo no puede conocer; lo llenará con lo habitual en el género.
- **Reportar porcentajes sin denominador.** «75 % de mejora» puede ser 3 de 4 casos. El conteo cambia por completo la lectura.
- **Esconder las exclusiones.** El paso de la muestra inicial a la analizada es parte del método; omitirlo impide detectar sesgos de selección.
- **Usar la sección de limitaciones como descargo genérico.** «Se requiere más investigación» no dice qué podría estar mal. Una limitación útil nombra un mecanismo y su dirección probable.
- **Presentar datos sintéticos con gramática de datos reales.** El rótulo debe viajar con la tabla y la figura, porque ambas se copian fuera del manuscrito.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Trazabilidad | Hay cifras sin origen | Toda cifra apunta a un artefacto | Otra persona recorre la tabla y llega a las mismas cifras |
| Separación de secciones | Resultados contienen causas | Observación e interpretación separadas | Cada interpretación trae una rival y cómo distinguirla |
| Métodos | Genéricos | Permiten juzgar lo hecho | Permiten repetirlo sin consultar al autor |
| Alcance | Título y resumen exceden la muestra | Alcance coincide con la evidencia | Declara qué resultado cambiaría la conclusión |
| Uso de IA | No registrado | Declarado por tarea | Declarado, verificado y con salidas rechazadas documentadas |

## Fuentes de apoyo

- Kerr, N. L. (1998). *HARKing: Hypothesizing After the Results are Known*. Personality and Social Psychology Review. [DOI](https://doi.org/10.1207/s15327957pspr0203_4) — Sostiene la distinción entre hipótesis previas y posteriores; lee la definición y la discusión de costos.
- Walters, W. H., y Wilder, E. I. (2023). *Fabrication and errors in the bibliographic citations generated by ChatGPT*. Scientific Reports. [DOI](https://doi.org/10.1038/s41598-023-41032-5) — Sostiene el riesgo de referencias generadas; lee métodos para saber qué modelos y tareas se probaron.
- EQUATOR Network. *Reporting guidelines*. [Sitio oficial](https://www.equator-network.org/) — Guías de reporte por tipo de estudio en salud; busca la que corresponde a tu diseño para completar métodos.

## Para seguir

- [B23C02 — LaTeX, Markdown, Word y referencias](B23C02-latex-markdown-word-y-referencias.md): cómo sostener técnicamente la trazabilidad que diseñaste aquí.
- [B23C04 — Título, resumen y palabras clave](B23C04-titulo-resumen-y-palabras-clave.md): cómo comprimir el argumento sin exagerarlo.
- [B20C02 — Papers empíricos, teóricos y de revisión](../20-tipologia-de-articulos-tesis-y-publicaciones/B20C02-papers-empiricos-teoricos-y-de-revision.md): cuándo IMRaD no es la forma adecuada.
- [Solución orientativa de esta clase](../../solutions/B23C01.md): ábrela solo después de tu intento.

## Lecturas y fuentes de partida

- [UNESCO, Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research). Consulta la sección aplicable y registra su vigencia.
- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B22C03 · Ciencia como trayectoria acumulativa](../22-identidad-reputacion-y-trayectoria-cientifica/B22C03-ciencia-como-trayectoria-acumulativa.md) | [Bloque 23](README.md) · [Índice](../INDEX.md) | [B23C02 · LaTeX, Markdown, Word y referencias →](B23C02-latex-markdown-word-y-referencias.md) |
<!-- /nav -->
