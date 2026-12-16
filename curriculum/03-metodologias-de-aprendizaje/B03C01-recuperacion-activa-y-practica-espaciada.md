<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B02C03 · Evidencia y niveles avanzados](../02-marco-de-competencias/B02C03-evidencia-y-niveles-avanzados.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B03C02 · Tutoría socrática y andamiaje →](B03C02-tutoria-socratica-y-andamiaje.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B03C01 — Recuperación activa y práctica espaciada

Bloque: Metodologías de aprendizaje · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Diseñar pruebas de retención.

## Concepto y glosario
Recuperar una idea de memoria permite comprobar dominio; espaciar repeticiones evita confundir familiaridad con recuerdo.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura
Una estudiante de administración de bases de datos (caso ficticio) prepara una certificación interna que será dentro de seis semanas. Su método es subrayar el manual y releer lo subrayado cada domingo. Al cuarto domingo, todo le suena conocido: tercera forma normal, dependencia transitiva, clave candidata.

Un compañero le pone delante una tabla de pedidos que no ha visto y le pide: «Llévala a tercera forma normal». Tarda quince minutos y deja una dependencia transitiva intacta. Podía reconocer la definición y no podía producir su aplicación.

Le quedan catorce días y unas diez horas. La decisión difícil es cómo gastarlas. Releer es agradable y le da sensación de avance. Ponerse a prueba es desagradable, le mostrará fallos y le parecerá más lento. Además debe decidir cuándo repasar cada cosa: si todo en una sesión larga la víspera, o repartido, sabiendo que repartido llegará a algunas sesiones habiendo olvidado parte. Esta clase trata de cómo diseñar pruebas que informen sobre retención y de cómo colocarlas en el calendario.

> 💡 **Ejemplo breve.** Alterna preguntas sobre normalización a intervalos crecientes y registra aciertos sin consulta.

![Evolución de aciertos en ítems practicados y resultado con ítems nuevos el día 14](../../assets/diagramas/clases/B03C01.svg)

## Conceptos clave en detalle

**Recuperación activa.** Producir una respuesta desde la memoria, sin el material a la vista. *Definición operacional:* la respuesta queda escrita o dicha antes de abrir la fuente. *Contraejemplo:* leer una tarjeta por ambos lados y asentir no es recuperación.

**Efecto de la prueba.** Mejora de la retención posterior atribuible a haber intentado recuperar, frente a volver a estudiar. *Definición operacional:* se observa en una evaluación diferida comparando condiciones con tiempo de estudio similar. *Contraejemplo:* obtener mejor nota en la misma sesión en que se releyó no lo demuestra ni lo contradice, porque no hay demora.

**Práctica espaciada.** Distribución de los encuentros con un contenido a lo largo del tiempo. *Definición operacional:* entre dos sesiones sobre el mismo objetivo median días u otro intervalo deliberado. *Contraejemplo:* seis horas seguidas divididas en doce tandas con café intermedio siguen siendo práctica masiva.

**Intervalo de retención.** Tiempo entre el último repaso y el momento en que necesitas recordar. *Definición operacional:* se cuenta en días hasta la prueba o el uso real. *Contraejemplo:* el intervalo entre repasos es otra cantidad; confundir ambos lleva a calendarios mal diseñados.

**Ítem alternativo.** Pregunta nueva que exige el mismo conocimiento que otra ya practicada. *Definición operacional:* no se puede responder recordando el texto de la anterior. *Contraejemplo:* la misma pregunta con las opciones reordenadas no es alternativa.

**Retroalimentación correctiva.** Información sobre la respuesta correcta y su razón, entregada después del intento. *Definición operacional:* permite a la persona localizar en qué paso se desvió. *Contraejemplo:* «6/10» informa del resultado y no corrige nada.

## Desarrollo

### Por qué intentar antes de ver
Roediger y Karpicke (2006) compararon estudiar textos de nuevo con hacer pruebas de recuerdo sobre ellos. A los cinco minutos, volver a estudiar rendía más; en pruebas a los dos días y a la semana, la ventaja fue de quienes se habían puesto a prueba. El patrón tiene una consecuencia práctica incómoda: la técnica que mejor se siente hoy puede no ser la que más conserva la semana próxima, así que no se puede elegir método por la sensación que deja.

### Cuánto espaciar
No hay un intervalo mágico. Cepeda y colaboradores (2008) encontraron que el espaciamiento que maximiza el recuerdo depende de cuánto tiempo después se evalúa: a mayor intervalo de retención, mayor es el intervalo entre sesiones que conviene, aunque represente una fracción menor de él. Para una prueba en dos semanas tiene sentido repasar cada pocos días; para algo que debe durar un año, separar semanas.

### Qué preguntar
La calidad del ítem decide qué se entrena.

| Nivel | Ítem sobre normalización | Qué detecta | Riesgo |
|---|---|---|---|
| Reconocer | «¿Cuál de estas es la definición de 3FN?» | Familiaridad | Se acierta por descarte |
| Recordar | «Define dependencia transitiva» | Acceso a la definición | Se puede recitar sin usar |
| Aplicar | «Normaliza esta tabla nueva» | Uso | Lento de corregir |
| Decidir | «¿Desnormalizarías aquí? ¿A qué costo?» | Juicio | Requiere rúbrica |

Un banco sano tiene pocos ítems de la primera fila y bastantes de la tercera.

### El ciclo completo

```mermaid
flowchart LR
    A[Estudio inicial breve] --> B[Intento sin material]
    B --> C[Corrección con razón]
    C --> D{¿Acierto?}
    D -->|No| E[Reintento en 1 o 2 días]
    D -->|Sí| F[Ítem alternativo tras un intervalo mayor]
    E --> B
    F --> B
```

### Límites
La recuperación presupone algo que recuperar: ante un tema nunca visto conviene empezar por explicación y ejemplos resueltos ([B03C05](B03C05-ejemplos-resueltos-y-desvanecimiento.md)). Las tarjetas funcionan mal para conocimiento que consiste en ejecutar procedimientos largos; ahí el ítem debe ser el procedimiento. Y si un asistente de IA genera tu banco, revisa cada respuesta modelo: memorizar con eficacia un error es peor que no estudiarlo.

## Ejemplo trabajado paso a paso
La estudiante, con certificación el día 15 y unas 10 horas. Datos **ficticios**.

1. **Define objetivos.** Cuatro: 1FN, 2FN, 3FN y cuándo desnormalizar.
2. **Construye el banco.** 6 ítems por objetivo: 24 ítems. Aparta 2 de cada objetivo (8 ítems) que no verá hasta la evaluación final de ensayo. Quedan 16 para practicar.
3. **Toma línea base, día 1.** Responde los 16 sin material: 5 aciertos, 31,25 %.
4. **Programa.** Sesiones los días 1, 3, 6, 10 y 14: intervalos de 2, 3, 4 y 4 días. Cinco sesiones de 1 h 45 min suman 8 h 45 min; quedan 75 min para construir y corregir.
5. **Aplica la regla por ítem.** Un fallo vuelve en la sesión siguiente. Un ítem con dos aciertos seguidos en sesiones distintas sale de la rotación hasta el día 14.
6. **Registra.**

| Día | Aciertos sobre 16 | Porcentaje |
|---|---|---|
| 1 | 5 | 31,25 % |
| 3 | 9 | 56,25 % |
| 6 | 11 | 68,75 % |
| 10 | 14 | 87,5 % |

7. **No confundas la curva con el resultado.** Ese 87,5 % es sobre ítems repetidos. El día 14 responde los 8 apartados: acierta 5, un 62,5 %.
8. **Lee la diferencia.** Los 25 puntos entre ítems practicados y alternativos sugieren que parte de la mejora era memoria de los ítems. Los tres fallos son de 3FN con tablas nuevas.
9. **Actúa.** La última sesión se dedica a normalizar tres tablas que no ha visto, y la conclusión que anota es acotada: domina 1FN y 2FN en ítems nuevos; 3FN aún no.

## Laboratorio guiado
Crea tarjetas con respuestas justificadas y agenda pruebas a 7 y 30 días.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Haz una prueba de recuperación con ítems alternativos.

## Producto evaluable
Registro de recuperación y calendario.

## Verificación
- ¿El producto cumple el objetivo «diseñar pruebas de retención»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Qué sostiene la evidencia y qué no
**Se sostiene con amplitud** que la práctica de recuperación y la práctica distribuida mejoran la retención en muchos materiales y poblaciones; la revisión de Dunlosky et al. (2013) calificó ambas como técnicas de utilidad alta.

**Depende del caso** el calendario concreto, y es menos uniforme la evidencia sobre transferencia a tareas muy distintas de las practicadas.

**No se sostiene** que los días 7 y 30 del laboratorio, o los del ejemplo, sean intervalos óptimos. Son puntos de medición razonables que debes ajustar a tu plazo real.

## Ejercicios graduados

**1. Básico.** Convierte en ítem de aplicación: «Un índice acelera las lecturas y puede encarecer las escrituras».

<details><summary>Solución</summary>

«Una tabla de eventos recibe 5.000 inserciones por minuto y se consulta una vez al día para un informe. Te proponen añadirle seis índices. ¿Qué respondes y qué medirías antes?». Respuesta modelo: cada índice añade trabajo a cada inserción a cambio de acelerar una consulta infrecuente; mediría latencia de inserción y duración del informe con y sin ellos. El ítem exige usar la idea, no repetirla.
</details>

**2. Intermedio.** Tienes un examen dentro de 21 días, cuatro sesiones posibles y la primera es hoy (día 0). Propón un calendario y justifica dónde pondrías una prueba con ítems alternativos.

<details><summary>Solución</summary>

Una propuesta: días 0, 6, 12 y 18, con intervalos de 6 días y 3 días de margen antes del examen. La prueba con ítems alternativos va al comienzo de la sesión del día 18: mide retención tras un intervalo, sobre material no memorizado, y deja tiempo para corregir. Ponerla el día 20 informaría tarde; hacerla al final del día 18, después de repasar, mediría memoria reciente. Otros calendarios son defendibles si explicitan la relación con el plazo.
</details>

**3. Avanzado.** Grupo A repasa con tarjetas y obtiene 92 % en esas tarjetas a los 30 días. Grupo B resuelve problemas variados y obtiene 71 % en sus problemas. Alguien concluye que las tarjetas son mejores. Rediseña la comparación.

<details><summary>Solución</summary>

Cada grupo fue evaluado con su propio material, de dificultad distinta: los porcentajes no son comparables. Rediseño: asignar al azar a condición, igualar tiempo total, y evaluar a ambos en el mismo día con la misma prueba, compuesta por ítems que ninguno vio y que incluya recuerdo de definiciones y aplicación. Reportar ambos componentes por separado, porque es plausible que cada método gane en uno. Fijar antes de empezar cuál es el resultado principal.
</details>

## Errores frecuentes
- **Evaluar con los ítems de práctica.** Infla el dominio porque mezcla conocimiento con memoria de la pregunta.
- **Mirar la respuesta «para confirmar» antes de terminar.** Convierte la recuperación en reconocimiento.
- **Abandonar porque se siente peor.** El esfuerzo y los fallos son parte del procedimiento y no indican que no funcione.
- **Fallar sin corregir.** Sin retroalimentación, el error puede consolidarse.
- **Aplazar la primera prueba hasta dominar.** Se pierde la línea base y el efecto de intentar.
- **Acumular tarjetas sin podar.** El banco crece hasta que el repaso diario es inviable.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Ítems | Reconocimiento | Recuerdo y aplicación justificados | Incluye decisión y versiones alternativas |
| Calendario | Sesión única | Sesiones espaciadas con fechas | Intervalos justificados por el plazo de uso |
| Registro | «Repasé» | Aciertos sin consulta por sesión | Separa ítems practicados de ítems nuevos |
| Interpretación | Toma la curva como dominio | Usa prueba diferida | Acota la conclusión por objetivo |

## Fuentes de apoyo
- Roediger, H. L. y Karpicke, J. D. (2006). *Test-enhanced learning*. Psychological Science, 17(3), 249–255. [DOI](https://doi.org/10.1111/j.1467-9280.2006.01693.x) — Sostiene el efecto de la prueba y su dependencia de la demora; lee los dos experimentos.
- Cepeda, N. J., Vul, E., Rohrer, D., Wixted, J. T. y Pashler, H. (2008). *Spacing effects in learning*. Psychological Science, 19(11), 1095–1102. [DOI](https://doi.org/10.1111/j.1467-9280.2008.02209.x) — Sostiene que el intervalo óptimo depende del plazo de retención.
- Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J. y Willingham, D. T. (2013). *Improving students' learning with effective learning techniques*. Psychological Science in the Public Interest, 14(1), 4–58. [DOI](https://doi.org/10.1177/1529100612453266) — Revisión comparada de técnicas; lee las secciones de pruebas y de práctica distribuida.

## Para seguir
- [B03C03 — Transferencia e intercalado](B03C03-transferencia-e-intercalado.md): qué hacer cuando recuerdas el método y no sabes cuándo usarlo.
- [B01C02 — Metacognición y objetivos](../01-fundamentos-y-cognicion/B01C02-metacognicion-y-objetivos.md): por qué la sensación de dominio es mala guía.
- [B09C02 — Retención y reconstrucción](../09-independencia-cognitiva/B09C02-retencion-y-reconstruccion.md): aprendizaje durable cuando se estudió con IA.
- [Solución orientativa de la prueba de autonomía](../../solutions/B03C01.md). Ábrela solo después de hacer tu prueba.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B02C03 · Evidencia y niveles avanzados](../02-marco-de-competencias/B02C03-evidencia-y-niveles-avanzados.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B03C02 · Tutoría socrática y andamiaje →](B03C02-tutoria-socratica-y-andamiaje.md) |
<!-- /nav -->
