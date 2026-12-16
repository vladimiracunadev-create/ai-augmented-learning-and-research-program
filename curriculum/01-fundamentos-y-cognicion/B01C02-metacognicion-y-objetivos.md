<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B01C01 · Epistemología y conocimiento](B01C01-epistemologia-y-conocimiento.md) | [Bloque 01](README.md) · [Índice](../INDEX.md) | [B01C03 · Pensamiento crítico y creatividad →](B01C03-pensamiento-critico-y-creatividad.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B01C02 — Metacognición y objetivos

Bloque: Fundamentos y cognición · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Diagnosticar qué sabes y qué ignoras.

## Concepto y glosario
La metacognición es planificar, vigilar y adaptar el propio aprendizaje; la confianza subjetiva no equivale a dominio.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura
Faltan diez días para que una analista (caso ficticio) entregue un informe que exige escribir consultas SQL con funciones de ventana. Dispone de seis horas de estudio. Ha leído la documentación dos veces, ha seguido un tutorial y ha conversado con un asistente de IA que le resolvió cada duda al instante. Si le preguntas cuánto domina el tema, responde «un 85 %».

Esa noche cierra todo e intenta escribir, en una hoja, la consulta que devuelve la segunda venta más reciente de cada cliente. No consigue empezar: reconoce `ROW_NUMBER` cuando lo ve, pero no recuerda qué va dentro de `OVER`, ni qué diferencia hay con `RANK` cuando hay empates.

Tiene que decidir en qué gastar las seis horas. Si se fía del 85 %, las dedicará a temas «avanzados» y llegará al informe sin poder producir lo básico. Si se fía del bloqueo de esa noche, releerá todo desde el principio y gastará horas en cosas que sí sabe. Lo que necesita es un diagnóstico por componente, obtenido de lo que puede hacer y no de lo que siente, y barato: no puede invertir cuatro de sus seis horas en averiguar qué estudiar con las otras dos.

> 💡 **Ejemplo breve.** Antes de consultar IA, intenta explicar un índice SQL y anota confianza; luego verifica con un plan de ejecución.

![Confianza declarada en ocho ítems, coloreada según acierto o fallo](../../assets/diagramas/clases/B01C02.svg)

## Conceptos clave en detalle

**Metacognición.** Conocimiento sobre los propios procesos cognitivos y regulación de esos procesos. John Flavell dio al término una formulación muy influyente en 1979, con la idea de monitoreo cognitivo. *Definición operacional:* produces por escrito un plan, una medición intermedia y un ajuste derivado de ella. *Contraejemplo:* estudiar muchas horas con gran concentración puede ocurrir sin ninguna metacognición, si nunca compruebas el resultado.

**Juicio de confianza.** Probabilidad que asignas, antes de intentarlo, a resolver correctamente una tarea definida. *Definición operacional:* un número entre 0 y 100 anotado antes de ver la respuesta. *Contraejemplo:* «creo que me fue bien», dicho después de leer la solución, ya está contaminado por ella.

**Calibración.** Correspondencia entre confianza declarada y proporción de aciertos. *Definición operacional:* entre los ítems a los que diste 80, aciertas alrededor de ocho de cada diez. *Contraejemplo:* dar 50 a todo y acertar la mitad está calibrado en promedio y no sirve para decidir qué estudiar; hace falta además discriminar.

**Resolución o discriminación.** Capacidad de tu confianza para separar lo que sabes de lo que no. *Definición operacional:* la confianza media en tus aciertos es claramente mayor que la confianza media en tus fallos. *Contraejemplo:* una persona que declara 90 en todos los ítems puede acertar mucho y tener resolución nula.

**Ilusión de fluidez.** Sensación de dominio provocada por la facilidad con que se procesa un material. *Definición operacional:* la confianza sube tras releer o ver una solución, mientras el desempeño sin apoyo no cambia. *Contraejemplo:* sentir facilidad después de resolver cinco problemas nuevos sin ayuda no es necesariamente ilusorio, porque se apoya en desempeño.

**Objetivo de desempeño.** Meta formulada como conducta comprobable bajo condiciones definidas. *Definición operacional:* contiene tarea, condiciones, criterio de acierto y fecha. *Contraejemplo:* «entender mejor SQL» no puede fallar, así que tampoco puede informarte.

## Desarrollo

### El ciclo: predecir, intentar, comparar, ajustar
La unidad mínima de trabajo metacognitivo tiene cuatro pasos y el orden importa. Si intentas antes de predecir, la predicción copia el resultado. Si consultas antes de intentar, mides la calidad del material. Si comparas sin ajustar, has producido una estadística sobre ti sin consecuencias.

```mermaid
flowchart LR
    A[Objetivo observable] --> B[Predecir con un número]
    B --> C[Intentar sin apoyo]
    C --> D[Comparar con criterio externo]
    D --> E[Clasificar el fallo]
    E --> F[Elegir una acción]
    F --> B
```

### No todos los fallos piden lo mismo
El paso de clasificar es el que convierte un puntaje en un plan.

| Tipo de fallo | Cómo se reconoce | Acción razonable |
|---|---|---|
| Laguna | No sabes por dónde empezar | Estudiar un ejemplo resuelto y luego hacer uno análogo |
| Recuperación | Lo sabías ayer, hoy no sale | Práctica de recuperación espaciada ([B03C01](../03-metodologias-de-aprendizaje/B03C01-recuperacion-activa-y-practica-espaciada.md)) |
| Selección | Conoces el método pero elegiste otro | Problemas intercalados ([B03C03](../03-metodologias-de-aprendizaje/B03C03-transferencia-e-intercalado.md)) |
| Ejecución | Método correcto, desliz al aplicarlo | Lista de comprobación y casos límite |
| Concepción errónea | Respondes mal con confianza alta | Construir un contraejemplo que haga fallar tu regla |

La última fila merece prioridad. Un fallo con confianza 20 se corregirá solo, porque ya sabes que debes estudiar. Un fallo con confianza 90 es el que llevarás al informe sin revisarlo.

### Qué cambia cuando hay una IA disponible
Un asistente acorta mucho la distancia entre no saber algo y tener la respuesta delante, y con ello elimina el momento de fricción que antes te avisaba de la laguna. Tres reglas protegen el diagnóstico: registra la confianza antes de abrir el chat; separa en el registro los ítems resueltos con y sin ayuda; y vuelve a probar, otro día y sin ayuda, todo lo que resolviste asistido.

### Límites del autodiagnóstico
Con pocos ítems, la calibración es ruidosa: con cinco preguntas, un solo acierto mueve la tasa 20 puntos. Además, tú eliges los ítems, y es fácil elegir sin querer los que sabes responder. Dos correcciones baratas: toma los ítems de una fuente ajena (ejercicios de un manual, tareas reales pasadas) y no interpretes diferencias pequeñas. El diagnóstico sirve para ordenar prioridades de estudio; no sirve para certificar competencia ante terceros.

## Ejemplo trabajado paso a paso
La analista hace un pretest de ocho ítems en 30 minutos. Los datos son **ficticios**.

1. **Define el objetivo.** «En 20 minutos y sin consulta, escribir correctamente 4 de 5 consultas con funciones de ventana sobre un esquema conocido».
2. **Predice antes de intentar** y **3. corrige después** contra la ejecución real de cada consulta:

| Ítem | Contenido | Confianza | Resultado |
|---|---|---|---|
| 1 | `GROUP BY` simple | 90 | Acierto |
| 2 | `HAVING` | 80 | Acierto |
| 3 | `ROW_NUMBER` por cliente | 90 | Fallo |
| 4 | `RANK` con empates | 80 | Fallo |
| 5 | `JOIN` externo | 70 | Acierto |
| 6 | Suma acumulada | 60 | Fallo |
| 7 | Subconsulta | 60 | Acierto |
| 8 | `LAG` | 30 | Fallo |

4. **Calcula la brecha global.** Confianza media: (90+80+90+80+70+60+60+30)/8 = 70. Aciertos: 4/8 = 50 %. Sobreconfianza: 20 puntos.
5. **Calcula la resolución.** Confianza media en aciertos (ítems 1, 2, 5, 7): 75. En fallos (3, 4, 6, 8): 65. Solo 10 puntos de separación: su sensación distingue poco entre lo que sabe y lo que no.
6. **Desagrega por componente.** SQL básico (1, 2, 5, 7): 4/4. Funciones de ventana (3, 4, 6, 8): 0/4. El «50 %» escondía dos situaciones opuestas.
7. **Clasifica.** Ítems 3 y 4: posible concepción errónea, por fallar con 90 y 80. Ítem 6: laguna parcial. Ítem 8: laguna reconocida.
8. **Asigna las 5,5 horas restantes.** 2 horas a `OVER`, partición y orden con contraejemplos de empates; 2 horas a escribir diez consultas nuevas sin ayuda; 1 hora a una reevaluación dos días después; 30 minutos de reserva. Cero horas a SQL básico.
9. **Fija la regla de decisión.** Si en la reevaluación acierta menos de 4 de 5, reduce el alcance del informe o pide revisión de una colega antes de entregarlo.

## Qué sostiene la evidencia y qué no
**Se sostiene** que los juicios sobre el propio aprendizaje pueden separarse del desempeño real y que dependen de las señales disponibles al emitirlos. Que comprobar mediante intentos sin apoyo es más informativo que preguntarse cuánto se sabe es una recomendación bien fundada.

**Es menos claro** cuánto se transfiere la calibración entre dominios. Haber aprendido a estimar bien tu dominio de SQL no autoriza a confiar en tus estimaciones de estadística bayesiana: recalibra en cada área.

**No se sostiene** que un pretest de ocho ítems mida una capacidad metacognitiva general, ni que los tipos de fallo de la tabla sean categorías naturales.

## Laboratorio guiado
Crea una lista de cinco competencias, un pretest y predicciones de éxito; contrasta resultados.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Reconstruye el tema más débil sin notas después de un intervalo.

## Producto evaluable
Registro de pronósticos, brechas y acciones.

## Verificación
- ¿El producto cumple el objetivo «diagnosticar qué sabes y qué ignoras»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**1. Básico.** Reescribe como objetivos de desempeño: (a) «aprender Git»; (b) «mejorar mi inglés técnico».

<details><summary>Solución</summary>

Una versión posible: (a) «El viernes, en 15 minutos y sin consulta, resolver un conflicto de fusión en un repositorio de práctica y explicar qué línea conservé y por qué». (b) «En dos semanas, leer el resumen de un artículo de mi área en 10 minutos y escribir en tres frases pregunta, método y resultado, con un revisor que confirme que no hay errores de fondo». Comprueba que cada uno tenga tarea, condiciones, criterio y fecha, y que sea posible fallarlo.
</details>

**2. Intermedio.** Cinco ítems (datos ficticios) con confianza y resultado: 60 acierto, 90 acierto, 90 fallo, 40 acierto, 70 fallo. Calcula confianza media, tasa de aciertos, brecha y resolución. ¿Qué harías primero?

<details><summary>Solución</summary>

Confianza media: 350/5 = 70. Aciertos: 3/5 = 60 %. Brecha: 10 puntos de sobreconfianza. Confianza media en aciertos: (60+90+40)/3 ≈ 63,3; en fallos: (90+70)/2 = 80. La resolución es negativa: se siente más segura justo donde falla. Con cinco ítems no conviene generalizar, pero sí actuar sobre el fallo con 90: revisar qué regla aplicó y buscar el caso que la rompe. Después, ampliar la muestra antes de concluir nada sobre su calibración.
</details>

**3. Avanzado.** Un estudiante muestra que su tasa de aciertos subió de 40 % a 90 % en una semana. Descubres que el postest repitió los mismos diez ítems y que entre ambos revisó las soluciones con un asistente. Diseña una comprobación de 30 minutos que distinga aprendizaje de memorización de ítems.

<details><summary>Solución</summary>

Prepara diez ítems de tres clases, intercalados: cuatro originales, cuatro isomorfos (misma estructura, otro contexto y otros datos) y dos que parezcan iguales a uno original pero requieran otro método. Pide confianza antes de cada uno y prohíbe la ayuda. Lectura: alto en originales y bajo en isomorfos sugiere memorización de ítems; alto en isomorfos y bajo en los dos últimos sugiere que aplica el procedimiento sin reconocer cuándo corresponde; alto en los tres es compatible con aprendizaje, con la cautela de que diez ítems son pocos. Escribe la regla de interpretación antes de ver los resultados.
</details>

## Errores frecuentes
- **Predecir después de mirar la solución.** La respuesta a la vista hace que parezca obvia e infla el juicio.
- **Medir solo el promedio.** Un 50 % global puede ser un 100 % en un componente y un 0 % en otro, que piden acciones opuestas.
- **Tratar todos los fallos con la misma receta.** Releer no corrige un error de selección de método.
- **Contar como propio lo resuelto con ayuda.** El registro debe permitir separar ambas columnas.
- **Diagnosticar sin regla de decisión.** Si ningún resultado posible cambiaría tu plan, el pretest fue tiempo perdido.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Objetivo | Vago | Tarea, condiciones, criterio y fecha | Incluye qué hará si no lo alcanza |
| Predicciones | Ausentes o posteriores | Numéricas y previas en todos los ítems | Previas, y con ítems de fuente ajena |
| Análisis | Solo puntaje total | Brecha global y por componente | Añade resolución y cautela por tamaño muestral |
| Clasificación de fallos | No hay | Cada fallo tiene tipo | Los fallos con confianza alta tienen contraejemplo |
| Ajuste | «Estudiar más» | Horas asignadas según brechas | Reevaluación diferida con regla de decisión |

## Fuentes de apoyo
- Flavell, J. H. (1979). *Metacognition and cognitive monitoring*. American Psychologist, 34(10), 906–911. [DOI](https://doi.org/10.1037/0003-066X.34.10.906) — Formula la idea de monitoreo cognitivo; lee la presentación del modelo.
- Koriat, A. (1997). *Monitoring one's own knowledge during study*. Journal of Experimental Psychology: General, 126(4), 349–370. [DOI](https://doi.org/10.1037/0096-3445.126.4.349) — Sostiene que los juicios de aprendizaje dependen de las señales disponibles.

## Para seguir
- [B01C01 — Epistemología y conocimiento](B01C01-epistemologia-y-conocimiento.md): la distinción entre creencia y evidencia que aquí se aplica a uno mismo.
- [B02C02 — Reconocimiento de experiencia previa](../02-marco-de-competencias/B02C02-reconocimiento-de-experiencia-previa.md): el diagnóstico convertido en ruta.
- [B09C01 — Auditoría de dependencia](../09-independencia-cognitiva/B09C01-auditoria-de-dependencia.md): medición sistemática del desempeño con y sin IA.
- [Solución orientativa de la prueba de autonomía](../../solutions/B01C02.md). Ábrela solo después de tu reconstrucción diferida.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B01C01 · Epistemología y conocimiento](B01C01-epistemologia-y-conocimiento.md) | [Bloque 01](README.md) · [Índice](../INDEX.md) | [B01C03 · Pensamiento crítico y creatividad →](B01C03-pensamiento-critico-y-creatividad.md) |
<!-- /nav -->
