<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B26C03 · Escenarios de evolución del doctorado](B26C03-escenarios-de-evolucion-del-doctorado.md) | [Bloque 26](README.md) · [Índice](../INDEX.md) | [B27C01 · Protocolo, datos y análisis reproducible →](../27-laboratorio-autonomo-de-produccion-cientifica/B27C01-protocolo-datos-y-analisis-reproducible.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B26C04 — Prácticas cuestionables de investigación

Bloque: Metaciencia y transformación del sistema académico. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Identificar p-hacking, HARKing y flexibilidad analítica. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

P-hacking: ajustar decisiones de recogida o análisis hasta obtener un valor p favorable. HARKing: presentar como hipótesis previa una formulada después de conocer los resultados. Flexibilidad analítica: existencia de varias decisiones defendibles que conducen a resultados distintos.

En lenguaje cotidiano, identifica qué problema resuelve distinguir estos tres conceptos. En lenguaje técnico, separa la existencia de opciones (inevitable) de elegir entre ellas según el resultado y callarlo (el problema).

## Ejemplo razonado

Un estudio sin efecto real mide cinco desenlaces independientes e informa solo el que dio p menor que 0,05. La probabilidad de encontrar al menos uno así por azar no es 5 %, sino alrededor de 22,6 %.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Las cifras provienen de un modelo bajo supuestos; no son resultados observados.

![Probabilidad de obtener al menos un resultado con p menor que 0,05 sin efecto real, según se prueben 1, 3, 5 o 10 desenlaces independientes](../../assets/diagramas/clases/B26C04.svg)

## Caso de apertura

Tutorizas a un estudiante que llega eufórico (caso ficticio). Probó si una aplicación de repaso mejoraba el aprendizaje y no encontró nada en la nota final. Entonces miró la nota de la primera unidad: nada. La de la segunda: nada. El tiempo de estudio: nada. La nota de la segunda unidad solo entre quienes trabajan además de estudiar: p = 0,03. Ya tiene redactada la introducción, que comienza: «Predecimos que el repaso espaciado beneficiaría especialmente a estudiantes con poco tiempo disponible».

No ha inventado ningún dato. Cada análisis, tomado por separado, es legítimo, y la explicación es razonable. Quiere enviarlo a un congreso cuyo plazo cierra en nueve días. Tienes que decidir qué le dices. Si le dices que es fraude, te equivocas y lo cierras a aprender. Si le dices que adelante, el artículo afirmará algo para lo que no hay evidencia del tipo que aparenta. Lo difícil es nombrar con precisión qué operación convierte un trabajo exploratorio valioso en una prueba falsa, y ofrecerle una versión publicable que sea cierta.

## Conceptos clave en detalle

**P-hacking.** *Definición:* uso de grados de libertad de recogida o análisis, condicionado a los resultados, para obtener significación estadística. *Definición operacional:* se probaron varias especificaciones, muestras, exclusiones o momentos de parada, y la que se informa fue elegida por su valor p. *Contraejemplo:* informar diez análisis preespecificados con su corrección por comparaciones múltiples no es p-hacking, aunque alguno resulte significativo.

**HARKing.** *Definición:* formular o ajustar la hipótesis después de conocer los resultados y presentarla como anterior a ellos, en el sentido analizado por Kerr (1998). *Definición operacional:* la secuencia temporal real es resultado y luego hipótesis, mientras que el texto sugiere hipótesis y luego resultado. *Contraejemplo:* escribir «encontramos inesperadamente esta interacción y proponemos contrastarla en otra muestra» es generación de hipótesis declarada.

**Flexibilidad analítica.** *Definición:* conjunto de decisiones razonables no determinadas por la pregunta. *Definición operacional:* dos analistas competentes, con la misma pregunta y los mismos datos, podrían tomar caminos distintos sin cometer un error. *Contraejemplo:* sumar mal una columna no es flexibilidad; es un error.

**Jardín de caminos que se bifurcan.** *Definición:* situación en la que se ejecuta un solo análisis, pero ese análisis se eligió mirando los datos y habría sido otro con datos distintos. *Definición operacional:* pregunta «¿habría hecho lo mismo si el resultado hubiera salido al revés?». Si la respuesta es no, hay ramas implícitas. *Contraejemplo:* un análisis fijado por escrito antes de acceder a los datos y ejecutado tal cual no depende de esas ramas.

**Parada opcional.** *Definición:* decidir cuándo dejar de recoger datos en función de si ya se alcanzó significación. *Definición operacional:* se calculó p varias veces durante la recogida sin una regla secuencial que controle el error. *Contraejemplo:* un diseño secuencial con umbrales definidos de antemano permite mirar los datos a mitad de camino de forma legítima.

**Análisis multiverso.** *Definición:* ejecutar e informar el conjunto de análisis defendibles en lugar de uno. *Definición operacional:* se enumeran las decisiones y sus alternativas, se cruzan y se muestra la distribución completa de resultados (Steegen et al., 2016). *Contraejemplo:* mostrar tres «análisis de robustez» escogidos porque coinciden con el principal no es un multiverso.

## Desarrollo

### Por qué buscar infla los falsos positivos

El umbral de 0,05 controla la tasa de falsos positivos de **una** prueba decidida de antemano, cuando no hay efecto. Si se realizan `k` pruebas independientes y se celebra cualquiera que cruce el umbral, la probabilidad de al menos un falso positivo es `1 - 0,95^k`. Con 5 pruebas es 22,6 %; con 10, 40,1 %. Las pruebas reales no suelen ser independientes, así que la cifra exacta cambia, pero la dirección no. Simmons, Nelson y Simonsohn (2011) mostraron con simulaciones que combinar unas pocas libertades habituales (dos variables dependientes, ampliar la muestra, añadir una covariable, omitir una condición) puede elevar mucho esa tasa.

### Un espectro, no dos cajas

| Situación | ¿Qué ocurrió? | Gravedad | Salida honesta |
|---|---|---|---|
| Exploración declarada | Se buscaron patrones y se dice | Ninguna por sí misma | Publicar como generación de hipótesis |
| Flexibilidad no informada | Se eligió entre opciones sin contarlo | Moderada | Informar alternativas o multiverso |
| P-hacking | Se buscó hasta cruzar el umbral | Alta | Informar todas las pruebas; retirar la inferencia |
| HARKing | Se reescribió la cronología | Alta | Restaurar la cronología real |
| Fabricación o falsificación | Se inventaron o alteraron datos | Mala conducta | Canal institucional de integridad |

La última fila pertenece a otra categoría y se trata en [B29C03](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C03-fraude-cientifico-conflicto-y-correccion.md). Mezclarla con las anteriores perjudica en dos direcciones: trivializa el fraude y hace que nadie quiera admitir prácticas corregibles.

### Cómo reconocerlo leyendo un artículo

Ningún indicio aislado prueba nada, pero varios juntos justifican preguntas: hipótesis extraordinariamente específica que coincide con un subgrupo pequeño; exclusiones sin criterio previo; tamaño muestral extraño sin regla de parada; covariables que aparecen en un análisis y no en otro; desenlaces mencionados en métodos y ausentes en resultados; diferencias entre el registro previo y el artículo. La pregunta adecuada a los autores es descriptiva («¿qué otros desenlaces se midieron?»), no acusatoria.

```mermaid
flowchart TD
    A[Resultado significativo] --> B{¿Análisis fijado antes de ver datos?}
    B -->|Sí, con documento fechado| C{¿Se ejecutó tal cual?}
    C -->|Sí| D[Evidencia confirmatoria]
    C -->|No| E[Informar la desviación]
    B -->|No| F{¿Se informa todo lo probado?}
    F -->|Sí| G[Evidencia exploratoria]
    F -->|No| H[Inferencia no interpretable]
```

### El papel de la IA

Un asistente puede generar cincuenta especificaciones en minutos, de modo que el coste de recorrer el jardín cae casi a cero. También puede redactar, para cualquier coeficiente, una introducción que lo hace parecer predicho. Ambas capacidades abaratan exactamente p-hacking y HARKing. El mismo asistente sirve para lo contrario: enumerar las decisiones abiertas antes de mirar los datos, programar un multiverso o comparar un manuscrito con su preregistro. La diferencia está en qué se le pide, en qué momento y en qué se informa.

### Prevención proporcional

No todo trabajo necesita un preregistro formal. Tres medidas de coste bajo cubren mucho: escribir en una página la pregunta, el desenlace principal y las exclusiones antes de abrir los datos; llevar un registro de cada análisis ejecutado, incluidos los descartados; y etiquetar en el manuscrito cada resultado como confirmatorio o exploratorio. Si aparece algo interesante en la exploración, la prueba se hace con datos que no participaron en encontrarlo.

## Ejemplo trabajado paso a paso

Vamos a comprobar la cifra del ejemplo razonado con datos **sintéticos** en los que sabemos que no hay ningún efecto.

1. Define el mundo: cada desenlace produce un estadístico z normal estándar, es decir, la hipótesis nula es cierta.
2. Define la regla del investigador flexible: declara éxito si el mayor `|z|` de sus `k` desenlaces supera 1,96.
3. Predice antes de ejecutar con la fórmula `1 - 0,95^k`: 5,0 %, 14,3 %, 22,6 % y 40,1 % para `k` = 1, 3, 5 y 10.
4. Ejecuta, con biblioteca estándar (tarda unos segundos):

```python
import random
from statistics import NormalDist

rng = random.Random(26)
CRITICO = NormalDist().inv_cdf(0.975)

def falsos_positivos(desenlaces, repeticiones=100_000):
    """Fracción de estudios SIN efecto real en los que algún desenlace da p < 0,05."""
    exitos = 0
    for _ in range(repeticiones):
        zs = [rng.gauss(0, 1) for _ in range(desenlaces)]
        exitos += max(abs(z) for z in zs) > CRITICO
    return exitos / repeticiones

for k in (1, 3, 5, 10):
    print(f"{k:2} desenlaces: simulado {falsos_positivos(k):5.1%}   teórico {1 - 0.95**k:5.1%}")
```

5. Lee la salida: 4,9 %, 14,1 %, 22,7 % y 40,2 %. La simulación y la fórmula coinciden salvo error de muestreo.
6. Aplica una corrección simple. Con Bonferroni y `k` = 5, cada prueba usa 0,05/5 = 0,01, y la probabilidad de al menos un falso positivo pasa a `1 - 0,99^5`, alrededor de 4,9 %.
7. Vuelve al estudiante. Contó cinco análisis, el último sobre un subgrupo elegido tras ver los otros cuatro. Su p = 0,03 no cruza el 0,01 de Bonferroni, y eso siendo generosos: el número de subgrupos que habría estado dispuesto a mirar es mayor que uno.
8. Redacta la versión publicable: «En análisis preliminares no observamos diferencias en la nota final. En una exploración de cinco desenlaces y subgrupos, apareció una diferencia en la unidad 2 entre estudiantes que trabajan (p = 0,03 sin corregir). Lo consideramos una hipótesis para un estudio nuevo».
9. Cierra con el diseño siguiente: un solo desenlace, ese subgrupo definido de antemano y una muestra nueva.

## Qué sostiene la evidencia y qué no

**Sostiene** que la búsqueda no informada entre análisis infla la tasa de falsos positivos; es demostrable matemáticamente y por simulación. **Sostiene** que investigadores de al menos algunas disciplinas declaran haber incurrido en prácticas de este tipo: John, Loewenstein y Prelec (2012) lo estudiaron con una encuesta a psicólogos.

**No sostiene** que esas tasas declaradas se trasladen a otros campos o midan con precisión la conducta real; la redacción de las preguntas y lo que cada persona entiende por cada práctica influyen. **No sostiene** que un artículo concreto con p = 0,049 haya sido manipulado. **No sostiene** que el preregistro elimine el problema: un plan vago deja las ramas abiertas.

**Sigue en debate** cuál es el mejor remedio general: umbrales más estrictos, métodos bayesianos, informes registrados o mayor énfasis en replicar. Cada uno resuelve una parte y tiene costes propios, incluido el de desincentivar la exploración legítima.

## Ejercicio guiado

Toma un artículo empírico de acceso abierto de tu área. Enumera, leyendo solo la sección de métodos, cinco decisiones analíticas en las que existía al menos otra opción defendible, e indica en cuáles el artículo justifica su elección y si la justificación es anterior a los resultados.

## Laboratorio aplicado

Con un dataset sintético o público autorizado, define una pregunta y construye un multiverso mínimo: tres decisiones con dos opciones cada una (ocho análisis). Informa los ocho resultados en una tabla, incluidos los que no te gustan, y redacta un párrafo que sea cierto para el conjunto.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Es p-hacking haber probado varios análisis si cada uno de ellos, por separado, era correcto?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B26C04.md).

