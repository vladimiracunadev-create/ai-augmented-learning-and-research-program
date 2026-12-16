<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B27C04 · Notebooks y pipelines reproducibles](B27C04-notebooks-y-pipelines-reproducibles.md) | [Bloque 27](README.md) · [Índice](../INDEX.md) | [B28C01 · Orquestación multiagente y contratos →](../28-agentes-de-investigacion-revision-y-publicacion/B28C01-orquestacion-multiagente-y-contratos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B27C05 — Replicar un paper ajeno

Bloque: Laboratorio autónomo de producción científica. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Planificar, ejecutar e informar una replicación. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Replicación: estudio con datos nuevos cuyo resultado puede aumentar o disminuir la confianza en una afirmación anterior. Replicación cercana: mantiene el procedimiento tan parecido como es posible. Replicación conceptual: contrasta la misma afirmación con operaciones distintas.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un estudio original ficticio informa d = 0,80 con 20 personas por grupo. Su intervalo del 95 % va aproximadamente de 0,16 a 1,44: es compatible con un efecto casi nulo y con uno enorme. Diseñar la réplica para detectar exactamente 0,80 sería confiar en la parte menos fiable del artículo.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Las cifras son hipotéticas y no corresponden a ningún estudio publicado.

![Comparación de dos intervalos de confianza: un estudio original ficticio con d de 0,80 y n de 20 por grupo, y su replicación con d de 0,15 y n de 100 por grupo](../../assets/diagramas/clases/B27C05.svg)

## Caso de apertura

Tu grupo quiere construir un curso entero sobre una técnica de retroalimentación cuyo apoyo principal es un artículo con un efecto grande y 40 participantes (caso ficticio). Propones replicarlo antes. Lo haces, con 200 personas, y obtienes un efecto pequeño cuyo intervalo incluye el cero. Ahora tienes que escribir el informe.

La autora del original es accesible, amable y te ayudó con los materiales. Un colega te sugiere titular «Fracaso en replicar»; otro, que revises si excluyendo a quienes hicieron la tarea en el móvil «aparece»; la coordinadora quiere saber con una sola palabra si puede usar la técnica. Ninguna de las tres peticiones tiene una respuesta cómoda. Esta clase trata de cómo se diseña una replicación para que su resultado sea informativo salga como salga, y de cómo se redacta sin convertirla ni en una acusación ni en un no evento.

## Conceptos clave en detalle

**Afirmación objetivo.** *Definición:* la proposición concreta del original que se pondrá a prueba. *Definición operacional:* puede escribirse en una frase con población, manipulación o exposición, desenlace y dirección, y señalarse en qué tabla o figura aparece. *Contraejemplo:* «replicar el paper de retroalimentación» no es una afirmación objetivo; el artículo puede contener doce.

**Replicación cercana.** *Definición:* mantiene los elementos que se consideran relevantes para el efecto. *Definición operacional:* existe una tabla que compara original y réplica elemento por elemento y justifica cada diferencia. *Contraejemplo:* cambiar la edad de la muestra, el idioma y la prueba y llamarla cercana.

**Criterio de evaluación.** *Definición:* regla fijada antes de recoger datos que dice cómo se interpretará cada resultado posible. *Definición operacional:* asigna de antemano una lectura a «efecto similar», «efecto menor pero distinguible de cero», «compatible con cero y con lo mínimo relevante» y «demasiado pequeño para importar». *Contraejemplo:* decidir tras ver p = 0,08 que eso cuenta como éxito parcial.

**Efecto mínimo de interés.** *Definición:* el menor tamaño de efecto que cambiaría una decisión práctica o teórica. *Definición operacional:* una cifra con su justificación, establecida sin mirar los datos nuevos. *Contraejemplo:* tomar como mínimo de interés el efecto publicado por el original.

**Fidelidad y desviación.** *Definición:* grado en que la ejecución siguió el plan. *Definición operacional:* registro fechado de cada diferencia entre plan y ejecución, con su posible efecto sobre el resultado. *Contraejemplo:* descubrir en la redacción que se usó otra escala y no mencionarlo.

**Comprobación positiva.** *Definición:* resultado que debería aparecer si el procedimiento funciona. *Definición operacional:* se incluye una medida o efecto conocido, con criterio de aprobación previo. *Contraejemplo:* interpretar un nulo cuando los participantes no leyeron la retroalimentación: no se probó nada.

## Desarrollo

### Qué cuenta como replicación

Nosek y Errington (2020) proponen definirla por su relación con la afirmación: es replicación un estudio en el que cualquier resultado se consideraría evidencia diagnóstica sobre una afirmación previa. La consecuencia es exigente. Si estás dispuesto a decir que un resultado positivo confirma el original y que uno negativo se debe a que tu estudio era diferente, no estás replicando. La discusión sobre qué diferencias importan debe ocurrir antes de conocer el resultado.

### El plan en una página

Brandt et al. (2014) ordenan los ingredientes de una replicación convincente: definir con cuidado el efecto y el método, acercarse al original, tener potencia suficiente, hacer público el procedimiento y evaluar el resultado frente al original. Una versión de trabajo:

| Elemento | Pregunta que responde | Se fija |
|---|---|---|
| Afirmación objetivo | ¿Qué frase del original pongo a prueba? | Antes de pedir materiales |
| Diferencias | ¿En qué no será igual mi estudio? | Antes de recoger |
| Muestra | ¿Cuántos, y con qué justificación? | Antes de recoger |
| Exclusiones | ¿Quién sale y por qué? | Antes de recoger |
| Análisis principal | ¿Qué cifra decide? | Antes de recoger |
| Criterio | ¿Qué diré en cada desenlace? | Antes de recoger |
| Comprobación positiva | ¿Cómo sabré que el procedimiento funcionó? | Antes de recoger |

### Cuántos participantes

Los efectos publicados a partir de muestras pequeñas tienden a estar sobreestimados, en parte porque solo los grandes alcanzaban significación. Dimensionar la réplica con el efecto original suele producir estudios cortos. Dos alternativas habituales son dimensionar para el efecto mínimo de interés o preguntar si el efecto real es tan pequeño que el estudio original no habría tenido capacidad razonable de detectarlo, que es la idea de los «telescopios pequeños» de Simonsohn (2015). En ambos casos la muestra suele ser bastante mayor que la original.

### Las etapas, con sus salidas

```mermaid
flowchart TD
    A[Elegir afirmación objetivo] --> B[Intentar reproducir el análisis original si hay datos]
    B --> C[Solicitar materiales y consultar a autores]
    C --> D[Plan fechado con criterio de evaluación]
    D --> E[Piloto: ¿funciona la comprobación positiva?]
    E -->|No| C
    E -->|Sí| F[Recogida y análisis según plan]
    F --> G[Informe: plan, desviaciones, resultado, intervalo]
    G --> H[Depósito de materiales, datos permitidos y código]
```

El paso B se omite con frecuencia y ahorra meses: si con los datos originales no se reobtiene la tabla, ya tienes un hallazgo y una pregunta para los autores antes de reclutar a nadie.

### Redactar el resultado

Informa la estimación y su intervalo antes que cualquier etiqueta. Di qué valores quedan excluidos y cuáles siguen siendo compatibles. Enumera las diferencias que podrían explicar la discrepancia, incluidas las que te desfavorecen. Separa en una sección aparte, rotulada como exploratoria, todo análisis no planificado, incluida la idea del móvil. Ofrece a los autores originales leer el borrador y deja constancia de su respuesta si la autorizan. Y evita inferir causas de conducta: un resultado discrepante no dice nada sobre la honestidad de nadie.

### Dónde ayuda un asistente y dónde no

Un modelo puede extraer del artículo una lista de decisiones metodológicas no especificadas, redactar el correo de solicitud de materiales para que lo revises o programar el análisis planificado. No puede saber qué se hizo en el laboratorio original si no está escrito, y tenderá a rellenar esos huecos con lo habitual. Cada parámetro que proponga debe llevar su origen: página del original, respuesta de los autores o supuesto tuyo.

## Ejemplo trabajado paso a paso

Todas las cifras son **hipotéticas**.

1. Afirmación objetivo: «la retroalimentación elaborada mejora la puntuación en una prueba de transferencia frente a la retroalimentación de acierto o error».
2. Original ficticio: d = 0,80 con 20 personas por grupo.
3. Calcula su intervalo aproximado, con error estándar `sqrt(2/n + d²/(4n))`: de 0,16 a 1,44.
4. Fija el efecto mínimo de interés: el equipo docente decide que por debajo de 0,40 no compensa rehacer el curso.
5. Dimensiona para 0,40, potencia 80 % y alfa 0,05 bilateral. La aproximación normal da 99 por grupo. Planificas 100.
6. Comprueba con biblioteca estándar:

```python
from math import ceil, sqrt
from statistics import NormalDist

N = NormalDist()

def n_por_grupo(d, potencia=0.80, alfa=0.05):
    return ceil(2 * ((N.inv_cdf(1 - alfa / 2) + N.inv_cdf(potencia)) / d) ** 2)

def intervalo(d, n):
    ee = sqrt(2 / n + d * d / (4 * n))
    z = N.inv_cdf(0.975)
    return d - z * ee, d + z * ee

for d in (0.80, 0.50, 0.40):
    print(f"d={d:.2f}: {n_por_grupo(d)} por grupo")
for etiqueta, d, n in (("original", 0.80, 20), ("replicacion", 0.15, 100)):
    a, b = intervalo(d, n)
    print(f"{etiqueta}: d={d:.2f}, IC95 [{a:.2f}, {b:.2f}]")
```

7. Lee la primera parte de la salida: 25 por grupo para d = 0,80, 63 para 0,50 y 99 para 0,40. Dimensionar con el efecto publicado habría llevado a una muestra cuatro veces menor.
8. Escribe el criterio antes de recoger: si todo el intervalo queda por debajo de 0,40, «no apoyamos un efecto del tamaño que nos interesa»; si queda por encima, «apoyamos la adopción»; si contiene 0,40, «no concluyente».
9. Resultado ficticio: d = 0,15, intervalo de -0,13 a 0,43.
10. Aplica el criterio sin retocarlo. El intervalo contiene 0,40, por poco. El resultado es **no concluyente** según la regla fijada, aunque la estimación puntual sea pequeña.
11. Redacta: «Con 100 personas por grupo estimamos d = 0,15 (IC 95 %: -0,13 a 0,43). El efecto publicado de 0,80 queda fuera del intervalo. No podemos descartar por completo un efecto de 0,40, nuestro mínimo de interés; los valores más compatibles con los datos están por debajo de él».
12. Responde a la coordinadora: no hay una palabra, pero sí una recomendación: no rehacer el curso entero sobre esta base; si se quiere usar la técnica, hacerlo en una unidad y evaluarla.

## Qué sostiene la evidencia y qué no

**Sostiene** que existen marcos explícitos para planificar y evaluar replicaciones (Brandt et al., 2014; Simonsohn, 2015) y que el concepto puede definirse por el carácter diagnóstico del resultado (Nosek y Errington, 2020).

**No sostiene** que una sola replicación establezca que un efecto no existe, ni que una réplica exitosa valide la teoría que lo explica. **No sostiene** que exista una regla única de «éxito»: significación en la misma dirección, inclusión del efecto original en el intervalo y superación de un mínimo de interés pueden dar veredictos distintos sobre los mismos datos.

**Sigue en debate** cuánto debe parecerse una réplica al original cuando el contexto cambia con el tiempo o entre países, y cómo repartir de forma justa el crédito y la carga entre quien produjo el original y quien lo comprueba.

## Ejercicio guiado

Elige un artículo empírico de acceso abierto. Redacta su afirmación objetivo en una frase con localizador y construye la tabla de diferencias de una réplica que tú podrías hacer. Marca cada parámetro que el artículo no especifica.

## Laboratorio aplicado

Ejecuta una replicación de escritorio: un reanálisis planificado sobre datos públicos autorizados o sobre un dataset sintético preparado por otra persona que no te diga cuál es el efecto real. Fija el criterio por escrito, crea el expediente con `paper-init`, ejecuta e informa plan, desviaciones, estimación e intervalo. Rotula que un reanálisis de los mismos datos es reproducción y no replicación con datos nuevos.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Si una replicación no obtiene un resultado significativo, queda demostrado que el efecto original era falso?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B27C05.md).

