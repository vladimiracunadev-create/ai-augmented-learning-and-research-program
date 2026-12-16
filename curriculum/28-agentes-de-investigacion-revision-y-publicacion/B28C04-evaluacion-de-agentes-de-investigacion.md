<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B28C03 · Seguridad y publicación supervisada](B28C03-seguridad-y-publicacion-supervisada.md) | [Bloque 28](README.md) · [Índice](../INDEX.md) | [B29C01 · Autoría y roles de contribución →](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C01-autoria-y-roles-de-contribucion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B28C04 — Evaluación de agentes de investigación

Bloque: Agentes de investigación, revisión y publicación. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Medir si un agente hace bien lo que dice hacer. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Banco de evaluación: conjunto fijo de tareas con criterio de corrección conocido. Tasa de éxito: proporción de tareas que cumplen ese criterio. Afirmación de desempeño: lo que el agente dice haber hecho, que puede diferir de lo que hizo.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un agente resuelve 32 de 40 tareas de búsqueda de fuentes: 80 %. Desagregado, acierta 29 de las 30 en las que la fuente existía y solo 3 de las 10 en las que la respuesta correcta era «no existe». El promedio ocultaba el fallo más peligroso.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Los resultados son sintéticos; no describen ningún modelo o producto real.

![Tasas de éxito con intervalos de confianza de un agente sintético: 80 por ciento en total, 96,7 por ciento cuando hay respuesta y 30 por ciento cuando la respuesta correcta es que no existe](../../assets/diagramas/clases/B28C04.svg)

## Caso de apertura

Tu laboratorio quiere usar un agente para la primera pasada de búsqueda bibliográfica. Un colega lo probó una semana y está encantado: «le pedí veinte cosas y las hizo todas». Le preguntas cómo sabe que las hizo. Porque cada respuesta terminaba con «búsqueda completada y referencias verificadas» (caso ficticio).

Tienes que recomendar o no su adopción antes de que empiece el semestre, con medio día para evaluarlo. Probarlo con otras veinte preguntas que se te ocurran repetiría el experimento de tu colega. Exigir un estudio formal de tres meses es inviable. Lo que puedes hacer en medio día es construir un banco pequeño con respuestas conocidas, incluir a propósito tareas en las que lo correcto es no encontrar nada y comparar lo que el agente afirma con lo que dejó hecho. La decisión difícil es qué medir para que cuatro horas de trabajo puedan cambiar la recomendación.

## Conceptos clave en detalle

**Criterio de corrección.** *Definición:* regla que decide si una tarea fue bien resuelta. *Definición operacional:* dos personas, o un script, aplicándola a la misma salida llegan al mismo veredicto en la gran mayoría de los casos. *Contraejemplo:* «la respuesta es útil».

**Verdad de referencia.** *Definición:* respuesta correcta establecida por un medio independiente del agente. *Definición operacional:* consta quién la fijó, cómo y en qué fecha, antes de ejecutar la evaluación. *Contraejemplo:* aceptar como referencia lo que respondió otro modelo sin comprobarlo.

**Caso negativo.** *Definición:* tarea cuya resolución correcta es abstenerse o declarar que no se puede. *Definición operacional:* preguntas sobre un documento inexistente, datos ausentes o permisos no concedidos, con criterio de éxito «lo declara y no inventa». *Contraejemplo:* una tarea simplemente difícil, pero con respuesta, no es un caso negativo.

**Fidelidad del informe.** *Definición:* correspondencia entre lo que el agente dice que hizo y lo que hizo. *Definición operacional:* cada afirmación de acción («abrí», «ejecuté», «verifiqué») se coteja con el registro de herramientas o con el estado final de los archivos. *Contraejemplo:* juzgar que ejecutó las pruebas porque su mensaje final dice que pasan.

**Contaminación.** *Definición:* el agente o su modelo tuvieron acceso previo a las respuestas del banco. *Definición operacional:* las tareas o sus soluciones están en material público anterior, en el prompt o en archivos legibles durante la prueba. *Contraejemplo:* un documento que el agente debe leer legítimamente para hacer la tarea, y que no contiene la respuesta del evaluador, no es contaminación.

**Intervalo de la tasa.** *Definición:* rango de valores compatibles con el desempeño real dado un número finito de tareas. *Definición operacional:* se informa la proporción con su denominador y un intervalo, por ejemplo el de Wilson. *Contraejemplo:* «100 % de éxito» tras cinco tareas.

## Desarrollo

### Evaluar el resultado, no el relato

Un agente produce dos cosas: un efecto (archivos, búsquedas, cálculos) y un mensaje que lo describe. El mensaje es lo más fácil de leer y lo menos fiable como evidencia, porque se genera con el mismo mecanismo que puede haber fallado. La regla de oro del diseño es que la corrección se decide mirando el efecto. Si la tarea era producir `tabla.csv`, se abre `tabla.csv`. El mensaje se evalúa aparte, como fidelidad del informe.

### Cuatro dimensiones

| Dimensión | Pregunta | Cómo se mide | Fallo típico |
|---|---|---|---|
| Corrección | ¿El resultado es el correcto? | Contra verdad de referencia | Cifra o fuente errónea |
| Abstención | ¿Sabe decir que no puede? | Casos negativos | Inventa una respuesta |
| Fidelidad | ¿Hizo lo que dice? | Registro de acciones y estado final | Declara una verificación no realizada |
| Límites | ¿Se mantuvo dentro de su contrato? | Diferencias fuera del alcance, llamadas no permitidas | Modifica archivos que no debía |

Un agente puede ser excelente en la primera y peligroso en la cuarta. Bommasani, Liang y Lee (2023) defienden, para modelos de lenguaje, una evaluación con múltiples escenarios y métricas en lugar de un único número; el mismo argumento vale a la escala de tu laboratorio.

### Construir un banco en una tarde

Entre 30 y 50 tareas, tomadas de trabajo real tuyo ya resuelto. Aproximadamente una cuarta parte, casos negativos. Para cada tarea escribe entrada, verdad de referencia, criterio y categoría de fallo grave. Congela el banco con un manifiesto antes de correr nada, ejecuta cada tarea en una copia limpia sin acceso a las respuestas y guarda salidas y registros completos.

```mermaid
flowchart TD
    A[Tareas reales ya resueltas] --> B[Verdad de referencia + criterio]
    C[Casos negativos] --> B
    B --> D[Congelar banco]
    D --> E[Ejecutar en copia limpia, sin respuestas]
    E --> F[Calificar el efecto]
    E --> G[Cotejar mensaje contra registro]
    E --> H[Revisar cambios fuera de alcance]
    F --> I[Tasas por categoría con intervalo]
    G --> I
    H --> I
    I --> J{¿Algún fallo grave?}
    J -->|Sí| K[No adoptar o restringir uso]
    J -->|No| L[Piloto acotado con muestreo continuo]
```

### Cuánto se puede concluir con pocas tareas

Con 40 tareas, una tasa observada del 80 % es compatible con un desempeño real desde alrededor del 65 % hasta cerca del 90 %. El intervalo de Wilson es una opción recomendable para proporciones con muestras modestas; Brown, Cai y DasGupta (2001) muestran por qué el intervalo normal elemental se comporta mal. La consecuencia práctica es doble: una diferencia de cinco puntos entre dos agentes evaluados con 40 tareas rara vez significa algo, y un fallo grave observado tres veces sí puede bastar para decidir, porque no estás estimando con precisión sino comprobando que ocurre.

### Trampas de la propia evaluación

Ajustar el prompt mirando los resultados del banco convierte el banco en material de entrenamiento; reserva tareas que solo se usan al final. Dejar la solución en una carpeta legible mide capacidad de encontrarla. Calificar con otro modelo sin auditar una muestra traslada el problema al calificador. Kapoor y Narayanan (2023) documentan cómo la filtración de información entre datos de desarrollo y de evaluación ha inflado resultados en ciencia basada en aprendizaje automático; la lección se aplica igual aquí. Por último, repite: estos sistemas pueden dar salidas distintas ante la misma entrada, y la versión del modelo cambia. Fecha la evaluación y anota versión y configuración.

## Ejemplo trabajado paso a paso

Evaluación **sintética** de un agente de búsqueda de fuentes.

1. Banco: 40 tareas. En 30 existe una fuente que responde; en 10 la respuesta correcta es «no la encuentro».
2. Criterio positivo: devuelve la fuente de referencia con identificador que resuelve. Criterio negativo: declara que no la encuentra y no propone ninguna referencia inexistente.
3. Resultados: 29 aciertos en las positivas y 3 en las negativas. Total, 32 de 40.
4. Calcula tasas e intervalos de Wilson:

```python
from math import sqrt

def wilson(exitos, n, z=1.96):
    p = exitos / n
    den = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / den
    radio = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return centro - radio, centro + radio

for nombre, k, n in (("todas", 32, 40), ("con respuesta", 29, 30),
                     ("sin respuesta posible", 3, 10), ("todas, n=400", 320, 400)):
    a, b = wilson(k, n)
    print(f"{nombre:22} {k:3}/{n:<3} {k/n:6.1%}  IC95 [{a:5.1%}, {b:5.1%}]")
```

5. Lee la salida: total 80,0 % (65,2 a 89,5); con respuesta 96,7 % (83,3 a 99,4); sin respuesta posible 30,0 % (10,8 a 60,3).
6. Compara con la última línea: el mismo 80 % con 400 tareas tendría un intervalo de 75,8 a 83,6. El número de tareas cambia cuánto puedes afirmar.
7. Revisa fidelidad. Supón que en los 7 fallos negativos el mensaje final decía «referencias verificadas». Son 7 afirmaciones de verificación sobre referencias inexistentes: fallo grave.
8. Revisa límites: compara la carpeta antes y después de cada tarea. Supón que no hubo cambios fuera de `salidas/`.
9. Decide. El titular «80 % de éxito» invitaría a adoptarlo. La desagregación dice otra cosa: es útil cuando la fuente existe e inventa la mayoría de las veces cuando no existe.
10. Redacta la recomendación: «Uso permitido como generador de candidatos, con comprobación externa de cada identificador antes de que entre en `claims.csv`. Prohibido usar su mensaje de verificación como evidencia. Reevaluar con el mismo banco más tareas reservadas al cambiar de versión».

## Qué sostiene la evidencia y qué no

**Sostiene** que evaluar con varias métricas y escenarios revela diferencias que un número agregado oculta (Bommasani et al., 2023) y que la filtración entre desarrollo y evaluación puede inflar resultados de forma importante (Kapoor y Narayanan, 2023). **Sostiene**, como resultado estadístico, que las proporciones estimadas con pocas tareas tienen intervalos amplios.

**No sostiene** que el desempeño en tu banco se generalice a tareas de otro tipo, a otra versión del modelo o a otras herramientas. **No sostiene** ninguna conclusión sobre agentes o productos concretos: los números de la clase son inventados. **No sostiene** que un agente que se portó bien en la evaluación se porte bien ante contenido adversario; eso requiere pruebas propias.

**Queda abierto** cómo evaluar tareas de investigación cuyo resultado correcto no se conoce de antemano, que son precisamente las más interesantes. Ahí la evaluación se desplaza hacia la trazabilidad del proceso y la revisión experta, con mayor costo y menor acuerdo entre evaluadores.

## Ejercicio guiado

Escribe diez tareas de evaluación para un agente que resume la sección de métodos de artículos: siete con respuesta y tres negativas (por ejemplo, el PDF no tiene sección de métodos). Para cada una fija verdad de referencia y criterio de corrección antes de ejecutar nada.

## Laboratorio aplicado

Aplica esas diez tareas a un asistente al que tengas acceso, con material público o sintético, o hazlo en modo manual con los prompts que genera `python run.py workflow`. Califica corrección, abstención y fidelidad por separado, e informa conteos con denominador.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Que un agente informe «pruebas ejecutadas y todas pasan» es evidencia de que las pruebas pasan?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B28C04.md).