## Producto de evaluación

Auditoría de flexibilidad analítica: registro de decisiones, tabla de multiverso y redacción corregida de la conclusión.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Clasifica como p-hacking, HARKing o ninguna de las dos: (a) recoger de diez en diez participantes y parar en cuanto p baje de 0,05, sin regla secuencial; (b) escribir «hipotetizamos» sobre una interacción descubierta el martes; (c) informar, con etiqueta de exploratoria, una correlación no prevista.

<details><summary>Solución</summary>

(a) P-hacking por parada opcional. (b) HARKing: se altera la cronología entre hipótesis y resultado. (c) Ninguna: la exploración se declara como tal, y el lector puede calibrar su confianza. La diferencia entre (b) y (c) no está en el análisis, que puede ser idéntico, sino en lo que se le dice al lector.

</details>

### Ejercicio 2 (intermedio)

Un equipo prueba 8 desenlaces independientes, ninguno con efecto real, a 0,05. Calcula la probabilidad de al menos un falso positivo, y la misma probabilidad si aplica Bonferroni. Indica un coste de aplicar la corrección.

<details><summary>Solución</summary>

Sin corregir: `1 - 0,95^8` = 33,7 %. Con Bonferroni cada prueba usa 0,05/8 = 0,00625 y la probabilidad es `1 - 0,99375^8`, alrededor de 4,9 %. Coste: baja la potencia para detectar efectos que sí existen, de modo que aumentan los falsos negativos o hace falta más muestra. Por eso suele ser mejor elegir de antemano un desenlace principal que probar ocho y corregir.

