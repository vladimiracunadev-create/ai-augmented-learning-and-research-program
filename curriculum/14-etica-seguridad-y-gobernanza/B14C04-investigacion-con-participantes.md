<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B14C03 · Inclusión, acceso y costos](B14C03-inclusion-acceso-y-costos.md) | [Bloque 14](README.md) · [Índice](../INDEX.md) | [B14C05 · Inyección de instrucciones en flujos de investigación →](B14C05-inyeccion-de-instrucciones.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B14C04 — Investigación con participantes

Bloque: Ética, seguridad y gobernanza · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Preparar consentimiento, riesgos y revisión ética.

Resultado de aprendizaje: al terminar podrás preparar un expediente ético inicial (hoja informativa, matriz de riesgos, plan de datos y lista de revisiones pendientes) para un estudio educativo pequeño, y reconocer cuándo no corresponde seguir sin aprobación. Esta clase no constituye asesoría legal ni reemplaza a un comité.

## Concepto y glosario
Hay investigación con participantes cuando se obtiene información de personas o sobre ellas para responder una pregunta: entrevistas, encuestas, observación, registros de uso, textos de estudiantes. El consentimiento informado es un proceso por el cual la persona entiende qué se le propone y decide libremente. La revisión ética es el examen del proyecto por alguien independiente con competencia para hacerlo.

**En palabras sencillas:** antes de usar la vida de otra persona como dato, esa persona tiene que poder decir que no sin que le pase nada malo, y alguien que no seas tú tiene que mirar el plan.

![Matriz de probabilidad y gravedad de riesgos en un estudio educativo ficticio](../../assets/diagramas/clases/B14C04.svg)

## Caso de apertura

Enseñas estadística y quieres saber si un tutor de IA ayuda a tus 35 estudiantes. Tienes todo a mano: el aula virtual guarda sus conversaciones con el tutor, tú pones las notas y el semestre empieza el lunes. Redactas un formulario de una línea: «Acepto que mis datos se usen para mejorar el curso».

Si lo envías, probablemente firmen 35 de 35. Esa unanimidad debería inquietarte: la persona que les pide permiso es la que los aprueba o reprueba. Además, «mejorar el curso» y «publicar un artículo con fragmentos de sus conversaciones» no son la misma finalidad, algunos pueden ser menores de edad y en esas conversaciones la gente escribe cosas como «no entiendo nada, creo que voy a dejar la carrera».

La decisión difícil es qué puedes hacer el lunes, qué debe esperar a una revisión y qué no deberías hacer en ningún caso desde tu posición. El escenario es ficticio.

## Conceptos clave en detalle

**Consentimiento informado.** Autorización específica, comprendida, voluntaria y revocable. *Definición operacional:* la persona puede explicar con sus palabras qué se hará, qué riesgos hay y cómo retirarse, y negarse no le cuesta nada. *Contraejemplo:* una casilla premarcada en la matrícula.

**Relación de poder.** Situación en que quien invita puede afectar intereses de quien es invitado. *Definición operacional:* puedes nombrar una consecuencia que la persona podría temer si se niega. *Contraejemplo:* una encuesta anónima abierta por una organización con la que la persona no tiene vínculo.

**Riesgo.** Posibilidad de daño atribuible a participar, con una probabilidad y una gravedad. *Definición operacional:* se describe como evento concreto, con a quién afecta, cómo se previene y qué se hace si ocurre. *Contraejemplo:* «no hay riesgos» en un estudio que guarda textos personales; el de reidentificación existe.

**Revisión ética independiente.** Evaluación previa por un comité u órgano competente ajeno al equipo. *Definición operacional:* hay una resolución escrita, con fecha, sobre esta versión del protocolo. *Contraejemplo:* que un colega o un asistente de IA opine que «se ve bien».

## Desarrollo

### El consentimiento es la última pieza

Es habitual empezar por el formulario. Conviene empezar antes, por preguntas que un consentimiento no arregla: ¿la pregunta vale la molestia?, ¿el diseño puede responderla?, ¿la selección de personas es justa?, ¿la relación entre riesgos y beneficios es aceptable? Emanuel (2000) ordena requisitos de ese tipo para la investigación clínica y sitúa el consentimiento como uno entre varios. Trasladar ese marco a educación exige cautela, pero la lección central se mantiene: pedir permiso para un estudio inútil no lo vuelve ético.

### Separar roles cuando hay poder

En el caso del docente, hay medidas conocidas para reducir la presión: que invite otra persona; que el docente no sepa quién aceptó hasta después de cerrar las notas; que la actividad de aprendizaje sea la misma para todos y el consentimiento cubra solo el uso de los datos para investigar; que exista una vía de retiro que no pase por el docente. Ninguna elimina el problema por completo, y por eso se describen en el protocolo para que el comité juzgue si alcanzan.

```mermaid
flowchart TD
    A[Idea de estudio] --> B{¿Involucra personas o sus datos?}
    B -->|No: datos sintéticos| C[Seguir y rotular]
    B -->|Sí| D[Preguntar qué revisión corresponde]
    D --> E[Protocolo, riesgos, hoja informativa]
    E --> F{¿Resolución favorable por escrito?}
    F -->|No| G[No reclutar ni recoger]
    F -->|Sí| H[Invitar por tercero, consentir]
    H --> I[Recoger, vigilar incidentes]
    I --> J{¿Cambia el protocolo?}
    J -->|Sí| D
    J -->|No| K[Analizar, cerrar, informar]
```

### Qué debe decir la hoja informativa

Una página, en lenguaje corriente, con: quién hace el estudio y para qué; qué tendrá que hacer la persona y cuánto tiempo toma; qué datos se recogen; quién los verá, incluidos proveedores de IA si los hay; cuánto se guardan; riesgos concretos; que puede negarse o retirarse sin consecuencias; hasta qué momento es técnicamente posible retirar sus datos; y a quién escribir para preguntar o reclamar, incluido alguien ajeno al equipo. La última frase sobre retiro suele faltar: después de publicar resultados agregados, algunas cosas ya no pueden deshacerse, y eso se dice antes.

Las normas sobre qué estudios requieren revisión, quién puede consentir y cómo se tratan datos personales dependen del país, la institución y el ámbito, y se modifican. La Declaración de Helsinki es la referencia internacional para investigación médica; para un estudio educativo, identifica la normativa y el comité que te corresponden y comprueba su vigencia. «Mi caso está exento» es una conclusión que debe emitir quien tiene esa atribución.

## Ejemplo trabajado paso a paso

Matriz de riesgos para el estudio **ficticio** del tutor. Probabilidad (P) y gravedad (G) de 1 a 3, asignadas antes y después de mitigar. Las puntuaciones son juicios para ordenar la conversación; no son mediciones.

1. **Lista eventos concretos.** R1: un estudiante se siente obligado a aceptar. R2: un fragmento publicado permite reconocerlo. R3: una conversación revela una crisis personal y nadie la ve. R4: el grupo sin tutor queda en desventaja para aprobar.
2. **Puntúa sin mitigación** (P × G). R1: 3 × 2 = 6. R2: 2 × 3 = 6. R3: 1 × 3 = 3. R4: 2 × 2 = 4. Suma: 19.
3. **Diseña mitigaciones.** R1: invita otra persona y el docente no conoce la lista hasta cerrar notas. R2: no se publican citas textuales. R3: el tutor no es canal de ayuda, se informa a todos el canal institucional de apoyo y se define quién actúa ante un aviso. R4: ambos grupos reciben el tutor, en orden distinto, antes del examen.
4. **Puntúa de nuevo.** R1: 1 × 2 = 2. R2: 1 × 2 = 2. R3: 1 × 3 = 3. R4: 1 × 2 = 2. Suma: 9.
5. **Lee lo que no bajó.** R3 sigue en 3: la mitigación ordena la respuesta y no reduce la gravedad. Pasa a la primera página del protocolo.
6. **Define detención.** Cualquier evento de gravedad 3 suspende la recolección hasta que el comité se pronuncie.
7. **Separa el calendario.** El lunes se puede: dictar el curso, preparar materiales, ensayar el análisis con datos sintéticos y enviar la consulta al comité. El lunes no se puede: invitar, asignar a grupos con fines de estudio ni analizar conversaciones para la pregunta de investigación.

## Qué sostiene la evidencia y qué no

**Sostiene** que existe un consenso normativo amplio, expresado en documentos como la Declaración de Helsinki, sobre consentimiento, protección de personas en situación de vulnerabilidad y revisión independiente en investigación médica, y que esos principios informan la práctica en otros campos.

**No sostiene** que un formulario firmado pruebe comprensión o voluntariedad, ni que un estudio de bajo riesgo esté automáticamente exento de revisión. Tampoco sostiene que la matriz numérica anterior mida el riesgo: es una herramienta para no olvidar eventos. Y nada en esta clase certifica que un proyecto concreto sea lícito.

## Laboratorio guiado

Elige un estudio educativo que te gustaría hacer y **no reclutes a nadie**. Produce: hoja informativa de una página, matriz con cuatro riesgos antes y después de mitigar, plan de datos (campos, acceso, plazo, borrado) y lista de revisiones por consultar con su fuente. Prueba la hoja con una persona ajena: pídele que te explique a qué estaría diciendo que sí; reescribe lo que no pueda explicar. Puedes usar el [protocolo plantilla](../../templates/PROTOCOL.md). Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución, no le entregues datos personales y registra el aporte humano.

## Autonomía y transferencia

Sin IA: una bibliotecaria quiere grabar en audio las sesiones de un club de lectura de personas mayores para estudiar cómo discuten, y luego transcribirlas con un servicio en la nube. Ella coordina el club desde hace años. Escribe qué riesgos ves, qué cambiarías en la forma de invitar, qué diría tu hoja informativa sobre la transcripción y qué ocurre si una persona se retira en la sesión cuatro.

## Producto evaluable

Expediente ético inicial: hoja informativa, matriz de riesgos, plan de datos y lista de aprobaciones pendientes.

## Verificación
- ¿El producto cumple el objetivo «preparar consentimiento, riesgos y revisión ética»?
- ¿Se distingue lo que puedes hacer ahora de lo que requiere resolución previa?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Ejercicios graduados

**Ejercicio 1 (básico).** Reescribe «Acepto que mis datos se usen para mejorar el curso» para un estudio que analizará puntajes de dos pruebas sin textos libres.

<details><summary>Solución</summary>

«Autorizo a que mis puntajes en las pruebas 1 y 2 de este curso, sin mi nombre, se usen para estudiar si el tutor de IA ayuda a aprender estadística. Los verán dos personas del equipo y se borrarán en la fecha indicada. Puedo decir que no, o retirarme hasta esa fecha de cierre, sin efecto en mis notas». Hay dato, finalidad, acceso, plazo y retiro. Los marcadores de fecha deben completarse con fechas reales.

</details>

**Ejercicio 2 (intermedio).** Un equipo recogió entrevistas con consentimiento «para una tesis sobre hábitos de estudio». Ahora quiere usarlas para afinar un modelo de lenguaje. ¿Qué analizas?

<details><summary>Solución</summary>

Es una finalidad nueva, probablemente no comprendida en lo consentido. Además, entrenar un modelo dificulta o impide el retiro posterior y puede permitir que fragmentos reaparezcan. Corresponde consultar al comité, evaluar un nuevo consentimiento específico y, mientras tanto, no usar las entrevistas para ese fin. Quitar nombres no resuelve la finalidad.

</details>

**Ejercicio 3 (avanzado).** En la semana tres de un estudio aprobado descubres que sería mucho más informativo agregar una encuesta sobre ansiedad. Describe el procedimiento.

<details><summary>Solución</summary>

No se agrega. Se prepara una enmienda: justificación, instrumento, riesgos nuevos (malestar, datos de salud), respuesta ante puntajes preocupantes, quién puede atender a la persona y texto de consentimiento adicional. Se envía al comité y se espera resolución. Si se aprueba, se consiente de nuevo, con posibilidad de seguir en el estudio original sin contestar la encuesta. En el informe se declara la fecha del cambio.

</details>

## Errores frecuentes

1. **Recoger primero y pedir aprobación después.** La revisión es previa; la retroactiva no protege a nadie.
2. **Leer la unanimidad como voluntariedad.** Con relación de poder, puede indicar lo contrario.
4. **Prometer anonimato imposible.** En grupos pequeños se promete lo que se hará: seudónimos, acceso restringido, no citar.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Hoja informativa | Jerga o finalidad vaga | Una página comprensible | Probada con una persona ajena |
| Riesgos | «Sin riesgos» | Eventos concretos con mitigación | Riesgo residual y regla de detención |
| Poder y voluntariedad | No se identifica | Se separan roles | Vía de retiro independiente |
| Revisión | Se da por innecesaria | Instancia identificada | Calendario condicionado a la resolución |

## Fuentes de apoyo

- Emanuel, E. J. (2000). *What Makes Clinical Research Ethical?*. JAMA. [DOI 10.1001/jama.283.20.2701](https://doi.org/10.1001/jama.283.20.2701) — Ordena los requisitos éticos más allá de la firma del consentimiento. Lee la enumeración de requisitos y tradúcela con cautela a educación.
- World Medical Association (2025). *World Medical Association Declaration of Helsinki*. JAMA. [DOI 10.1001/jama.2024.21972](https://doi.org/10.1001/jama.2024.21972) — Norma de referencia para investigación médica con personas; aquí sirve como modelo de principios. Lee consentimiento, poblaciones vulnerables y comités.
- CAST (consultado en 2026). *Universal Design for Learning Guidelines*. CAST. [Página oficial](https://udlguidelines.cast.org/) — Apoya el diseño de hojas informativas comprensibles por vías distintas. Lee las pautas de representación.

## Para seguir

- [B14C02 — Privacidad, permisos y seguridad](B14C02-privacidad-permisos-y-seguridad.md): el plan de datos en detalle.
- [B13C04 — Datos faltantes y abandono](../13-analitica-de-aprendizaje/B13C04-datos-faltantes-y-abandono.md): qué implica analíticamente que alguien se retire.
- [B16C01 — Piloto y verificación de instrumentos](../16-validacion-del-programa/B16C01-piloto-y-verificacion-de-instrumentos.md): cómo pilotar sin adelantarse a la revisión.
- [Solución orientativa de B14C04](../../solutions/B14C04.md): ábrela solo después de haber escrito tu propio intento de la pregunta sin IA.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B14C03 · Inclusión, acceso y costos](B14C03-inclusion-acceso-y-costos.md) | [Bloque 14](README.md) · [Índice](../INDEX.md) | [B14C05 · Inyección de instrucciones en flujos de investigación →](B14C05-inyeccion-de-instrucciones.md) |
<!-- /nav -->
