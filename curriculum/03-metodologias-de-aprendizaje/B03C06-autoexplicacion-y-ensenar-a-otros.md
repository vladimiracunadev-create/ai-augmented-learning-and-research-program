<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C05 · Ejemplos resueltos y desvanecimiento](B03C05-ejemplos-resueltos-y-desvanecimiento.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B04C01 · Preguntas, hipótesis y operacionalización →](../04-metodologia-cientifica/B04C01-preguntas-hipotesis-y-operacionalizacion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B03C06 — Autoexplicación y enseñar a otros

Bloque: Metodologías de aprendizaje · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Usar la explicación como prueba de comprensión.

## Concepto y glosario
Autoexplicarse es generar, mientras se estudia, las razones que conectan cada paso o frase con lo que ya se sabe y con la meta. Enseñar a otros obliga a producir esa explicación para alguien que puede no entenderla y preguntar.

**En palabras sencillas:** si puedes contar por qué funciona, contestar un «¿y si…?» y poner un ejemplo que no estaba en el libro, probablemente lo entiendes. Si solo puedes repetir la frase del libro, todavía no lo sabes.

![Curva de calibración con la zona de extrapolación fuera del último estándar](../../assets/diagramas/clases/B03C06.svg)

## Caso de apertura
Un técnico de laboratorio (caso ficticio) debe capacitar el viernes a tres personas nuevas en el uso de curvas de calibración. Las hace a diario desde hace cuatro años. Reserva quince minutos para prepararse, porque «esto me lo sé».

El miércoles ensaya con una colega de administración. A los tres minutos ella pregunta: «¿Por qué no puedes medir una muestra que salga por encima del último punto de la curva?». Él contesta que el protocolo lo prohíbe. «Sí, pero ¿por qué?». No encuentra la respuesta. Sabe ejecutar el procedimiento y sabe reconocer cuándo se ejecuta mal; nunca había tenido que reconstruir por qué.

Ahora debe decidir qué hacer con la capacitación. Puede leer el protocolo en voz alta, que es seguro y formará personas que sabrán seguirlo mientras nada se salga de lo previsto. O puede preparar la explicación de verdad, que le costará varias horas y expondrá, delante de principiantes, cosas que no sabe.

## Conceptos clave en detalle

**Autoexplicación.** Generación por el propio estudiante de inferencias que justifican o conectan el material. *Definición operacional:* aparecen frases con «porque», «esto sirve para» o «si no, entonces» que no estaban en el texto. *Contraejemplo:* parafrasear el párrafo con sinónimos no añade ninguna inferencia.

**Ilusión de profundidad explicativa.** Tendencia a creer que se entiende cómo funciona algo con más detalle del que realmente se puede dar. *Definición operacional:* la comprensión autoevaluada baja después de intentar escribir la explicación causal. *Contraejemplo:* no saber una fecha no es un caso, porque ahí no se confunde familiaridad con mecanismo.

**Aprender enseñando.** Mejora de la comprensión asociada a preparar o impartir una explicación a otra persona. *Definición operacional:* se evalúa con una prueba a quien enseña, no solo a quien escucha. *Contraejemplo:* que la audiencia quede satisfecha no prueba que quien enseñó haya aprendido.

**Pregunta de sondeo.** Pregunta que distingue entre repetir y comprender. *Definición operacional:* su respuesta no figura literalmente en el material: «¿qué pasaría si…?», «¿por qué no…?». *Contraejemplo:* «¿cuál es el segundo paso?» se contesta de memoria.

**Laguna localizada.** Punto preciso en que la explicación se interrumpe. *Definición operacional:* puedes escribirla como una pregunta que sabrías buscar. *Contraejemplo:* «no entiendo estadística» no localiza nada.

**Audiencia modelo.** Persona, real o supuesta, con conocimientos definidos para la que se construye la explicación. *Definición operacional:* puedes decir qué sabe y qué no, y eso determina qué términos debes definir. *Contraejemplo:* explicar «para cualquiera» suele producir explicaciones para uno mismo.

## Desarrollo

### Qué se observó
Chi, Bassok, Lewis, Reimann y Glaser (1989) analizaron cómo estudiantes de física trabajaban con ejemplos resueltos y observaron que quienes luego resolvían mejor generaban más autoexplicaciones y detectaban con más precisión lo que no entendían. Ese diseño es correlacional. En un estudio posterior, Chi, De Leeuw, Chiu y LaVancher (1994) pidieron a estudiantes autoexplicarse al leer un texto sobre el sistema circulatorio y encontraron mayores ganancias de comprensión que en un grupo que leyó sin esa instrucción.

### Por qué funciona como prueba
Además de ser técnica de estudio, explicar es un instrumento de diagnóstico. Rozenblit y Keil (2002) documentaron que las personas sobreestiman su comprensión de cómo funcionan objetos y fenómenos y que la estimación baja al intentar explicarlos. El intento produce la información que la sensación de saber ocultaba.

### Cuatro niveles de explicación

| Nivel | Ejemplo con la curva de calibración | Prueba que supera |
|---|---|---|
| 1. Repetir | «No se miden muestras sobre el último estándar» | Recordar la regla |
| 2. Justificar | «Fuera del rango medido no sé si la respuesta sigue siendo lineal» | Contestar «¿por qué?» |
| 3. Predecir | «Si el detector satura, leeré una concentración menor que la real» | Contestar «¿qué pasaría si…?» |
| 4. Delimitar | «Diluyendo vuelvo al rango, salvo que la matriz cambie al diluir» | Contestar «¿cuándo no vale?» |

### Un protocolo de cuatro vueltas

```mermaid
flowchart TD
    A[Explicar sin material, por escrito o grabado] --> B[Marcar donde se usó un término sin definir o un salto]
    B --> C[Formular cada marca como pregunta]
    C --> D[Resolverla en la fuente]
    D --> E[Explicar de nuevo a alguien que pregunte]
    E --> F{¿Responde un ¿y si? no preparado?}
    F -->|No| C
    F -->|Sí| G[Archivar la versión y reintentar en una semana]
```

### Con IA, y límites
Un asistente puede hacer de alumno: «Eres alguien que no conoce el tema. No expliques nada. Después de cada párrafo mío, hazme una pregunta de por qué o de qué pasaría si». Lo que conviene evitar es invertir los papeles y leer su explicación impecable, que reinstala la ilusión. Tampoco sirve como juez final: puede dar por buena una explicación fluida y falsa, así que las afirmaciones se contrastan con la fuente.

El método tiene límites. Explicar puede consolidar un error si nadie lo corrige. Cuesta tiempo, y no se justifica para hechos arbitrarios. Y favorece a quien verbaliza con soltura: en destrezas manuales, la explicación debe acompañarse de ejecución observada.

## Ejemplo trabajado paso a paso
La preparación del técnico. Datos **ficticios**.

1. **Primera explicación sin material**, 6 minutos, grabada.
2. **Transcribe y cuenta.** Doce afirmaciones sobre el procedimiento. Clasifica cada una por el nivel más alto que alcanza: 9 en nivel 1, 3 en nivel 2, ninguna en 3 o 4. Un 75 % es repetición.
3. **Localiza lagunas.** Tres preguntas buscables: por qué no extrapolar; por qué se incluye un blanco; qué significa que un punto se aleje de la recta.
4. **Resuelve en la fuente**, 90 minutos, con el manual del método y una colega química.
5. **Comprueba con números.** Estándares de 0, 10 y 20 mg/L dan señales de 0,02, 0,42 y 0,82. La recta es señal = 0,02 + 0,04 × concentración. Una muestra con señal 0,62 corresponde a (0,62 − 0,02)/0,04 = 15 mg/L, dentro del rango. Una con señal 1,10 daría 27 mg/L por extrapolación, fuera del último estándar.
6. **Construye el «¿y si?».** Diluye esa muestra a la mitad y obtiene señal 0,64: (0,64 − 0,02)/0,04 = 15,5 mg/L, es decir 31 mg/L en la muestra original. La extrapolación habría informado 27: 4 mg/L menos, un 12,9 % por debajo, compatible con una respuesta que se aplana arriba. Ya puede contestar la pregunta del miércoles con un caso.
7. **Segunda explicación**, ante la colega, que hace cinco preguntas no preparadas. Contesta cuatro; la quinta la anota y la responde por escrito el jueves.
8. **Evalúa a quien escucha.** El viernes, cada persona nueva recibe una muestra con señal fuera de rango, sin aviso, y debe decir qué haría. Dos proponen diluir; la tercera extrapola. Esa es la siguiente conversación.

## Laboratorio guiado
Elige un concepto que creas dominar. Puntúa tu comprensión de 1 a 7, explícalo por escrito en 300 palabras sin consultar y vuelve a puntuarla. Marca los saltos, formula tres preguntas, resuélvelas en una fuente y explícalo a una persona que pueda preguntar durante diez minutos. Registra las dos puntuaciones, las preguntas que no pudiste contestar y una limitación.

## Autonomía y transferencia
Sin IA: explica por escrito, en menos de 250 palabras y a alguien de 14 años, por qué el promedio de sueldos de una empresa pequeña puede subir mucho sin que ningún empleado cobre más que antes. Incluye un ejemplo numérico tuyo y contesta por adelantado un «¿y si?».

## Producto evaluable
Dos versiones de una explicación, antes y después, con lagunas localizadas y registro de preguntas recibidas.

## Verificación
- ¿La explicación contiene razones que no estaban en el material?
- ¿Las lagunas están escritas como preguntas buscables?
- ¿Respondiste al menos un «¿y si?» no preparado?
- ¿Contrastaste con una fuente lo que afirmas?

## Qué sostiene la evidencia y qué no
**Se sostiene** que inducir autoexplicaciones puede mejorar la comprensión y que intentar explicar corrige a la baja la sobreestimación del propio entendimiento. Fiorella y Mayer (2013) encontraron además que enseñar efectivamente, y no solo prepararse para hacerlo, se asociaba en sus experimentos con beneficios más persistentes.

**Depende del caso** el tamaño del efecto: influyen el conocimiento previo, el tipo de material, la calidad de las preguntas y el tiempo adicional que la técnica consume.

**No se sostiene** que poder explicar implique poder ejecutar, ni la versión popular de que nadie entiende algo hasta que lo enseña.

## Ejercicios graduados

**1. Básico.** ¿Cuál es autoexplicación? (a) «Una clave primaria identifica de forma única cada fila». (b) «Cada fila se identifica unívocamente mediante la clave primaria». (c) «Si dos clientes compartieran clave, al actualizar la dirección de uno no sabría qué fila tocar; por eso debe ser única».

<details><summary>Solución</summary>

(c): añade una inferencia causal y un caso. (a) es la definición y (b) la misma definición con otro orden de palabras. La marca útil es si la frase podría contestar un «¿por qué?».
</details>

**2. Intermedio.** Estás aprendiendo qué es una copia de seguridad incremental. Escribe una pregunta de sondeo por cada nivel del 2 al 4.

<details><summary>Solución</summary>

Nivel 2: «¿Por qué ocupa menos que una completa?». Nivel 3: «Tienes completa el domingo e incrementales de lunes a jueves; se corrompe la del martes. ¿Qué puedes recuperar?». (En un esquema encadenado, hasta el lunes.) Nivel 4: «¿En qué situación preferirías no usar incrementales aunque ocupen menos?». (Cuando el tiempo de restauración es crítico, por ejemplo.) Lo importante es que la respuesta no esté literal en la definición.
</details>

**3. Avanzado.** Un curso sustituyó el examen por «graba un video explicando el tema». Las notas subieron y el desempeño en el proyecto posterior no. Diagnostica y rediseña.

<details><summary>Solución</summary>

Un video preparado, con guion y posible ayuda de IA, puede alcanzar gran calidad en nivel 1 y 2 sin exigir predicción ni delimitación, y la rúbrica quizá premió la fluidez. Rediseño: explicación de cinco minutos seguida de tres preguntas en vivo extraídas al azar de un banco de niveles 3 y 4, con rúbrica que puntúe las respuestas. Añadir una tarea de ejecución, porque explicar no garantiza hacer. Comprobación: ver si la puntuación nueva predice el desempeño en el proyecto mejor que la anterior.
</details>

## Errores frecuentes
- **Parafrasear y llamarlo explicar.** Cambian las palabras y no aparece ninguna razón.
- **Explicar con el material abierto.** Se oculta dónde estaban las lagunas.
- **Pedir a la IA la explicación.** El trabajo que produce el aprendizaje lo hace otro.
- **Premiar la fluidez.** La soltura verbal y la corrección son independientes.
- **No verificar.** Una explicación coherente de algo falso queda mejor grabada que antes.
- **Dar por cerrado sin ejecución.** En tareas prácticas hace falta ver hacer.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Explicación inicial | Copia del material | Propia y sin consulta | Clasifica sus frases por nivel |
| Lagunas | «No entendí bien» | Tres preguntas buscables | Resueltas y citadas en la fuente |
| Respuesta a preguntas | Solo lo preparado | Contesta un «¿y si?» | Delimita cuándo no vale |
| Verificación | Ninguna | Contrasta con una fuente | Comprueba también a quien escuchó |

## Fuentes de apoyo
- Chi, M. T. H., Bassok, M., Lewis, M. W., Reimann, P. y Glaser, R. (1989). *Self-explanations: How students study and use examples in learning to solve problems*. Cognitive Science, 13(2), 145–182. [DOI](https://doi.org/10.1207/s15516709cog1302_1) — Observación de base, de diseño correlacional; lee el análisis de protocolos.
- Chi, M. T. H., De Leeuw, N., Chiu, M.-H. y LaVancher, C. (1994). *Eliciting self-explanations improves understanding*. Cognitive Science, 18(3), 439–477. [DOI](https://doi.org/10.1207/s15516709cog1803_3) — Intervención que induce la autoexplicación; lee diseño y resultados.
- Rozenblit, L. y Keil, F. (2002). *The misunderstood limits of folk science: An illusion of explanatory depth*. Cognitive Science, 26(5), 521–562. [DOI](https://doi.org/10.1207/s15516709cog2605_1) — Sostiene por qué explicar sirve como diagnóstico.
- Fiorella, L. y Mayer, R. E. (2013). *The relative benefits of learning by teaching and teaching expectancy*. Contemporary Educational Psychology, 38(4), 281–288. [DOI](https://doi.org/10.1016/j.cedpsych.2013.06.001) — Separa prepararse para enseñar de enseñar.

## Para seguir
- [B03C05 — Ejemplos resueltos y desvanecimiento](B03C05-ejemplos-resueltos-y-desvanecimiento.md): el material sobre el que más rinde autoexplicarse.
- [B01C02 — Metacognición y objetivos](../01-fundamentos-y-cognicion/B01C02-metacognicion-y-objetivos.md): calibrar la confianza que aquí se corrige.
- [B08C02 — Defensa oral y revisión](../08-evaluacion/B08C02-defensa-oral-y-revision.md): la explicación como evaluación formal.
- [Solución orientativa de la pregunta de autonomía](../../solutions/B03C06.md). Ábrela solo después de escribir tu explicación.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C05 · Ejemplos resueltos y desvanecimiento](B03C05-ejemplos-resueltos-y-desvanecimiento.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B04C01 · Preguntas, hipótesis y operacionalización →](../04-metodologia-cientifica/B04C01-preguntas-hipotesis-y-operacionalizacion.md) |
<!-- /nav -->