## Producto de evaluación

Plan de replicación fechado e informe con desviaciones, estimación, intervalo y veredicto según el criterio previo.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Clasifica como reproducción, replicación cercana o replicación conceptual: (a) corres el código de los autores sobre sus datos; (b) usas sus materiales con 150 participantes nuevos de una población parecida; (c) pruebas la misma afirmación con otra tarea y otra medida de aprendizaje.

<details><summary>Solución</summary>

(a) Reproducción: no hay datos nuevos. (b) Replicación cercana, a condición de documentar las diferencias. (c) Replicación conceptual. Nota la asimetría de (c): si falla, es difícil saber si falla la afirmación o la nueva operacionalización, de modo que su resultado negativo diagnostica menos.

</details>

### Ejercicio 2 (intermedio)

Con el criterio del ejemplo trabajado (mínimo de interés 0,40), da el veredicto para tres resultados hipotéticos: (a) intervalo de 0,48 a 0,90; (b) intervalo de -0,05 a 0,31; (c) intervalo de 0,05 a 0,55. Indica en cuál la frase «significativo, luego replicó» llevaría a error.

<details><summary>Solución</summary>

(a) Todo por encima de 0,40: apoya la adopción. (b) Todo por debajo de 0,40: no apoya un efecto del tamaño que interesa. (c) Contiene 0,40: no concluyente. La frase llevaría a error en (c): el intervalo excluye el cero, así que el resultado sería significativo a 0,05, pero es compatible con un efecto de 0,05 que no cambiaría ninguna decisión.

