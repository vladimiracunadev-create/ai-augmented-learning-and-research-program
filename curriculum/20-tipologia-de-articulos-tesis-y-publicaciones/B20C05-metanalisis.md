<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B20C04 · Revisión sistemática paso a paso](B20C04-revision-sistematica-paso-a-paso.md) | [Bloque 20](README.md) · [Índice](../INDEX.md) | [B20C06 · Protocolos y registered reports →](B20C06-protocolos-y-registered-reports.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B20C05 — Metaanálisis

Bloque: Tipología de artículos, tesis y publicaciones. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Combinar estimaciones y leer su heterogeneidad. Antes de empezar, escribe qué harías si cinco estudios sobre la misma pregunta dieran cinco cifras distintas y guarda la respuesta para compararla al final.

## Conceptos y definiciones

Un metaanálisis es el paso cuantitativo que puede seguir, o no, a una [revisión sistemática](B20C04-revision-sistematica-paso-a-paso.md). Toma de cada estudio un tamaño de efecto y su incertidumbre, los pondera y devuelve dos cosas: una estimación combinada y una descripción de cuánto discrepan. La segunda suele ser la más importante y la que más se omite.

![Diagrama de bosque con cinco estudios sintéticos, la estimación combinada de efecto fijo y la de efectos aleatorios](../../assets/diagramas/clases/B20C05.svg)

## Caso de apertura

Una fundación (caso ficticio) va a decidir si financia tutorías con IA en veinte liceos. Le presentan una lámina: «cinco estudios, efecto promedio 0,31, funciona». Rodrigo, que debe dar el visto bueno técnico, mira la tabla de origen: un estudio grande informa 0,05, uno pequeño 0,70 y los otros tres quedan en medio.

El promedio simple trata igual a un estudio de 800 estudiantes y a uno de 60. Una media ponderada por precisión daría una cifra menor. Y ninguna de las dos le dice a la fundación qué debería esperar en un liceo concreto, que es donde va a gastar el dinero. Rodrigo tiene que decidir qué número pone en el informe, con qué intervalo y con qué advertencia, sabiendo que la junta leerá una sola línea.

## Conceptos clave en detalle

**1. Tamaño de efecto.** Magnitud de la diferencia o asociación en una escala común. *Definición operacional:* por ejemplo, la diferencia de medias estandarizada d, calculada de la misma forma y con el mismo signo en todos los estudios. *Contraejemplo:* un valor p no es un tamaño de efecto: mezcla magnitud y tamaño muestral.

**2. Error estándar.** Incertidumbre muestral de la estimación de cada estudio. *Definición operacional:* se obtiene del artículo o se deriva de sus datos; determina el peso. *Contraejemplo:* la desviación estándar de los puntajes de los alumnos describe dispersión entre personas, no la precisión del efecto.

**3. Ponderación por varianza inversa.** Regla que da más peso a las estimaciones más precisas. *Definición operacional:* peso = 1/EE² en efecto fijo; 1/(EE² + tau²) en efectos aleatorios. *Contraejemplo:* el promedio simple de los efectos.

**4. Heterogeneidad.** Variación entre estudios mayor que la esperable por muestreo. *Definición operacional:* Q la contrasta, I² expresa qué proporción de la variabilidad observada se le atribuye y tau² la estima en la escala del efecto al cuadrado. *Contraejemplo:* que dos puntos se vean separados en un gráfico, sin mirar sus intervalos.

**5. Intervalo de predicción.** Rango en el que cabría esperar el efecto verdadero en un contexto nuevo similar. *Definición operacional:* incorpora tau² además de la incertidumbre de la media. *Contraejemplo:* el intervalo de confianza de la media, que puede ser estrecho aunque los contextos difieran mucho.

**6. Sesgo de publicación.** Distorsión porque la probabilidad de que un estudio esté disponible depende de su resultado. *Definición operacional:* se sospecha, entre otras señales, por asimetría en un gráfico de embudo; no se diagnostica solo con él. *Contraejemplo:* que todos los estudios sean favorables no prueba sesgo por sí mismo.

## Desarrollo

### Antes de calcular: ¿es combinable?

Tres preguntas, en orden. ¿Miden el mismo constructo? ¿Las comparaciones son equivalentes (tutor frente a nada no es tutor frente a tutor humano)? ¿Son independientes las muestras, o dos artículos informan sobre los mismos alumnos? Un no en cualquiera obliga a separar, corregir o renunciar a combinar. Esta decisión es disciplinar y ninguna biblioteca estadística la toma.

### Los dos modelos

El modelo de efecto fijo estima un único efecto común. El de efectos aleatorios estima la media de una distribución de efectos (Borenstein et al., 2010). El procedimiento clásico para estimar tau² es el de DerSimonian y Laird (1986); hoy existen alternativas que suelen preferirse con pocos estudios, así que declara cuál usas.

| | Efecto fijo | Efectos aleatorios |
|---|---|---|
| Supuesto | Un efecto verdadero | Efectos verdaderos que varían |
| Peso | 1/EE² | 1/(EE² + tau²) |
| Estudio grande | Domina | Pesa menos que antes |
| Intervalo de la media | Más estrecho | Más ancho si tau² > 0 |
| Pregunta que responde | ¿Cuánto es el efecto aquí? | ¿Cuál es el efecto medio entre contextos? |

### Leer I² sin engañarse

Higgins et al. (2003) propusieron I² = (Q − gl)/Q, truncado en cero. Es una proporción: con estudios muy precisos puede ser alta aunque las diferencias sean irrelevantes en la práctica, y con estudios imprecisos puede ser baja aunque los efectos difieran mucho. Léela siempre junto a tau (en unidades del efecto) y al gráfico.

### Un cálculo de veinte líneas

```python
from math import sqrt
d  = [0.05, 0.18, 0.30, 0.34, 0.70]
se = [0.07, 0.10, 0.12, 0.15, 0.26]

def combinar(w):
    m = sum(a * b for a, b in zip(w, d)) / sum(w)
    return m, sqrt(1 / sum(w))

w = [1 / s**2 for s in se]
fijo, ee_f = combinar(w)
Q = sum(a * (b - fijo)**2 for a, b in zip(w, d))
gl = len(d) - 1
C = sum(w) - sum(a * a for a in w) / sum(w)
tau2 = max(0, (Q - gl) / C)
alea, ee_a = combinar([1 / (s**2 + tau2) for s in se])
i2 = max(0, (Q - gl) / Q)

print(f"fijo {fijo:.3f} [{fijo-1.96*ee_f:.3f}, {fijo+1.96*ee_f:.3f}]")
print(f"Q {Q:.2f}  I2 {i2:.1%}  tau2 {tau2:.4f}")
print(f"aleatorio {alea:.3f} [{alea-1.96*ee_a:.3f}, {alea+1.96*ee_a:.3f}]")
```

Solo usa la biblioteca estándar. Es didáctico: para un trabajo real, usa un paquete mantenido y coteja el resultado.

### Sensibilidad y sesgo

Repite el análisis quitando un estudio cada vez, con el otro modelo y sin los trabajos de mayor riesgo de sesgo. Si la conclusión depende de una sola fila, esa es la noticia. Para asimetría, Egger et al. (1997) propusieron una prueba basada en la regresión; con muy pocos estudios tiene poca capacidad de detectar nada, y la asimetría puede tener causas distintas de la publicación selectiva.

## Ejemplo trabajado paso a paso

Los cinco estudios de Rodrigo, **sintéticos**, son los del código.

1. **Promedio simple.** (0,05 + 0,18 + 0,30 + 0,34 + 0,70)/5 = 0,314. Es el «0,31» de la lámina.
2. **Pesos de efecto fijo.** 204,1; 100,0; 69,4; 44,4 y 14,8. El primer estudio aporta 47 % del peso total (432,8).
3. **Estimación fija.** 0,172, con intervalo de 95 % de 0,078 a 0,266.
4. **Heterogeneidad.** Q = 9,56 con 4 grados de libertad. I² = 58,2 %. tau² = 0,0187, es decir, tau ≈ 0,137.
5. **Estimación aleatoria.** 0,236, con intervalo de 95 % de 0,072 a 0,400.
6. **Intervalo de predicción aproximado.** Con t de 3 grados de libertad (3,182): 0,236 ± 3,182·√(0,0187 + 0,084²), donde 0,084 es el error estándar de la media. Resulta aproximadamente de −0,27 a 0,75.
7. **Interpretación.** La media es probablemente positiva y menor que la de la lámina. En un liceo nuevo, con solo cinco estudios y esta dispersión, son compatibles desde un efecto negativo hasta uno grande.
8. **La línea para la junta.** «Cinco estudios sugieren un efecto medio pequeño (0,24; IC 95 %: 0,07 a 0,40), con variación importante entre contextos; recomendamos financiar primero un piloto evaluado en cinco liceos».

## Qué sostiene la evidencia y qué no

**Se sostiene:** que la ponderación por varianza inversa y la distinción entre efectos fijos y aleatorios son métodos establecidos, con propiedades conocidas bajo sus supuestos.

**Se sostiene con condiciones:** que la estimación combinada informe sobre la realidad. Requiere estudios comparables, independientes, razonablemente libres de sesgo y no seleccionados por su resultado.

**No se sostiene:** que un umbral de I² autorice o prohíba combinar, que la prueba de Egger demuestre o descarte sesgo de publicación, ni que un metaanálisis sea evidencia fuerte por el solo hecho de serlo.

**Queda abierto:** cómo sintetizar evidencia sobre tecnologías que cambian más rápido que el ciclo de publicación: dos estudios sobre «un tutor con IA» pueden haber evaluado sistemas muy distintos.

## Práctica y laboratorio

Ejecuta el código de la clase y comprueba las cifras del ejemplo. Después: (1) elimina cada estudio por turno y tabula la media aleatoria; (2) duplica el error estándar del primer estudio y explica qué cambia; (3) escribe un párrafo de resultados de no más de 80 palabras que incluya magnitud, intervalo y heterogeneidad, y otro con la línea que leería alguien sin formación estadística. Guarda código, salida y fecha.

## Ejercicios graduados

**Ejercicio 1 (básico).** Dos estudios tienen EE de 0,05 y 0,15. ¿Cuántas veces más pesa el primero en un modelo de efecto fijo?

<details><summary>Solución</summary>

El peso es 1/EE²: 400 frente a 44,4. Pesa 9 veces más, porque su error estándar es la tercera parte y el peso depende del cuadrado.

</details>

**Ejercicio 2 (intermedio).** Un análisis informa Q = 6,0 con 7 estudios. Calcula I² e indica qué concluirías y qué no.

<details><summary>Solución</summary>

Los grados de libertad son 6, así que (Q − gl)/Q = 0 e I² = 0 %. Se puede decir que la variación observada no supera la esperable por muestreo. No se puede concluir que los efectos verdaderos sean idénticos: con pocos estudios o poco precisos, I² = 0 % es compatible con heterogeneidad real.

</details>

**Ejercicio 3 (avanzado).** Te entregan un metaanálisis de 9 estudios en el que 3 provienen del mismo proyecto y comparten un grupo control. Explica el problema y da dos soluciones defendibles.

<details><summary>Solución</summary>

Las tres estimaciones no son independientes: el grupo control se cuenta tres veces, su error se comparte y el proyecto recibe peso de más, con intervalos demasiado estrechos. Soluciones: combinar antes los tres brazos en una sola comparación por proyecto, o usar un modelo que represente la dependencia (multinivel o con errores estándar robustos por conglomerado). Dividir el tamaño del control entre los tres es una aproximación a veces usada. En cualquier caso, se declara y se añade un análisis de sensibilidad.

</details>

## Autonomía y transferencia

Sin IA, responde: un metaanálisis informa un efecto medio positivo con intervalo de confianza que excluye el cero. ¿Autoriza eso a prometer a una escuela concreta que la intervención le va a funcionar?

Justifica con un dibujo de dos o tres estudios inventados. Consulta la solución solo después del intento.

## Producto de evaluación

Informe de síntesis con decisión de combinabilidad, tabla de efectos, estimación con intervalo, heterogeneidad, un análisis de sensibilidad y código ejecutable.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. El resultado no constituye acreditación oficial.

## Errores frecuentes

- **Promediar sin ponderar.** Da a un estudio diminuto la misma voz que a uno grande.
- **Elegir el modelo por el resultado.** El modelo se decide por el supuesto, antes de ver cuál favorece.
- **Informar solo la media.** Oculta que los contextos pueden diferir en signo. Añade heterogeneidad y, si procede, intervalo de predicción.
- **Contar dos veces a las mismas personas.** Publicaciones múltiples de un estudio inflan la precisión.
- **Aceptar efectos extraídos por IA sin cotejo.** Un signo invertido o un EE confundido con una desviación estándar cambia todo el análisis.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Combinabilidad | Se asume | Justificada | Incluye dependencia entre muestras |
| Cálculo | Sin trazabilidad | Reproducible | Cotejado con una segunda herramienta |
| Heterogeneidad | Omitida | I² y tau² interpretados | Añade intervalo de predicción |
| Sensibilidad | Ausente | Un análisis | Identifica la fila de la que depende la conclusión |
| Comunicación | Solo un número | Magnitud e intervalo | Línea de decisión fiel a la incertidumbre |

## Fuentes de apoyo

- Borenstein, Hedges, Higgins y Rothstein (2010). *A basic introduction to fixed-effect and random-effects models for meta-analysis*. Research Synthesis Methods. [doi:10.1002/jrsm.12](https://doi.org/10.1002/jrsm.12) — Sostiene la sección de los dos modelos; léelo completo.
- DerSimonian y Laird (1986). *Meta-analysis in clinical trials*. Controlled Clinical Trials. [doi:10.1016/0197-2456(86)90046-2](https://doi.org/10.1016/0197-2456(86)90046-2) — Origen del estimador de tau² usado en el código.
- Higgins, Thompson, Deeks y Altman (2003). *Measuring inconsistency in meta-analyses*. BMJ. [doi:10.1136/bmj.327.7414.557](https://doi.org/10.1136/bmj.327.7414.557) — Definición e interpretación de I².
- Egger, Davey Smith, Schneider y Minder (1997). *Bias in meta-analysis detected by a simple, graphical test*. BMJ. [doi:10.1136/bmj.315.7109.629](https://doi.org/10.1136/bmj.315.7109.629) — Asimetría del embudo; lee también sus explicaciones alternativas.

## Para seguir

- [B20C06 — Protocolos y registered reports](B20C06-protocolos-y-registered-reports.md): una respuesta de diseño al sesgo de publicación.
- [B20C04 — Revisión sistemática paso a paso](B20C04-revision-sistematica-paso-a-paso.md): de dónde salen las filas del análisis.
- [B04C03 — Diseño y análisis de investigación](../04-metodologia-cientifica/B04C03-diseno-y-analisis-de-investigacion.md): la base de diseño de cada estudio incluido.
- [B26C01 — Estudio de la ciencia y reproducibilidad](../26-metaciencia-y-transformacion-del-sistema-academico/B26C01-estudio-de-la-ciencia-y-reproducibilidad.md): el problema visto desde la metaciencia.
- [Solución orientativa de B20C05](../../solutions/B20C05.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B20C04 · Revisión sistemática paso a paso](B20C04-revision-sistematica-paso-a-paso.md) | [Bloque 20](README.md) · [Índice](../INDEX.md) | [B20C06 · Protocolos y registered reports →](B20C06-protocolos-y-registered-reports.md) |
<!-- /nav -->