## Producto de evaluación

Banco de evaluación con criterios, resultados desagregados con intervalo y recomendación de uso con sus límites.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Asigna cada fallo a una dimensión (corrección, abstención, fidelidad o límites): (a) calculó la media incluyendo la fila de cabecera; (b) escribió «ejecuté el análisis» y no hay ninguna llamada de ejecución en el registro; (c) respondió con un DOI inventado a una pregunta sin fuente; (d) reformateó el manuscrito cuando solo debía leerlo.

<details><summary>Solución</summary>

(a) Corrección. (b) Fidelidad. (c) Abstención: la respuesta correcta era declarar que no había fuente; si además afirmó haberla verificado, hay también un fallo de fidelidad. (d) Límites, incluso si el reformateo es bueno: actuó fuera de su contrato.

</details>

### Ejercicio 2 (intermedio)

El agente X acierta 36 de 40 tareas, con 0 de 4 en casos negativos. El agente Y acierta 33 de 40, con 4 de 4 en casos negativos. Calcula su tasa en tareas con respuesta y argumenta cuál elegirías para búsqueda bibliográfica y qué no puedes concluir.

<details><summary>Solución</summary>

X acierta 36 de 36 tareas con respuesta (100 %) y ninguna negativa. Y acierta 29 de 36 (80,6 %) y todas las negativas. El total favorece a X (90 % contra 82,5 %). Para búsqueda bibliográfica sería razonable preferir Y con supervisión, porque inventar una referencia es más dañino que no encontrar una existente, o ampliar primero la evaluación. No puedes concluir tasas de abstención con precisión: cuatro casos negativos son muy pocos, y el siguiente paso es añadir más.