</details>

### Ejercicio 3 (avanzado)

Un multiverso ficticio de 24 análisis da efecto positivo y significativo en 7, positivo y no significativo en 13 y negativo no significativo en 4. Los 7 significativos comparten la misma regla de exclusión. Redacta la conclusión y di qué investigarías antes de publicar.

<details><summary>Solución</summary>

Conclusión defendible: «El signo es positivo en 20 de 24 especificaciones, pero solo 7 alcanzan significación y todas ellas dependen de una misma regla de exclusión; no consideramos establecido el efecto». No debe resumirse como «7 confirmaciones», porque los análisis comparten datos y no son independientes. Antes de publicar: examinar qué casos elimina esa regla, cuántos son, si la regla tiene justificación anterior a los resultados y si elimina de forma desigual entre grupos. Si la exclusión se relaciona con el tratamiento, puede estar creando el efecto.

</details>

## Errores frecuentes

1. **Equiparar toda práctica cuestionable con fraude.** Hace imposible la conversación correctora y difumina la gravedad de la fabricación.
2. **Creer que si cada análisis es correcto el conjunto lo es.** El problema está en la regla de selección, que no aparece en ninguno por separado.
3. **Pensar que solo cuenta lo que se ejecutó.** Un único análisis elegido mirando los datos también depende de ramas no recorridas.
4. **Arreglarlo con una corrección por comparaciones múltiples sobre las pruebas recordadas.** El denominador real incluye lo que se habría probado.
5. **Contrastar la hipótesis con los mismos datos que la sugirieron.** Esos datos ya están gastados para esa pregunta.
6. **Prohibir la exploración.** Se pierde la fuente de hipótesis nuevas; lo que hay que exigir es etiquetarla.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Identificación | Nombra términos sin aplicarlos | Distingue p-hacking, HARKing y exploración | Detecta ramas implícitas en un análisis único |
| Cuantificación | «Infla los errores» | Calcula la tasa con k pruebas | Enuncia supuestos y efecto de la dependencia |
| Multiverso | Robustez seleccionada | Informa todas las combinaciones definidas | Explica qué decisión gobierna la variación |
| Redacción | Conclusión confirmatoria indebida | Etiqueta lo exploratorio | Propone el estudio que lo contrastaría |
| Trato | Acusa intención | Describe la práctica | Formula preguntas verificables y proporcionadas |

