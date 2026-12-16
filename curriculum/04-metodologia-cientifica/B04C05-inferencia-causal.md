<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C04 · Validez y amenazas a la inferencia](B04C04-validez-y-amenazas-a-la-inferencia.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C06 · Métodos cualitativos y mixtos →](B04C06-metodos-cualitativos-y-mixtos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B04C05 — Inferencia causal

Bloque: Metodología científica · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Distinguir asociación, confusión y efecto.

## Concepto y glosario
Dos variables están asociadas si conocer una cambia lo que esperas de la otra. Una variable tiene efecto causal sobre otra si intervenir para cambiar la primera cambiaría la segunda. Hay confusión cuando la asociación incluye una parte producida por una causa común.

**En palabras sencillas:** «la gente con paraguas se moja más que la gente sin paraguas» puede ser cierto, porque sale con paraguas cuando llueve. Quitarle el paraguas no la secaría.

![Diagramas de confusión, mediación y colisión con la consecuencia de ajustar por la tercera variable](../../assets/diagramas/clases/B04C05.svg)

## Caso de apertura

Un programa de becas de investigación admite a quienes suman puntuación alta entre expediente académico y propuesta escrita. Tras varios años, la coordinadora analiza a sus becarios y encuentra algo llamativo: entre ellos, mejores expedientes se asocian con peores propuestas. Un miembro del comité propone la explicación inmediata —quien se dedica a sacar notas descuida la creatividad— y sugiere bajar el peso del expediente.

Antes de cambiar la política, ella se hace una pregunta: ¿existiría esa relación negativa entre todas las personas que postularon, incluidas las rechazadas? Si el patrón fue fabricado por la propia regla de admisión, la reforma intervendría sobre un espejismo.

La decisión es difícil porque el dato es real y la historia es verosímil. Nada en la tabla de becarios permite distinguir una explicación de la otra. Hace falta razonar sobre cómo se generaron los datos, incluido el paso por el que algunas personas llegaron a estar en la tabla.

## Conceptos clave en detalle

**Efecto causal.** Diferencia entre el resultado que se obtendría con la intervención y el que se obtendría sin ella, para la misma unidad o población. *Definición operacional:* puedes describir la intervención hipotética con suficiente precisión para imaginar aplicarla. *Contraejemplo:* «el efecto de ser inteligente» no especifica qué se cambiaría.

**Contrafactual.** El resultado bajo la condición que no ocurrió. *Definición operacional:* para cada persona se observa a lo sumo uno de sus resultados potenciales; el otro se infiere por diseño o por supuestos. *Contraejemplo:* comparar a la misma persona antes y después no observa el contrafactual, porque también cambió el momento.

**Confusor.** Causa común de la exposición y del resultado. *Definición operacional:* en un diagrama causal tiene flechas, directas o a través de otras variables, hacia ambas. *Contraejemplo:* una variable que solo predice el resultado puede mejorar la precisión, pero no confunde por sí misma.

**Mediador.** Variable situada en el camino por el que la causa produce el efecto. *Definición operacional:* la exposición la modifica y ella modifica el resultado. *Contraejemplo:* el nivel previo a la intervención no puede mediar su efecto, porque es anterior.

**Colisionador.** Variable que es efecto común de otras dos. *Definición operacional:* dos flechas llegan a ella; condicionar en ella o seleccionar por ella puede crear una asociación entre sus causas. *Contraejemplo:* una causa común es la estructura inversa: ahí condicionar ayuda.

**Supuesto de identificación.** Condición que debe cumplirse para que una cantidad calculable con los datos iguale al efecto de interés. *Definición operacional:* está escrito, y puedes decir qué situación lo violaría. *Contraejemplo:* «controlamos por varias variables» describe una operación sin enunciar qué se está suponiendo.

## Desarrollo

### Tres preguntas que no son la misma

Hernán, Hsu y Healy (2019) distinguen tres tareas del análisis de datos: descripción, predicción e inferencia causal. «¿Cuántos estudiantes que usan IA aprueban?» es descripción. «¿Quién va a suspender?» es predicción y puede apoyarse en cualquier variable asociada, incluido el color de la mochila si sirviera. «¿Aprobarían más si les diéramos acceso a IA?» es causal y exige conocimiento sobre cómo se generan los datos. Un modelo predictivo excelente puede ser inútil o dañino para decidir intervenciones.

### Tres estructuras básicas

```mermaid
flowchart LR
    subgraph Confusion
    Z1[Nivel previo] --> X1[Usa tutor]
    Z1 --> Y1[Aprueba]
    end
    subgraph Mediacion
    X2[Usa tutor] --> M2[Horas de practica] --> Y2[Aprueba]
    end
    subgraph Colision
    X3[Expediente] --> C3[Admision]
    Y3[Propuesta] --> C3
    end
```

La regla de decisión cambia por completo entre ellas. Ante confusión, ajustar por la causa común elimina asociación espuria. Ante mediación, ajustar por el mediador elimina parte del efecto total que se quería estimar. Ante colisión, ajustar o seleccionar por el colisionador *introduce* asociación donde no la había. Por eso «controlar por todo» no es una estrategia segura: el diagrama se dibuja antes de elegir las variables.

### El caso de las becas en doce líneas

El programa genera 20.000 postulantes cuyo expediente y propuesta son independientes por construcción, y admite a quienes suman más de 1,5.

```python
import random, statistics as st
rng = random.Random(5)
gente = [(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(20000)]
admitidos = [g for g in gente if sum(g) > 1.5]
for nombre, datos in (("todos", gente), ("admitidos", admitidos)):
    x, y = zip(*datos)
    print(nombre, len(datos), round(st.correlation(x, y), 2))
```

Imprime `todos 20000 -0.02` y `admitidos 2819 -0.72`. Entre todos no hay relación; entre los admitidos aparece una correlación negativa fuerte. El mecanismo: para entrar con un expediente flojo hace falta una propuesta excelente, y al revés. La explicación del comité no era necesaria.

### De dónde sale la identificación

| Estrategia | Idea | Supuesto crítico |
|---|---|---|
| Aleatorización | El azar corta las flechas hacia la exposición | Que se respete la asignación y no haya abandono diferencial |
| Ajuste por confusores | Comparar dentro de niveles de las causas comunes | Que estén medidas todas las relevantes |
| Diferencias en diferencias | Comparar cambios entre grupos | Que sin intervención habrían evolucionado en paralelo |
| Regresión discontinua | Comparar a ambos lados de un umbral de asignación | Que nadie manipule su posición cerca del umbral |
| Variable instrumental | Usar algo que mueve la exposición | Que afecte al resultado solo a través de ella, sin causas comunes con él |

Ninguna fila es gratis. El marco de resultados potenciales (Rubin, 1974) y el de modelos causales gráficos (Pearl, 2009) ofrecen lenguajes para escribir esos supuestos; el trabajo sustantivo sigue siendo argumentar que se cumplen.

## Ejemplo trabajado paso a paso

Diferencias en diferencias con datos **ficticios**. Una sede introduce tutoría en 2026 y otra no.

1. **Datos.** Aprobación en la sede A (con tutoría): 58 % en 2025 y 70 % en 2026. Sede B (sin ella): 64 % en 2025 y 71 % en 2026.
2. **Comparación ingenua en el tiempo.** A mejora 12 puntos. Atribuirlo todo a la tutoría ignora lo que cambió para todos.
3. **Comparación ingenua entre sedes.** En 2026, A tiene 1 punto menos que B. Concluir que la tutoría perjudica ignora que A partía 6 puntos por debajo.
4. **Cambio en B.** 71 − 64 = 7 puntos.
5. **Contrafactual bajo tendencias paralelas.** Sin tutoría, A habría llegado a 58 + 7 = 65 %.
6. **Estimación.** 70 − 65 = 5 puntos; de forma equivalente, 12 − 7 = 5.
7. **Atacar el supuesto.** Se miran años anteriores: en 2024, A tenía 50 % y B 62 %. Entre 2024 y 2025, A subió 8 puntos y B solo 2. Las tendencias previas *no* eran paralelas: A ya venía acercándose.
8. **Conclusión.** El estimador da 5 puntos, pero su supuesto es poco creíble con estos datos; si A hubiera seguido subiendo 8 puntos por sí sola habría llegado a 66 %, y con su tendencia propia el margen atribuible cambia. Se reporta la asociación y se propone acceso escalonado con orden sorteado.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que la asociación no identifica por sí sola un efecto y que seleccionar por un efecto común puede crear correlaciones. Ambas cosas se demuestran y se simulan.

**Sostiene con firmeza** que la inferencia causal requiere supuestos externos a los datos observados (Pearl, 2009; Hernán, Hsu y Healy, 2019).

**Es materia de debate caso por caso** si un supuesto concreto, como tendencias paralelas o ausencia de confusores no medidos, es defendible. Personas competentes pueden discrepar ante el mismo estudio.

**No sostiene** que solo los experimentos aleatorizados produzcan conocimiento causal, ni que un diagrama bien dibujado valide una conclusión. El diagrama hace explícitos los supuestos; no los prueba.

## Laboratorio guiado
Elige una afirmación causal sobre aprendizaje con IA que hayas leído o hecho.

1. Reescríbela como intervención: quién cambiaría qué, para quién, durante cuánto tiempo.
2. Dibuja en papel un diagrama con la exposición, el resultado y al menos cuatro variables más.
3. Etiqueta cada una como confusor, mediador, colisionador u otra, y decide por cuáles ajustarías.
4. Ejecuta el código de becas con umbrales 0, 1,5 y 2,5 y registra cómo cambia la correlación entre admitidos.
5. Si consultas a una IA, pídele un confusor que falte en tu diagrama y evalúa tú si realmente apunta a ambas variables.

## Autonomía y transferencia
Sin IA: en un hospital, los pacientes atendidos por el equipo más experimentado mueren más que los del resto. Dibuja dos diagramas causales distintos compatibles con ese dato y di qué información adicional te permitiría elegir entre ellos.

## Producto evaluable
Nota causal de dos páginas: intervención definida, diagrama, estrategia de identificación, supuesto crítico, una comprobación de ese supuesto y la frase final que la evidencia autoriza.

## Verificación
- ¿La pregunta es descriptiva, predictiva o causal, y el texto lo respeta?
- ¿Cada variable de ajuste tiene una justificación en el diagrama?
- ¿El supuesto crítico está escrito junto con lo que lo violaría?
- ¿Se consideró cómo llegaron las unidades a estar en los datos?

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica la tercera variable: (a) la motivación, en la relación entre asistir a tutorías voluntarias y aprobar; (b) el número de problemas practicados, en la relación entre recibir un banco de ejercicios y aprobar; (c) «haber terminado el curso», en la relación entre horas de trabajo remunerado y talento, si solo observas a quienes terminaron y ambas cosas influyen en terminar.

<details><summary>Solución</summary>

(a) Confusor: influye en asistir y en aprobar. (b) Mediador: el banco aumenta la práctica y la práctica influye en aprobar; ajustar por ella borraría parte del efecto. (c) Colisionador: restringir a quienes terminaron puede inducir asociación entre trabajo remunerado y talento.

</details>

**Ejercicio 2 (intermedio).** Grupo con intervención: 40 antes, 57 después. Grupo sin ella: 50 antes, 59 después. Calcula el estimador de diferencias en diferencias y enuncia el supuesto. ¿Qué resultado obtendrías si el grupo con intervención hubiera crecido 14 puntos por su cuenta?

<details><summary>Solución</summary>

Cambios: 17 y 9; el estimador es 8 puntos. Supuesto: sin intervención, el primer grupo habría subido los mismos 9 puntos, hasta 49. Si en realidad hubiera subido 14 por su cuenta, el contrafactual sería 54 y el efecto, 57 − 54 = 3 puntos. El estimador habría atribuido 5 puntos de tendencia propia a la intervención.

</details>

**Ejercicio 3 (avanzado).** Una universidad da tutoría obligatoria a quien obtiene menos de 50 en el diagnóstico. Diseña un análisis de regresión discontinua en prosa: qué comparas, qué supones, dos comprobaciones y a quién se aplica la conclusión.

<details><summary>Solución</summary>

Se compara el resultado posterior de quienes puntuaron justo por debajo de 50 con el de quienes puntuaron justo por encima. Supuesto: cerca del umbral, todo lo demás relevante varía de forma continua y nadie controla con precisión de qué lado cae. Comprobaciones: que no haya una acumulación sospechosa de puntuaciones en 50 (señal de calificadores que «empujan») y que las características previas no salten en el umbral. También conviene probar la sensibilidad al ancho de la ventana. La conclusión es local: vale para estudiantes con nivel próximo a 50, no para quien sacó 15 ni para quien sacó 90.

</details>

## Errores frecuentes

- **Controlar por todo lo disponible.** Ajustar por mediadores resta efecto y ajustar por colisionadores añade sesgo.
- **Leer coeficientes de un modelo predictivo como efectos.** El modelo optimiza acierto; no se le pidió identificar qué pasaría al intervenir.
- **Ignorar la selección de la muestra.** Si solo ves admitidos, supervivientes o usuarios activos, ya condicionaste en algo.
- **Citar el método en lugar del supuesto.** «Usamos diferencias en diferencias» no informa de si las tendencias eran paralelas.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Pregunta causal | Mezcla predicción y causa | Intervención definida | Delimita población y periodo del efecto |
| Diagrama | Ausente | Confusores y mediadores distinguidos | Incluye el proceso de selección |
| Ajuste | «Por todo» | Justificado con el diagrama | Muestra qué cambia con un ajuste erróneo |
| Supuestos | Implícitos | Supuesto crítico escrito | Comprobación empírica parcial ejecutada |
| Conclusión | Causal sin base | Proporcional | Propone el diseño que cerraría la duda |

## Fuentes de apoyo

- Hernán, M. A., Hsu, J. y Healy, B. (2019). *A Second Chance to Get Causal Inference Right: A Classification of Data Science Tasks*. CHANCE. [DOI](https://doi.org/10.1080/09332480.2019.1579578) — Sostiene la distinción entre describir, predecir e inferir causas; se lee entero.
- Rubin, D. B. (1974). *Estimating causal effects of treatments in randomized and nonrandomized studies*. Journal of Educational Psychology. [DOI](https://doi.org/10.1037/h0037350) — Respalda la definición por resultados potenciales; lee la definición de efecto y la discusión sobre aleatorización.
- Pearl, J. (2009). *Causal inference in statistics: An overview*. Statistics Surveys. [DOI](https://doi.org/10.1214/09-SS057) — Respalda el uso de diagramas y supuestos explícitos; lee las primeras secciones sobre asociación frente a causalidad.

## Para seguir

- Antes: [B04C04 · Validez y amenazas a la inferencia](B04C04-validez-y-amenazas-a-la-inferencia.md) y [B04C03 · Diseño y análisis](B04C03-diseno-y-analisis-de-investigacion.md).
- Después: [B04C07 · Muestreo y potencia](B04C07-muestreo-y-potencia.md) y [B07C03 · Simulación y experimentos controlados](../07-laboratorios/B07C03-simulacion-y-experimentos-controlados.md).
- Solución orientativa: [B04C05](../../solutions/B04C05.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C04 · Validez y amenazas a la inferencia](B04C04-validez-y-amenazas-a-la-inferencia.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C06 · Métodos cualitativos y mixtos →](B04C06-metodos-cualitativos-y-mixtos.md) |
<!-- /nav -->