</details>

### Ejercicio 3 (avanzado)

Tu réplica da un nulo. Después descubres que el 60 % de los participantes abrió la retroalimentación menos de dos segundos, y que excluyéndolos el efecto es grande. El plan no incluía ni comprobación positiva ni esa exclusión. Escribe qué informas y qué haces después.

<details><summary>Solución</summary>

Informas primero el análisis planificado, con su nulo. Declaras como desviación del diseño que la manipulación pudo no administrarse, y que faltaba una comprobación positiva. El análisis excluyendo lecturas breves va en sección exploratoria: la exclusión se decidió tras ver los datos y el tiempo de lectura es posterior a la asignación y puede depender de la motivación, así que condicionar en él puede crear el efecto. Después: nuevo plan con comprobación positiva y regla de atención fijadas antes, idealmente con un diseño que garantice la exposición, y muestra nueva. No presentas el efecto grande como rescate del original.

</details>

## Errores frecuentes

1. **Replicar «el paper» en lugar de una afirmación.** Sin objetivo concreto, siempre habrá algún resultado que coincida y otro que no.
2. **Dimensionar con el efecto publicado.** Puede estar inflado, y la réplica nace sin potencia para lo que importa.
3. **Decidir el criterio de éxito al final.** Con varios criterios disponibles, se elige el que da el titular.
4. **Omitir la comprobación positiva.** Un nulo de un procedimiento que no funcionó no informa sobre el efecto.
5. **Buscar el subgrupo que rescata o que hunde.** Es p-hacking en cualquiera de las dos direcciones.
6. **Redactar como juicio sobre las personas.** Desalienta compartir materiales y atribuye algo que los datos no pueden mostrar.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Afirmación objetivo | Tema general | Frase con localizador | Justifica por qué esa y no otra |
| Plan | Posterior a los datos | Fechado, con exclusiones y análisis | Criterio para cada desenlace y comprobación positiva |
| Muestra | Copiada del original | Justificada por efecto de interés | Incluye sensibilidad a otros supuestos |
| Informe | Etiqueta éxito o fracaso | Estimación e intervalo | Desviaciones y análisis exploratorios separados |
| Ética del trato | Acusatorio | Descriptivo | Borrador ofrecido a autores y materiales depositados |