## Fuentes de apoyo

- Simmons, J. P., Nelson, L. D. y Simonsohn, U. (2011). *False-Positive Psychology*. Psychological Science. [doi:10.1177/0956797611417632](https://doi.org/10.1177/0956797611417632) — Sostiene el mecanismo de inflación de falsos positivos; leer las simulaciones y los requisitos propuestos a autores.
- Kerr, N. L. (1998). *HARKing: Hypothesizing After the Results are Known*. Personality and Social Psychology Review. [doi:10.1207/s15327957pspr0203_4](https://doi.org/10.1207/s15327957pspr0203_4) — Origen del concepto de HARKing; leer la tipología y los costes que enumera.
- John, L. K., Loewenstein, G. y Prelec, D. (2012). *Measuring the Prevalence of Questionable Research Practices With Incentives for Truth Telling*. Psychological Science. [doi:10.1177/0956797611430953](https://doi.org/10.1177/0956797611430953) — Evidencia por encuesta en psicología; leer el método antes de citar cualquier porcentaje.
- Steegen, S., Tuerlinckx, F., Gelman, A. y Vanpaemel, W. (2016). *Increasing Transparency Through a Multiverse Analysis*. Perspectives on Psychological Science. [doi:10.1177/1745691616658637](https://doi.org/10.1177/1745691616658637) — Método del laboratorio; leer el ejemplo aplicado y sus figuras.

## Para seguir

- [B26C01 — Estudio de la ciencia y reproducibilidad](B26C01-estudio-de-la-ciencia-y-reproducibilidad.md): qué hace la selección por resultados a escala de una literatura.
- [B27C01 — Protocolo, datos y análisis reproducible](../27-laboratorio-autonomo-de-produccion-cientifica/B27C01-protocolo-datos-y-analisis-reproducible.md): cómo fijar el análisis y registrar desviaciones.
- [B28C02 — Agentes revisores y adversariales](../28-agentes-de-investigacion-revision-y-publicacion/B28C02-agentes-revisores-y-adversariales.md): cómo convertir estas sospechas en hallazgos comprobables.
- [Solución orientativa de B26C04](../../solutions/B26C04.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B26C03 · Escenarios de evolución del doctorado](B26C03-escenarios-de-evolucion-del-doctorado.md) | [Bloque 26](README.md) · [Índice](../INDEX.md) | [B27C01 · Protocolo, datos y análisis reproducible →](../27-laboratorio-autonomo-de-produccion-cientifica/B27C01-protocolo-datos-y-analisis-reproducible.md) |
<!-- /nav -->
