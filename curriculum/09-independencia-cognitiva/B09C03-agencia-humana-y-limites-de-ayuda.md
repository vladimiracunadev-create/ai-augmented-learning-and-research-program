<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B09C02 · Retención y reconstrucción](B09C02-retencion-y-reconstruccion.md) | [Bloque 09](README.md) · [Índice](../INDEX.md) | [B10C01 · Proyecto integrador tipo magíster →](../10-trayectorias-avanzadas/B10C01-proyecto-integrador-tipo-magister.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B09C03 — Agencia humana y límites de ayuda

Bloque: Independencia cognitiva · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Decidir cuándo, cómo y por qué usar IA.

## Concepto y glosario
Agencia implica conservar las decisiones, asumir responsabilidad y poder revisar el resultado.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Define modalidades libre, socrática, crítica y sin IA; registra cuándo cambias de modalidad.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Árbol de decisión para elegir entre modalidad sin IA, socrática o crítica, y libre con verificación](../../assets/diagramas/clases/B09C03.svg)

## Caso de apertura

Una doctoranda prepara la sección de discusión de su tesis. Le pregunta a un asistente qué podría explicar un resultado inesperado y recibe cinco hipótesis, ordenadas, con la tercera desarrollada de forma muy convincente. Dos horas después tiene seis páginas escritas alrededor de esa tercera hipótesis. Su directora lee y pregunta: «¿Por qué descartaste un problema de medición?».

Ella no lo descartó. Nunca estuvo en la lista. Cada paso que dio fue suyo, revisó el texto, corrigió frases y podría defender que «la IA solo sugirió». Sin embargo, la decisión más importante del capítulo, qué explicaciones merecían considerarse, la tomó otro. Ahora debe decidir si conserva las seis páginas, y sobre todo qué regla de trabajo se da para que la próxima vez se entere antes.

> 💡 **Ejemplo breve.** En una revisión académica, la IA puede sugerir hipótesis pero el investigador comprueba y elige.

## Conceptos clave en detalle

**Agencia.** Capacidad efectiva de fijar fines, elegir entre alternativas y responder por la elección. *Definición operacional:* para cada decisión relevante puedes nombrar qué otras opciones había, por qué elegiste esta y qué te haría cambiarla. *Contraejemplo:* aprobar con un clic la única propuesta que se te presentó; hubo autorización, no elección.

**Punto de decisión.** Momento del trabajo en que opciones distintas conducen a resultados sustantivamente distintos. *Definición operacional:* si otra persona eligiera diferente, cambiaría la conclusión, el riesgo o a quién afecta. *Contraejemplo:* elegir entre dos sinónimos en un párrafo rara vez lo es.

**Sesgo de automatización.** Tendencia a aceptar la salida de un sistema automatizado sin la comprobación que se haría por otros medios. *Definición operacional:* se observa como errores de comisión (seguir una indicación errónea) o de omisión (no ver lo que el sistema no señaló). *Contraejemplo:* aceptar sin revisar el resultado de una suma en una calculadora probada es confianza calibrada, no sesgo.

**Descarga cognitiva.** Uso de acciones o recursos externos para reducir lo que hay que procesar o recordar. *Definición operacional:* puedes nombrar la demanda mental trasladada y el soporte que la asume. *Contraejemplo:* pedir una segunda opinión sobre una conclusión ya formada no traslada la formación de la conclusión.

**Reversibilidad.** Posibilidad de deshacer una acción y sus efectos a un costo aceptable. *Definición operacional:* sabes cómo se revierte, cuánto tarda y quién se ve afectado mientras tanto. *Contraejemplo:* «siempre puedo borrar el correo» después de enviado a doscientas personas.

## Desarrollo

### Cuatro modalidades, cuatro contratos

El laboratorio pide definir modalidades. Funcionan cuando cada una dice qué puede hacer la herramienta y qué se queda contigo.

| Modalidad | La IA puede | Se queda contigo | Úsala cuando | Señal para salir |
|---|---|---|---|---|
| Libre | Producir borradores completos | Comprobar y decidir si se usa | Tarea delegable y verificable | No sabrías detectar un error |
| Socrática | Preguntar y dar pistas | Formular y resolver | La habilidad debe ser tuya | Llevas tiempo trabada sin avance |
| Crítica | Objetar algo que ya escribiste | La primera versión y el fallo sobre cada objeción | Tienes una posición | Empiezas a aceptar todas las objeciones |
| Sin IA | Nada | Todo | Diagnóstico, evaluación, datos que no puedes compartir | Terminó el objetivo de la sesión |

### El orden importa