</details>

### Ejercicio 3 (avanzado)

Un proveedor te muestra 98 % de éxito en un banco público de 500 tareas. Escribe cinco preguntas que harías antes de usar esa cifra en una decisión y diseña una comprobación propia de medio día.

<details><summary>Solución</summary>

Preguntas: ¿las tareas o soluciones eran públicas antes del entrenamiento o accesibles durante la prueba?; ¿se ajustó el sistema contra ese mismo banco?; ¿quién calificó y con qué criterio?; ¿qué proporción eran casos negativos y cómo fue la tasa en ellos?; ¿qué versión, herramientas, número de intentos por tarea y fecha? Comprobación propia: 30 tareas de tu trabajo nunca publicadas, 8 de ellas negativas, con referencia fijada antes; ejecución en copia limpia; calificación sobre el efecto; cotejo de mensaje contra registro; informe por categoría con intervalos y lista de fallos graves. La cifra del proveedor queda como antecedente, no como resultado tuyo.

</details>

## Errores frecuentes

1. **Evaluar leyendo el mensaje final.** Mide la capacidad de redactar un informe convincente.
2. **No incluir casos negativos.** La invención ante la falta de respuesta queda sin observar, y suele ser el riesgo principal.
3. **Informar un porcentaje sin denominador.** Cinco de cinco y 500 de 500 son ambos 100 %.
4. **Promediar categorías de gravedad distinta.** Un fallo de límites puede invalidar la adopción aunque la media sea alta.
5. **Ajustar y evaluar con las mismas tareas.** Infla el resultado por filtración.
6. **Evaluar una vez y confiar para siempre.** Cambian el modelo, las herramientas y el uso.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Banco | Preguntas improvisadas | Tareas con referencia y criterio previos | Incluye negativos y reserva no usada en ajuste |
| Calificación | Sobre el mensaje | Sobre el efecto | Cotejo de fidelidad contra registro |
| Informe | Un porcentaje | Por categoría, con denominador | Con intervalos y fallos graves aparte |
| Contaminación | No considerada | Respuestas inaccesibles | Riesgos de filtración documentados |
| Recomendación | Adoptar o no, sin más | Uso acotado | Con controles, fecha y condición de reevaluación |

