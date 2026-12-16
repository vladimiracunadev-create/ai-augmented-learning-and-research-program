<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 7 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C06 · Métodos cualitativos y mixtos](B04C06-metodos-cualitativos-y-mixtos.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B05C01 · Roles y orquestación humana →](../05-agentes-e-ia/B05C01-roles-y-orquestacion-humana.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B04C07 — Muestreo y potencia

Bloque: Metodología científica · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Justificar a quién se observa y cuántos casos bastan.

## Concepto y glosario
Muestrear es decidir qué unidades de una población se observan. La potencia estadística es la probabilidad de que un contraste detecte un efecto de cierto tamaño si ese efecto existe, dados el tamaño de muestra, el nivel de significación y el diseño.

**En palabras sencillas:** a quién preguntas decide de quién puedes hablar; a cuántos preguntas decide qué diferencias puedes distinguir del azar.

![Barras del tamaño de muestra por grupo: 25, 63 y 252 personas para efectos de 0,8, 0,5 y 0,25 desviaciones típicas](../../assets/diagramas/clases/B04C07.svg)

## Caso de apertura

Un doctorando quiere comparar dos formas de retroalimentación con IA. Puede conseguir 40 estudiantes, 20 por grupo, todos de su propia sección. Su director le dice que «con 30 ya se puede»; una compañera le dice que sin 500 no vale la pena.

Ninguno de los dos ha preguntado qué diferencia le importaría detectar. Si la nueva retroalimentación mejorara la nota en 0,8 desviaciones típicas, sus 40 estudiantes darían una oportunidad razonable de verlo. Si la mejora plausible es de 0,25, con 40 estudiantes lo más probable es un resultado no significativo aunque el efecto sea real, y un resultado significativo, si sale, tenderá a exagerarlo.

Tiene tres salidas: ejecutar igual y confiar; ampliar a cuatro secciones, lo que le cuesta un semestre; o cambiar la pregunta a una que sus 40 casos sí puedan contestar, como describir qué errores corrige cada modalidad. Para elegir necesita hacer una cuenta que toma diez minutos y que casi nunca se hace antes.

## Conceptos clave en detalle

**Población objetivo y marco muestral.** La primera es el conjunto del que se quiere hablar; el segundo, la lista o procedimiento por el que realmente se accede a unidades. *Definición operacional:* ambas están escritas y se nombra quién está en la primera y no en el segundo. *Contraejemplo:* querer hablar de «estudiantes universitarios» con la lista de inscritos a un curso optativo de IA.

**Muestreo probabilístico.** Selección en la que cada unidad del marco tiene una probabilidad conocida y positiva de entrar. *Definición operacional:* puedes reproducir el sorteo. *Contraejemplo:* un formulario abierto en redes sociales, por muchas respuestas que reciba.

**Tamaño del efecto mínimo de interés.** La menor diferencia que cambiaría una decisión o una conclusión. *Definición operacional:* se expresa en unidades del resultado o estandarizada, con una justificación sustantiva. *Contraejemplo:* tomar el efecto que obtuvo un piloto de ocho personas.

**Potencia.** Probabilidad de rechazar la hipótesis nula cuando el efecto verdadero tiene el valor supuesto. *Definición operacional:* se calcula antes, fijando efecto, alfa, diseño y n. *Contraejemplo:* la «potencia observada» calculada después con el efecto estimado, que solo reexpresa el valor p.

**Unidad de asignación.** Lo que se asigna a una condición. *Definición operacional:* si se sortean cursos enteros, la unidad es el curso, aunque se midan personas. *Contraejemplo:* contar 120 observaciones independientes cuando son 4 aulas de 30.

**Suficiencia informativa.** En estudios cualitativos, grado en que el material disponible permite sostener el análisis propuesto. *Definición operacional:* se argumenta con la amplitud de la pregunta, la especificidad de los casos y la calidad del material, y se revisa durante el estudio. *Contraejemplo:* «12 entrevistas porque es el número habitual».

## Desarrollo

### Primero a quién, después cuántos

Una muestra grande del marco equivocado da una respuesta precisa sobre la población equivocada. Por eso el orden de decisiones es fijo: población, marco, mecanismo de selección, no respuesta esperada y, solo entonces, tamaño.

| Procedimiento | Sirve para | Cuidado |
|---|---|---|
| Aleatorio simple | Estimar en la población del marco | Requiere la lista |
| Estratificado | Asegurar presencia de grupos relevantes | Ponderar si las fracciones difieren |
| Por conglomerados | Abaratar (aulas, escuelas) | Los casos de un conglomerado se parecen: se necesita más n |
| Por conveniencia | Pilotos, desarrollo de instrumentos | No autoriza generalizar por sí solo |
| Intencional | Estudios cualitativos, casos informativos | Declarar el criterio y quién falta |

### La cuenta de potencia

Para comparar dos medias con grupos iguales, una aproximación normal da el tamaño por grupo como n ≈ 2·((z₁₋α/₂ + z_potencia)/d)², donde d es la diferencia en desviaciones típicas. Cabe en seis líneas:

```python
from math import ceil
from statistics import NormalDist
z = NormalDist().inv_cdf
def n_por_grupo(d, alfa=0.05, potencia=0.80):
    return ceil(2 * ((z(1 - alfa / 2) + z(potencia)) / d) ** 2)
for d in (0.8, 0.5, 0.25):
    print(d, n_por_grupo(d))
```

Imprime `0.8 25`, `0.5 63` y `0.25 252`. El tamaño depende del cuadrado inverso del efecto: detectar la mitad de efecto cuesta unas cuatro veces más personas. Las etiquetas de «grande» o «mediano» para valores como 0,8 o 0,5 proceden de convenciones popularizadas por Cohen (1992) y no sustituyen el juicio sobre qué importa en tu problema. La fórmula es una aproximación; un cálculo con distribución t da valores algo mayores en muestras pequeñas.

### Qué pasa cuando falta potencia

El daño no es solo perder efectos reales. Cuando la potencia es baja, los resultados que cruzan el umbral de significación tienden a ser aquellos en que el azar infló la estimación, y una proporción mayor de los hallazgos significativos puede ser falsa. Button et al. (2013) desarrollan ese argumento y lo documentan para la literatura en neurociencia. La consecuencia práctica: un «hallazgo» llamativo de un estudio pequeño merece *menos* confianza en su magnitud.

### Conglomerados y otras formas de tener menos n del que parece

Si los casos se agrupan, el tamaño efectivo se reduce aproximadamente por el efecto de diseño 1 + (m − 1)·ρ, con m personas por grupo y ρ la correlación intraclase. Con 30 estudiantes por aula y ρ = 0,10, el factor es 3,9: 300 estudiantes en 10 aulas informan como unos 77 independientes, y con tan pocos conglomerados harían falta además métodos específicos.

### Cuando no puedes llegar al n

Lakens (2022) ordena varias justificaciones legítimas del tamaño: medir casi toda la población, restricciones de recursos, precisión deseada, análisis de potencia, heurísticas o incluso ninguna justificación declarada como tal. Si tu límite son los recursos, dilo y reporta qué efectos podrías detectar con ellos.

```mermaid
flowchart TD
    A[Efecto mínimo de interés] --> B[Calcular n requerido]
    B --> C{¿Es alcanzable?}
    C -->|Sí| D[Ejecutar y sumar margen por abandono]
    C -->|No| E{¿Se puede cambiar el diseño?}
    E -->|Medidas repetidas o mejor instrumento| B
    E -->|No| F[Cambiar la pregunta o declarar estudio piloto]
```

## Ejemplo trabajado paso a paso

El caso de apertura, con supuestos **ficticios**.

1. **Efecto mínimo.** La facultad solo cambiaría de herramienta por una mejora de 4 puntos sobre 100. La desviación típica histórica del examen es 16. Entonces d = 4/16 = 0,25.
2. **Tamaño requerido.** Con alfa 0,05 bilateral y potencia 0,80, la función da 252 por grupo: 504 personas.
3. **Abandono.** Se espera perder el 15 %. Para terminar con 504 hay que reclutar 504/0,85 ≈ 592,9, es decir, 593.
4. **Disponible.** 40 personas. Faltan más de diez veces.
5. **Qué detectarían esos 40.** Despejando, con 20 por grupo el efecto detectable con potencia 0,80 es d ≈ (1,96 + 0,84)·√(2/20) ≈ 2,80·0,316 ≈ 0,89, unos 14 puntos de examen.
6. **Interpretar.** El estudio solo sería sensible a un efecto unas tres veces y media mayor que el que interesa. Un resultado nulo no diría nada útil sobre los 4 puntos.
7. **Decidir.** Se reformula como piloto: estimar tasas de participación y abandono, probar la pauta de calificación y describir tipos de error corregidos. No se reportará un contraste de eficacia.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** la relación matemática entre efecto, ruido, tamaño y potencia, y que la agrupación de casos reduce la información disponible.

**Sostiene con evidencia empírica en campos concretos** que la baja potencia ha sido frecuente y que compromete la fiabilidad de los hallazgos (Button et al., 2013, para neurociencia). El grado en otros campos se evalúa aparte.

**Es materia de decisión sustantiva** qué efecto mínimo importa y qué riesgos de error se aceptan. Alfa 0,05 y potencia 0,80 son convenciones.

**No sostiene** que exista un número mágico de participantes, que un estudio pequeño carezca siempre de valor ni que un n grande arregle un marco muestral sesgado.

## Laboratorio guiado
Toma la pregunta que operacionalizaste en B04C01.

1. Escribe población objetivo, marco muestral y tres tipos de persona que quedan fuera.
2. Fija el efecto mínimo de interés en unidades reales y justifícalo en dos frases.
3. Calcula n con el código de la clase para ese efecto, para la mitad y para el doble.
4. Ajusta por un abandono plausible y, si hay aulas o equipos, por efecto de diseño.
5. Decide: ejecutar, rediseñar o degradar a piloto. Si pides ayuda a una IA con la fórmula, comprueba el resultado ejecutándolo.

## Autonomía y transferencia
Sin IA: una app de idiomas encuesta a 50.000 usuarios activos y concluye que el 92 % de las personas que estudian con ella mejora su nivel. Explica por qué el tamaño no rescata la conclusión y propone un muestreo y un resultado que sí permitirían decir algo.

## Producto evaluable
Justificación muestral de una página: población, marco, selección, efecto mínimo, cálculo reproducible, ajustes y decisión.

## Verificación
- ¿Se distingue a quién se observa de a quién se quiere describir?
- ¿El efecto mínimo tiene una razón sustantiva?
- ¿El cálculo puede repetirlo otra persona?
- ¿Las conclusiones previstas caben en lo que la muestra permite?

## Ejercicios graduados

**Ejercicio 1 (básico).** Identifica población objetivo, marco y principal ausencia: se quiere conocer el uso de IA por el profesorado de un país y se envía un cuestionario a la lista de correo de una asociación de tecnología educativa.

<details><summary>Solución</summary>

Población objetivo: profesorado del país. Marco: personas suscritas a esa lista. Ausencia principal: docentes sin interés particular en tecnología, que probablemente usan menos IA. El sesgo previsible es hacia arriba y aumentar las respuestas dentro de la lista no lo corrige.

</details>

**Ejercicio 2 (intermedio).** Quieres detectar una reducción de 6 minutos en el tiempo de resolución de un problema; la desviación típica es 12 minutos. Con alfa 0,05 bilateral y potencia 0,80, ¿cuántas personas por grupo? ¿Cuántas hay que reclutar en total si esperas perder el 10 %?

<details><summary>Solución</summary>

d = 6/12 = 0,5, que da 63 por grupo, 126 en total. Con 10 % de pérdida: 126/0,90 = 140 reclutadas. Conviene preguntarse además si la pérdida será igual en ambos grupos; si no, el problema deja de ser solo de tamaño.

</details>

**Ejercicio 3 (avanzado).** Dispones de 12 aulas de 25 estudiantes para sortear por aulas completas. Con ρ = 0,15, calcula el efecto de diseño y el tamaño efectivo. Después decide qué es preferible: duplicar los estudiantes por aula o duplicar el número de aulas.

<details><summary>Solución</summary>

Efecto de diseño: 1 + 24·0,15 = 4,6. Tamaño efectivo: 300/4,6 ≈ 65. Duplicar estudiantes por aula (12 aulas de 50): factor 1 + 49·0,15 = 8,35 y 600/8,35 ≈ 72. Duplicar aulas (24 de 25): factor 4,6 y 600/4,6 ≈ 130. Con el mismo número de personas, más aulas aporta casi el doble de información. La aproximación supone aulas de igual tamaño y ρ conocido.

</details>

## Errores frecuentes

- **Calcular n antes de definir la población.** Se optimiza la precisión de una respuesta sobre quién sabe quién.
- **Usar el efecto del piloto como efecto esperado.** Con pocos casos esa estimación es muy inestable y suele llevar a subdimensionar.
- **Calcular potencia después del resultado.** La potencia observada no añade información al valor p y no explica un nulo.
- **Contar personas cuando se asignaron aulas.** Infla el tamaño efectivo y produce intervalos engañosamente estrechos.
- **Seguir reclutando hasta que sale significativo.** Sin un diseño secuencial planificado, eleva la tasa de falsos positivos.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Población y marco | No se distinguen | Ambos definidos | Estima la dirección del sesgo de cobertura |
| Efecto mínimo | Convención sin justificar | Razón sustantiva | Contrastado con quien tomará la decisión |
| Cálculo | Número sin origen | Reproducible | Análisis de sensibilidad con varios efectos |
| Ajustes | Ninguno | Abandono considerado | Conglomerados y pérdida diferencial tratados |
| Decisión | Ejecutar por defecto | Coherente con el cálculo | Reformula la pregunta cuando el n no alcanza |

## Fuentes de apoyo

- Lakens, D. (2022). *Sample Size Justification*. Collabra: Psychology. [DOI](https://doi.org/10.1525/collabra.33267) — Sostiene las formas legítimas de justificar el tamaño; lee la clasificación inicial y la parte sobre efecto mínimo de interés.
- Button, K. S. et al. (2013). *Power failure: why small sample size undermines the reliability of neuroscience*. Nature Reviews Neuroscience. [DOI](https://doi.org/10.1038/nrn3475) — Respalda la sección sobre consecuencias de la baja potencia; lee la explicación de la inflación de efectos.
- Cohen, J. (1992). *A power primer*. Psychological Bulletin. [DOI](https://doi.org/10.1037/0033-2909.112.1.155) — Respalda la mecánica básica y el origen de las convenciones de tamaño; texto breve, se lee entero.

## Para seguir

- Antes: [B04C04 · Validez y amenazas a la inferencia](B04C04-validez-y-amenazas-a-la-inferencia.md) y [B04C05 · Inferencia causal](B04C05-inferencia-causal.md).
- Después: [B05C05 · Evaluar un modelo para tu tarea](../05-agentes-e-ia/B05C05-evaluar-un-modelo-para-tu-tarea.md), donde la misma pregunta se aplica a casos de prueba, y [B07C02 · Estadística descriptiva e incertidumbre](../07-laboratorios/B07C02-estadistica-descriptiva-e-incertidumbre.md).
- Solución orientativa: [B04C07](../../solutions/B04C07.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 7 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C06 · Métodos cualitativos y mixtos](B04C06-metodos-cualitativos-y-mixtos.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B05C01 · Roles y orquestación humana →](../05-agentes-e-ia/B05C01-roles-y-orquestacion-humana.md) |
<!-- /nav -->