El caso de apertura no se arregla usando menos IA, sino cambiando el orden. Si la doctoranda hubiera escrito primero sus propias cuatro explicaciones y después pedido en modalidad crítica «¿qué explicación importante falta aquí?», habría tenido dos fuentes de alternativas en lugar de una. La regla general: en los puntos de decisión, **genera antes de consultar**. Quien ve primero la lista ajena tiende a evaluar dentro de ella.

### Fallos en las dos direcciones

Parasuraman y Riley (1997) distinguen, para la automatización en general, el uso, el mal uso por confianza excesiva, el desuso por desconfianza que lleva a ignorar una ayuda valiosa y el abuso por automatizar sin atender a las consecuencias para quienes operan. La tipología es útil porque recuerda que una política de agencia puede fallar por restrictiva. Negarse a usar un verificador que habría encontrado un error en tus tablas no aumenta tu autonomía.

### Un árbol para decidir

```mermaid
flowchart TD
    A[Tengo una tarea] --> B{¿Puedo compartir estos datos?}
    B -- No o no lo sé --> S[Sin IA hasta aclararlo]
    B -- Sí --> C{¿La habilidad debe ser mía?}
    C -- Sí --> D{¿Ya lo intenté por mi cuenta?}
    D -- No --> S2[Sin IA primero]
    D -- Sí --> E[Socrática o crítica]
    C -- No --> F{¿Sabría detectar un resultado malo?}
    F -- No --> G[Buscar antes un método de comprobación o a una persona]
    F -- Sí --> H[Libre, con verificación]
```

### Cómo se escribe una política personal

Cabe en una página y tiene cinco partes: tareas que no delego y por qué; modalidad por defecto para cada tipo de tarea frecuente; qué compruebo siempre antes de firmar; qué declaro y a quién, según las reglas de mi institución o de la publicación, que conviene revisar en su versión vigente; y fecha de revisión. El diario de autonomía es su contraparte empírica: registra los cambios de modalidad y su motivo. Si después de un mes el diario contradice la política, una de las dos está mal.

## Ejemplo trabajado paso a paso

Semana ficticia de la doctoranda, reconstruida desde su diario.

1. **Listar sesiones.** 12 sesiones de trabajo: 6 en modalidad libre, 2 socráticas, 1 crítica y 3 sin IA.
2. **Marcar puntos de decisión.** Identifica 8 decisiones que podían cambiar una conclusión: elección de variables, exclusión de casos, dos pruebas estadísticas, lista de explicaciones, dos inclusiones bibliográficas y el título.
3. **Preguntar quién generó las alternativas.** En 5 de las 8, la primera lista de opciones la produjo el asistente. En 3, ella.
4. **Calcular.** 5/8 = 62,5% de los puntos de decisión con marco inicial ajeno. No es un índice validado; es un número para conversar consigo misma.
5. **Cruzar con reversibilidad.** De esas 5, el título y las dos inclusiones bibliográficas se revierten en minutos. La exclusión de casos y la lista de explicaciones reorganizan capítulos enteros.
6. **Escribir dos reglas, no diez.** «Antes de excluir datos, escribo el criterio sin consultar». «Antes de pedir explicaciones de un resultado, escribo tres mías».
7. **Decidir sobre las seis páginas.** Se detiene, escribe sus explicaciones, incluye medición, y diseña una comprobación que distinga entre ella y la hipótesis desarrollada. Conserva tres páginas.
8. **Fijar revisión.** En cuatro semanas vuelve a contar sobre el diario. Si las reglas no se cumplieron, cambia la regla o el flujo de trabajo.

## Qué sostiene la evidencia y qué no

El mal uso de la automatización por confianza excesiva y su desuso por desconfianza están documentados en la investigación de factores humanos, sintetizada en el trabajo clásico de Parasuraman y Riley (1997). La descarga cognitiva es un fenómeno estudiado, con beneficios claros y posibles costos, revisado por Risko y Gilbert (2016).

Gran parte de esa literatura es anterior a los modelos de lenguaje actuales o trata tareas distintas de investigar y escribir, de modo que trasladarla exige cautela. No está establecido que un determinado porcentaje de uso de IA preserve o destruya la agencia, ni que las cuatro modalidades de esta clase sean las mejores: son un andamio para decidir. Tampoco una política personal reemplaza las normas de autoría, privacidad o evaluación que te apliquen, que varían entre instituciones y cambian con el tiempo.

## Ejercicios graduados

**Básico.** Asigna modalidad: (a) convertir 40 referencias ya verificadas a otro estilo de cita; (b) aprender a interpretar un intervalo de confianza; (c) resumir entrevistas con nombres de pacientes, sin autorización para compartirlas.

<details><summary>Solución</summary>

(a) Libre, comprobando que no cambie autores, años ni DOI. (b) Sin IA para el primer intento y luego socrática: la habilidad debe ser propia. (c) Sin IA con servicios externos; el primer filtro es el permiso sobre los datos, anterior a cualquier consideración de productividad. Borrar los nombres a mano no garantiza anonimización.