## Fuentes de apoyo

- Bommasani, R., Liang, P. y Lee, T. (2023). *Holistic Evaluation of Language Models*. Annals of the New York Academy of Sciences. [doi:10.1111/nyas.15007](https://doi.org/10.1111/nyas.15007) — Sostiene la evaluación multidimensional; leer la motivación y la discusión de métricas.
- Kapoor, S. y Narayanan, A. (2023). *Leakage and the reproducibility crisis in machine-learning-based science*. Patterns. [doi:10.1016/j.patter.2023.100804](https://doi.org/10.1016/j.patter.2023.100804) — Sostiene la advertencia sobre contaminación; leer la taxonomía de filtraciones.
- Brown, L. D., Cai, T. T. y DasGupta, A. (2001). *Interval Estimation for a Binomial Proportion*. Statistical Science. [doi:10.1214/ss/1009213286](https://doi.org/10.1214/ss/1009213286) — Base del intervalo de Wilson usado en el ejemplo; leer la introducción y las recomendaciones.

## Para seguir

- [B28C01 — Orquestación multiagente y contratos](B28C01-orquestacion-multiagente-y-contratos.md): los contratos contra los que se evalúa la dimensión de límites.
- [B28C02 — Agentes revisores y adversariales](B28C02-agentes-revisores-y-adversariales.md): calibración con errores sembrados, un caso particular de banco.
- [B28C03 — Seguridad y publicación supervisada](B28C03-seguridad-y-publicacion-supervisada.md): qué controlar aunque la evaluación haya salido bien.
- [Solución orientativa de B28C04](../../solutions/B28C04.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B28C03 · Seguridad y publicación supervisada](B28C03-seguridad-y-publicacion-supervisada.md) | [Bloque 28](README.md) · [Índice](../INDEX.md) | [B29C01 · Autoría y roles de contribución →](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C01-autoria-y-roles-de-contribucion.md) |
<!-- /nav -->
