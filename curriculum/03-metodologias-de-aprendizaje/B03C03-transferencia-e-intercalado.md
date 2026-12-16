<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C02 · Tutoría socrática y andamiaje](B03C02-tutoria-socratica-y-andamiaje.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B03C04 · Práctica deliberada y retroalimentación →](B03C04-practica-deliberada-y-retroalimentacion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B03C03 — Transferencia e intercalado

Bloque: Metodologías de aprendizaje · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Aplicar principios fuera del contexto inicial.

## Concepto y glosario
Transferencia significa utilizar una habilidad en una situación distinta; intercalado combina problemas que requieren elegir métodos.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura
Una analista (caso ficticio) terminó un curso de estadística con notas excelentes. Cada semana tenía un método y una hoja de ejercicios de ese método: semana 4, prueba t para muestras independientes; semana 5, prueba t pareada; semana 6, ji cuadrado.

En su primer mes de trabajo recibe una hoja con el tiempo de atención de 40 agentes antes y después de una capacitación y la pregunta «¿sirvió?». Aplica una prueba t para muestras independientes. Sabe ejecutar la pareada a la perfección; lo que nunca tuvo que hacer fue decidir que este era un caso pareado, porque en el curso el título de la semana decidía por ella. Y hay una segunda pregunta que ninguna de las dos pruebas responde: sin un grupo que no recibiera la capacitación, «sirvió» es una afirmación causal poco defendible.

Quien diseña la formación del equipo tiene que elegir entre seguir enseñando por bloques, que produce buenas notas y alumnos satisfechos, o mezclar problemas, que bajará los aciertos durante el curso y generará quejas. Esta clase da razones para decidirlo y un modo de comprobar si la mezcla produce lo que promete.

> 💡 **Ejemplo breve.** Una regla de consistencia de base de datos se adapta a control de inventario y a un registro de experimentos.

![Secuencias de nueve problemas en práctica por bloques y en práctica intercalada](../../assets/diagramas/clases/B03C03.svg)

## Conceptos clave en detalle

**Transferencia cercana.** Uso de lo aprendido en una situación parecida a la original en contexto y forma. *Definición operacional:* cambian datos o detalles superficiales y se mantiene el procedimiento. *Contraejemplo:* aplicar una idea de inventarios al diseño de un ensayo de laboratorio cambia mucho más que detalles.

**Transferencia lejana.** Uso en una situación que difiere en varias dimensiones: dominio, momento, formato o propósito. *Definición operacional:* puedes nombrar al menos dos dimensiones que cambiaron y el principio que se conservó. *Contraejemplo:* resolver el ejercicio 8 después del 7 de la misma hoja.

**Estructura profunda.** Relaciones que determinan qué método corresponde. *Definición operacional:* si la alteras, cambia la solución correcta. *Contraejemplo:* que el problema hable de pacientes o de agentes es un rasgo superficial; que sean las mismas personas medidas dos veces es estructura.

**Intercalado.** Práctica en la que se alternan problemas que requieren métodos distintos. *Definición operacional:* la persona no puede saber el método por la posición del problema en la serie. *Contraejemplo:* estudiar tres asignaturas en una misma tarde es variedad de temas; no obliga a discriminar entre métodos.

**Distractor.** Problema, o rasgo de un problema, que invita a un método equivocado. *Definición operacional:* se parece en superficie a casos de otro método y puedes decir qué error debería provocar. *Contraejemplo:* un enunciado largo con información irrelevante cualquiera puede ser engorroso sin apuntar a ninguna confusión concreta.

**Transferencia negativa.** Deterioro del desempeño por aplicar algo aprendido donde no corresponde. *Definición operacional:* quien conoce la regla A falla en B de un modo que la regla A predice. *Contraejemplo:* fallar en B por no haber visto nunca el tema es una laguna.

## Desarrollo

### Por qué no ocurre sola
En los experimentos de Gick y Holyoak (1983) sobre razonamiento analógico, haber leído un caso análogo no garantizaba usarlo para resolver un problema nuevo; comparar dos casos análogos y extraer lo que tenían en común favorecía la formación de un esquema y la transferencia. La lección de diseño: un solo ejemplo tiende a quedar pegado a su historia. Se necesitan al menos dos contextos y una pregunta explícita por lo común.

### Qué se entrena al intercalar
En la práctica por bloques se entrena ejecutar. En la intercalada se entrena además elegir. Rohrer y Taylor (2007) observaron con problemas de matemáticas que mezclar tipos de problema empeoraba el desempeño durante la práctica y lo mejoraba con claridad en una prueba posterior.

| | Por bloques | Intercalada |
|---|---|---|
| Secuencia | AAA BBB CCC | B A C A C B C B A |
| ¿Se sabe el método de antemano? | Sí | No |
| Aciertos durante la práctica | Suelen ser altos | Suelen ser menores |
| Qué deja sin entrenar | La selección | La fluidez inicial, si se introduce muy pronto |

### Cómo decir lejano con precisión
«Transferencia» abarca cosas muy distintas. Barnett y Ceci (2002) propusieron describirla por dimensiones: qué se transfiere y en qué contexto, incluidos dominio de conocimiento, contexto físico, momento, propósito y modalidad. Para diseñar un problema de prueba, decide qué dimensiones mueves y cuáles fijas, y repórtalo. «Transfirió» sin esa descripción no permite saber qué se logró.

### Un procedimiento de tres preguntas
Ante un problema desconocido, antes de calcular nada:

```mermaid
flowchart TD
    A[Problema nuevo] --> B[1. ¿Qué relaciones hay, sin nombrar el contexto?]
    B --> C[2. ¿Qué métodos candidatos encajan con ellas?]
    C --> D[3. ¿Qué rasgo descarta a cada rival?]
    D --> E{¿Queda uno?}
    E -->|Sí| F[Ejecutar y verificar supuestos]
    E -->|No| G[Falta información: preguntar]
```

### Límites
Intercalar tiene sentido entre métodos confundibles y cuando cada uno ya puede ejecutarse por separado; mezclar temas que no compiten aporta poco, y mezclar antes de entender ninguno satura. Las analogías entre dominios también pueden engañar: un principio de consistencia de bases de datos ilumina un inventario y no autoriza a suponer que un almacén físico tenga transacciones atómicas.

## Ejemplo trabajado paso a paso
Principio: **una operación que modifica dos registros relacionados debe completarse entera o no hacerse**. Materiales **ficticios**.

1. **Contexto 1.** Transferir 50 unidades monetarias de la cuenta A (300) a la B (120). Correcto: A = 250, B = 170. Suma antes y después: 420. Un fallo tras debitar deja la suma en 370.
2. **Contexto 2.** Mover 12 cajas de la bodega norte (80) a la sur (35). Correcto: 68 y 47; total 115. Aquí el cambio físico y el registro pueden separarse: hace falta un estado «en tránsito».
3. **Contexto 3.** Reasignar 6 muestras del experimento X (40) al Y (22) en un cuaderno de laboratorio. Correcto: 34 y 28; total 62, y cada muestra conserva su procedencia.
4. **Distractor 1.** Corregir una falta de ortografía en el nombre de una bodega. Invita a montar una operación compuesta y modifica un solo registro: el principio no aplica.
5. **Distractor 2.** El total de cajas no cuadra porque se rompieron 3. Invita a «restaurar la consistencia» moviendo cajas, pero lo correcto es registrar una merma: la suma debe cambiar.
6. **Intercala.** Orden de presentación: 2, D1, 1, D2, 3, sin títulos que anuncien el tema.
7. **Pide, por problema,** la decisión (¿aplica?), el método y una frase sobre el rival descartado.
8. **Puntúa con rúbrica de 3 puntos por problema:** 1 por decidir bien, 1 por ejecutar, 1 por justificar el descarte. Máximo: 15. Una persona que acierta 1, 2 y 3 con justificación y aplica el principio a ambos distractores obtiene 9 de 15, un 60 %.
9. **Lee el perfil.** Ejecuta bien y sobreaplica. Lo que necesita son más casos en que la respuesta correcta sea «aquí no»; más ejercicios de transferencia bancaria no le servirían.

## Laboratorio guiado
Crea tres problemas de contextos diferentes que compartan un principio y dos distractores.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Resuelve uno desconocido explicando por qué descartas otro método.

## Producto evaluable
Soluciones comparadas y rúbrica.

## Verificación
- ¿El producto cumple el objetivo «aplicar principios fuera del contexto inicial»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Qué sostiene la evidencia y qué no
**Se sostiene** que la transferencia espontánea a partir de un solo ejemplo es poco fiable, que comparar casos ayuda y que intercalar problemas confundibles puede mejorar el desempeño posterior, sobre todo en la selección de método.

**Está en discusión** el alcance de la transferencia lejana y su generalidad entre dominios; las respuestas dependen en parte de cómo se define «lejano».

**No se sostiene** que practicar en un dominio mejore una capacidad general de resolver problemas, ni que intercalar sea superior para cualquier material, público o momento del aprendizaje.

## Ejercicios graduados

**1. Básico.** ¿Qué par comparte estructura profunda? (a) Repartir pacientes entre médicos de guardia. (b) Calcular la edad media de los pacientes. (c) Repartir tareas de cómputo entre servidores.

<details><summary>Solución</summary>

(a) y (c): ambos asignan unidades de trabajo a recursos con capacidad limitada. (a) y (b) comparten superficie (pacientes) y requieren métodos distintos. Si emparejaste por el tema del enunciado, has reproducido el error que la clase describe.
</details>

**2. Intermedio.** Aprendiste que, para estimar una duración total, se suman las duraciones de tareas secuenciales. Escribe un distractor que provoque transferencia negativa y di qué error predices.

<details><summary>Solución</summary>

«Tres informes tardan en generarse 10, 15 y 25 minutos en tres servidores distintos que arrancan a la vez. ¿Cuándo están todos listos?». Error predicho: responder 50 minutos, por sumar. Respuesta correcta: 25, porque corren en paralelo y manda el más largo. Es un buen distractor porque conserva la superficie (duraciones, «todos») y altera la relación que decide el método.
</details>

**3. Avanzado.** Un equipo pasó de práctica por bloques a intercalada. Los aciertos en ejercicios bajaron de 88 % a 67 % y la dirección quiere revertir. ¿Qué pedirías antes de decidir?

<details><summary>Solución</summary>

La caída durante la práctica es compatible tanto con que el método funcione como con que no. Pediría: una prueba diferida común a ambas modalidades, con problemas no vistos y sin indicación del método, idealmente con asignación aleatoria a grupos; puntuación separada de selección y ejecución; y el abandono por grupo. Regla de decisión escrita antes: mantener si mejora la selección en la prueba diferida por un margen acordado; revertir o introducir bloques iniciales si falla sobre todo la ejecución. Una comparación con la cohorte del año anterior sería más débil, porque cambian personas y materiales.
</details>

## Errores frecuentes
- **Anunciar el método en el título.** Elimina la decisión que se quería entrenar.
- **Variar solo la superficie.** Diez historias con la misma estructura y sin rivales no exigen discriminar.
- **Intercalar antes de que cada método exista.** La persona falla por laguna y se interpreta como falta de transferencia.
- **Juzgar por los aciertos durante la práctica.** Favorece sistemáticamente a los bloques.
- **No incluir casos en que no aplica nada.** Se entrena la sobreaplicación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Problemas | Mismo contexto | Tres contextos con un principio | Dimensiones de variación declaradas |
| Distractores | Ruido irrelevante | Dos que apuntan a una confusión | Error predicho por escrito antes de aplicarlos |
| Soluciones | Solo resultado | Método y descarte del rival | Verifica supuestos del método elegido |
| Evaluación | Impresión | Rúbrica por decisión y ejecución | Prueba diferida con problema desconocido |

## Fuentes de apoyo
- Gick, M. L. y Holyoak, K. J. (1983). *Schema induction and analogical transfer*. Cognitive Psychology, 15(1), 1–38. [DOI](https://doi.org/10.1016/0010-0285(83)90002-6) — Sostiene el valor de comparar casos análogos; lee los experimentos con dos análogos.
- Barnett, S. M. y Ceci, S. J. (2002). *When and where do we apply what we learn? A taxonomy for far transfer*. Psychological Bulletin, 128(4), 612–637. [DOI](https://doi.org/10.1037/0033-2909.128.4.612) — Aporta las dimensiones para describir qué tan lejana es una transferencia.
- Rohrer, D. y Taylor, K. (2007). *The shuffling of mathematics problems improves learning*. Instructional Science, 35, 481–498. [DOI](https://doi.org/10.1007/s11251-007-9015-8) — Sostiene el contraste entre desempeño en la práctica y en la prueba posterior.

## Para seguir
- [B03C01 — Recuperación activa y práctica espaciada](B03C01-recuperacion-activa-y-practica-espaciada.md): cómo conservar en el tiempo lo que aquí se aprende a seleccionar.
- [B12C02 — Traducción entre disciplinas](../12-investigacion-interdisciplinaria/B12C02-traduccion-entre-disciplinas.md): transferir modelos sin forzar equivalencias.
- [B13C02 — Diseño comparativo de intervención](../13-analitica-de-aprendizaje/B13C02-diseno-comparativo-de-intervencion.md): cómo comparar bloques frente a intercalado con rigor.
- [Solución orientativa de la prueba de autonomía](../../solutions/B03C03.md). Ábrela solo después de resolver tu problema desconocido.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C02 · Tutoría socrática y andamiaje](B03C02-tutoria-socratica-y-andamiaje.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B03C04 · Práctica deliberada y retroalimentación →](B03C04-practica-deliberada-y-retroalimentacion.md) |
<!-- /nav -->