</details>

**Intermedio.** Un estudiante dice: «Conservo la agencia porque leo y apruebo todo lo que genera el asistente». Construye un contraejemplo y una prueba que él pueda hacer esta semana.

<details><summary>Solución</summary>

Contraejemplo: el asistente propone excluir los valores mayores que tres desviaciones estándar; él lee, le parece razonable y aprueba. Nunca consideró que esos valores fueran el fenómeno de interés. Aprobó sin elegir. Prueba: tomar tres decisiones aprobadas y, para cada una, escribir sin consultar dos alternativas, el motivo para descartarlas y qué evidencia lo haría cambiar. Donde no pueda, la aprobación no era agencia.

</details>

**Avanzado.** Un laboratorio de seis personas quiere una norma común de uso de IA. Una parte propone prohibirla en análisis de datos; otra, permitirla sin condiciones. Redacta una tercera opción en no más de cinco reglas e indica cómo sabrán si funciona.

<details><summary>Solución</summary>

(1) Ningún dato se envía a un servicio externo sin permiso documentado. (2) Criterios de exclusión y análisis principal se escriben por una persona antes de consultar. (3) El código generado se admite si quien lo firma puede explicarlo y pasa una comprobación con un caso de resultado conocido. (4) Todo uso en puntos de decisión se anota en el registro del proyecto. (5) Revisión a los tres meses. Indicadores: decisiones que alguien no pudo justificar en la reunión de laboratorio, errores encontrados antes y después de entregar, y tiempo dedicado. Debe acordarse de antemano qué resultado llevaría a endurecer o relajar la norma.

</details>

## Errores frecuentes

1. **Confundir aprobar con decidir.** La firma al final no recupera las alternativas que nunca se consideraron.
2. **Medir agencia en minutos sin IA.** Se puede trabajar solo en lo trivial y delegar lo decisivo.
3. **Consultar antes de tener una posición.** La primera lista ancla el espacio de opciones.
4. **Aplicar la misma modalidad a todo.** Prohibir en tareas delegables desperdicia tiempo; permitir en habilidades propias impide adquirirlas.
5. **Escribir una política que no se puede incumplir.** «Usaré la IA con criterio» no permite detectar ninguna desviación.

## Prueba de autonomía
Realiza una sesión de estudio sin IA y explica qué cambió.

## Producto evaluable
Política personal y diario de autonomía.

## Verificación
- ¿El producto cumple el objetivo «decidir cuándo, cómo y por qué usar ia»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Modalidades | Nombres sin reglas | Qué se permite y qué se conserva en cada una | Incluye señal para cambiar de modalidad |
| Puntos de decisión | No identificados | Listados para un trabajo real | Cruzados con reversibilidad |
| Alternativas propias | Parten de la lista del asistente | Generadas antes de consultar | Comparadas después con modalidad crítica |
| Política personal | Declaración de intenciones | Reglas cuyo incumplimiento se puede detectar | Revisada contra el diario |
| Límites externos | Ignorados | Privacidad y normas aplicables consideradas | Fuente y fecha de la norma comprobadas |

## Fuentes de apoyo

- Parasuraman, R. y Riley, V. (1997). *Humans and automation: use, misuse, disuse, abuse*. Human Factors, 39(2). [https://doi.org/10.1518/001872097778543886](https://doi.org/10.1518/001872097778543886) — Tipología de uso, mal uso, desuso y abuso de la automatización.
- Risko, E. F. y Gilbert, S. J. (2016). *Cognitive offloading*. Trends in Cognitive Sciences. [https://doi.org/10.1016/j.tics.2016.07.002](https://doi.org/10.1016/j.tics.2016.07.002) — Define la descarga cognitiva y revisa beneficios y costos.

## Para seguir

- [B09C01 — Auditoría de dependencia](B09C01-auditoria-de-dependencia.md): la medición que informa qué habilidades no conviene delegar.
- [B05C01 — Roles y orquestación humana](../05-agentes-e-ia/B05C01-roles-y-orquestacion-humana.md): la misma pregunta cuando hay varios agentes.
- [B14C02 — Privacidad, permisos y seguridad](../14-etica-seguridad-y-gobernanza/B14C02-privacidad-permisos-y-seguridad.md): el primer filtro del árbol de decisión.
- [Solución orientativa de esta clase](../../solutions/B09C03.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B09C02 · Retención y reconstrucción](B09C02-retencion-y-reconstruccion.md) | [Bloque 09](README.md) · [Índice](../INDEX.md) | [B10C01 · Proyecto integrador tipo magíster →](../10-trayectorias-avanzadas/B10C01-proyecto-integrador-tipo-magister.md) |
<!-- /nav -->