## Fuentes de apoyo

- Brandt, M. J. et al. (2014). *The Replication Recipe: What makes for a convincing replication?* Journal of Experimental Social Psychology. [doi:10.1016/j.jesp.2013.10.005](https://doi.org/10.1016/j.jesp.2013.10.005) — Estructura del plan; leer la lista de ingredientes y preguntas.
- Simonsohn, U. (2015). *Small Telescopes*. Psychological Science. [doi:10.1177/0956797614567341](https://doi.org/10.1177/0956797614567341) — Cómo evaluar y dimensionar réplicas frente a originales pequeños; leer la exposición del enfoque y sus ejemplos.
- Nosek, B. A. y Errington, T. M. (2020). *What is replication?* PLOS Biology. [doi:10.1371/journal.pbio.3000691](https://doi.org/10.1371/journal.pbio.3000691) — Definición diagnóstica usada en el desarrollo; texto breve que conviene leer entero.

## Para seguir

- [B26C01 — Estudio de la ciencia y reproducibilidad](../26-metaciencia-y-transformacion-del-sistema-academico/B26C01-estudio-de-la-ciencia-y-reproducibilidad.md): por qué hacen falta replicaciones.
- [B26C04 — Prácticas cuestionables de investigación](../26-metaciencia-y-transformacion-del-sistema-academico/B26C04-practicas-cuestionables-de-investigacion.md): los riesgos de análisis que también afectan a una réplica.
- [B27C04 — Notebooks y pipelines reproducibles](B27C04-notebooks-y-pipelines-reproducibles.md): la base técnica para reobtener el análisis original.
- [Solución orientativa de B27C05](../../solutions/B27C05.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B27C04 · Notebooks y pipelines reproducibles](B27C04-notebooks-y-pipelines-reproducibles.md) | [Bloque 27](README.md) · [Índice](../INDEX.md) | [B28C01 · Orquestación multiagente y contratos →](../28-agentes-de-investigacion-revision-y-publicacion/B28C01-orquestacion-multiagente-y-contratos.md) |
<!-- /nav -->
