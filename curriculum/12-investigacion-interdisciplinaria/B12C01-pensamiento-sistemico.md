<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11C06 · Presentar en un congreso: póster y ponencia](../11-publicacion-cientifica/B11C06-presentar-en-un-congreso-poster-y-ponencia.md) | [Bloque 12](README.md) · [Índice](../INDEX.md) | [B12C02 · Traducción entre disciplinas →](B12C02-traduccion-entre-disciplinas.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B12C01 — Pensamiento sistémico

Bloque: Investigación interdisciplinaria · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Identificar interacciones, demoras y retroalimentación.

## Concepto y glosario
Un sistema contiene componentes relacionados; un bucle de retroalimentación puede amplificar o compensar cambios.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Una estudiante prepara un examen de certificación y se ha fijado una meta: rendir 70 puntos en los simulacros semanales (números ficticios). Parte en 50. Su regla es sensata: cada semana añade o quita estudio en proporción a lo que le falta o le sobra. El problema es que los resultados de los simulacros le llegan con dos semanas de atraso.

Ve 50 y aprieta. Sigue viendo 50 y aprieta más, porque el esfuerzo de la semana anterior todavía no aparece en el dato. Cuando por fin le llega la noticia de que alcanzó la meta, ya se pasó largamente, está agotada y decide aflojar. Dos semanas después recibe un resultado que la alarma y vuelve a apretar. Su tutora concluye que le falta constancia.

La decisión difícil es de diagnóstico. Si el problema es la persona, la intervención es motivarla o disciplinarla. Si el problema es la estructura, una regla razonable actuando sobre información retrasada, motivarla empeorará la oscilación, y la intervención correcta es acortar la demora o corregir con menos fuerza. Ambas historias producen la misma curva vista desde fuera. El pensamiento sistémico sirve para formular la segunda hipótesis con suficiente precisión como para poder equivocarse.

> 💡 **Ejemplo breve.** Más práctica puede aumentar dominio, pero frustración y fatiga pueden alterar el tiempo efectivo.

![Trayectorias del puntaje con la misma regla de ajuste, sin demora y con dos semanas de demora](../../assets/diagramas/clases/B12C01.svg)

## Conceptos clave en detalle

**Acumulación (stock) y flujo.** Definición: una acumulación es una cantidad que persiste; un flujo es la tasa que la cambia. Definición operacional: si detuvieras el tiempo, la acumulación seguiría teniendo valor y el flujo no. Contraejemplo: «horas de estudio por semana» es un flujo; tratarla como si fuera el dominio alcanzado confunde llenar con estar lleno.

**Bucle de refuerzo.** Definición: cadena causal cerrada que amplifica un cambio inicial. Definición operacional: siguiendo los signos del ciclo, un aumento en una variable termina produciendo más aumento. Contraejemplo: dos variables que crecen juntas por una causa común no forman un bucle.

**Bucle de compensación.** Definición: cadena cerrada que se opone a la desviación respecto de una meta o límite. Definición operacional: existe una brecha y una acción que crece con ella y la reduce. Contraejemplo: un descenso espontáneo por el paso del tiempo, sin referencia a ninguna meta, no es por sí solo compensación.

**Demora.** Definición: intervalo entre una acción y su efecto, o entre un estado y su percepción. Definición operacional: se expresa en unidades de tiempo y se ubica en una flecha concreta. Contraejemplo: «los procesos son lentos» no localiza nada sobre lo que intervenir.

**Factor de confusión.** Definición: variable que influye tanto en la supuesta causa como en el supuesto efecto. Definición operacional: puedes dibujar flechas desde ella hacia ambas. Contraejemplo: la fatiga causada por practicar, que luego reduce el aprendizaje, está en el camino entre práctica y resultado; es un mediador.

**Frontera del sistema.** Definición: decisión sobre qué variables se modelan como internas. Definición operacional: se listan lo endógeno, lo exógeno y lo excluido. Contraejemplo: un mapa que incluye «todo lo que influye» no puede ser contrastado.

## Desarrollo

### Construir un diagrama causal que se pueda discutir

Se empieza por el comportamiento que se quiere explicar, dibujado como curva en el tiempo. Después se nombran pocas variables, como magnitudes que puedan subir o bajar, y se añade cada flecha con un signo y una frase que diga por qué mecanismo. Por último se cierran los bucles y se marcan las demoras.

```mermaid
flowchart LR
    B[Brecha percibida] -->|+| E[Horas de estudio]
    E -->|+| D[Dominio]
    D -->|"- con demora de 2 semanas"| B
    E -->|+| F[Fatiga]
    F -->|-| D
    T[Tiempo disponible] -->|+| E
    T -->|+| D
```

El diagrama contiene un bucle de compensación con demora, un camino por el que más estudio puede reducir el dominio y un factor de confusión: el tiempo disponible podría influir en las horas y, por otras vías, en el dominio.

### Qué añade la demora

Sin demora, corregir la mitad de la brecha cada periodo lleva suavemente a la meta. Con demora, la misma regla actúa sobre un estado que ya no existe y puede sobrepasarla y oscilar. Sterman revisa evidencia experimental y de campo según la cual las personas tienen dificultades persistentes para aprender en sistemas con retroalimentación, acumulaciones y demoras. La consecuencia práctica es desconfiar de la intuición sobre la dinámica y simular, aunque sea en papel.

### Diagrama de bucles y diagrama causal no son lo mismo

Dos tradiciones usan flechas parecidas para fines distintos.

| | Diagrama de bucles | Grafo causal acíclico (DAG) |
|---|---|---|
| Pregunta | ¿Qué estructura genera esta conducta en el tiempo? | ¿Qué debo medir o controlar para estimar un efecto? |
| Ciclos | Son el objeto central | No se permiten; el tiempo se indexa |
| Útil para | Demoras, oscilaciones, efectos no deseados | Confusión, selección, ajuste |
| No resuelve | El tamaño de un efecto causal | La dinámica de largo plazo |

Greenland, Pearl y Robins muestran cómo los diagramas acíclicos ayudan a decidir por qué variables ajustar y por qué ajustar por otras puede introducir sesgo. Elegir la herramienta según la pregunta evita pedirle a un dibujo de bucles una estimación causal.

### De mapa a pregunta comprobable

Un mapa vale por las predicciones que arriesga. De cada bucle se deriva al menos un enunciado de la forma «si el mecanismo es este, al cambiar X debería ocurrir Y en Z semanas, y la explicación rival predice otra cosa». En el caso: acortar la demora entregando resultados el mismo día debería reducir la oscilación; una intervención solo motivacional, no.

### Límites

Los diagramas son persuasivos con independencia de su verdad. Se puede dibujar un bucle convincente para casi cualquier historia, y un modelo de IA generará diez en segundos. Cada flecha es una hipótesis que necesita evidencia propia, y la ausencia de una flecha es otra hipótesis, a menudo más fuerte.

## Ejemplo trabajado paso a paso

Modelo **ficticio** y deliberadamente mínimo.

1. **Regla.** Puntaje de la semana siguiente = puntaje actual + 0,5 × (70 − puntaje percibido). Puntaje inicial: 50.
2. **Sin demora.** El percibido es el actual. Secuencia: 50, 60, 65, 67,5, 68,75. Cada semana se cierra la mitad de la brecha.
3. **Con demora de dos semanas.** El percibido es el de dos semanas antes (50 mientras no haya historia).

| Semana | Puntaje | Percibido | Corrección | Siguiente |
|---:|---:|---:|---:|---:|
| 0 | 50 | 50 | +10 | 60 |
| 1 | 60 | 50 | +10 | 70 |
| 2 | 70 | 50 | +10 | 80 |
| 3 | 80 | 60 | +5 | 85 |
| 4 | 85 | 70 | 0 | 85 |
| 5 | 85 | 80 | −5 | 80 |
| 6 | 80 | 85 | −7,5 | 72,5 |
| 7 | 72,5 | 85 | −7,5 | 65 |

4. **Comprobación en código** (biblioteca estándar).

```python
def simular(demora, pasos=8, meta=70, k=0.5, inicio=50):
    x = [inicio]
    for t in range(pasos):
        percibido = x[max(t - demora, 0)]
        x.append(x[t] + k * (meta - percibido))
    return x

for d in (0, 2):
    print(d, simular(d))
```

La segunda línea impresa es `2 [50, 60.0, 70.0, 80.0, 85.0, 85.0, 80.0, 72.5, 65.0]`, igual a la tabla.

5. **Lectura.** La misma regla, sin ningún cambio de «constancia», llega a 85 y vuelve a caer por debajo de la meta.
6. **Predicciones.** Si el mecanismo es la demora, entregar resultados antes debe reducir el máximo alcanzado. Si es falta de constancia, no tiene por qué.
7. **Límite.** El modelo supone que el esfuerzo se traduce en puntaje de forma inmediata y lineal. Sirve para mostrar un mecanismo posible, no para predecir a una estudiante real.

## Qué sostiene la evidencia y qué no

**Sostiene por construcción** que una regla de ajuste estable sin demora puede sobrepasar su meta y oscilar cuando se le añade demora. Cualquiera puede verificarlo con la tabla.

**Sostiene con respaldo experimental revisado** que a las personas les cuesta razonar sobre acumulaciones, demoras y retroalimentación (Sterman, 1994, y la literatura que discute).

**No sostiene** que una oscilación observada se deba a una demora. Calendarios, estacionalidad o enfermedad pueden producir curvas similares.

**No sostiene** que dibujar un bucle identifique su fuerza o siquiera su existencia. Para eso hacen falta datos o intervención.

## Laboratorio guiado
Dibuja un diagrama causal con supuestos y al menos un factor de confusión.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Explica por qué una flecha no demuestra causalidad.

## Producto evaluable
Mapa de sistema y preguntas comprobables.

## Verificación
- ¿El producto cumple el objetivo «identificar interacciones, demoras y retroalimentación»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica como acumulación o flujo: (a) páginas pendientes de revisar; (b) páginas revisadas por día; (c) confianza de un equipo en su corpus de datos; (d) errores nuevos detectados por semana.

<details><summary>Solución</summary>

(a) Acumulación. (b) Flujo de salida de la anterior. (c) Acumulación, aunque difícil de medir: persiste si se detiene el tiempo. (d) Flujo. Una señal útil es la presencia de «por día» o «por semana», pero el criterio es la prueba de detener el tiempo.

</details>

**Ejercicio 2 (intermedio).** Con la regla del ejemplo, demora de dos semanas e inicio en 50, cambia la fuerza de corrección de 0,5 a 0,25. Calcula a mano los puntajes de las semanas 1 a 5 y compara el comportamiento.

<details><summary>Solución</summary>

Semana 1: 50 + 0,25 × 20 = 55. Semana 2: 55 + 5 = 60 (aún percibe 50). Semana 3: 60 + 5 = 65 (percibe 50). Semana 4: 65 + 0,25 × (70 − 55) = 68,75. Semana 5: 68,75 + 0,25 × (70 − 60) = 71,25. El ascenso es más lento y en la semana 5 el exceso es de 1,25 puntos, frente a 15 con la regla original. Corregir con menos fuerza es una intervención alternativa a acortar la demora.

</details>

**Ejercicio 3 (avanzado).** Un departamento observa que los cursos con más horas de ayudantía tienen peores notas y propone recortarla. Dibuja en palabras dos estructuras causales que produzcan esa correlación con la ayudantía siendo útil, y di qué dato ayudaría a distinguirlas de la hipótesis de que perjudica.

<details><summary>Solución</summary>

Primera: la dificultad del curso causa a la vez más horas asignadas y peores notas (confusión). Segunda: las malas notas de semestres previos disparan la asignación de ayudantía (causalidad inversa; en el tiempo, un bucle de compensación). Datos útiles: notas del mismo curso antes y después de cambios de horas decididos por razones ajenas al rendimiento, o una asignación escalonada. Comparar cursos distintos con más precisión no resuelve ninguno de los dos problemas.

</details>

## Errores frecuentes

1. **Flechas sin mecanismo.** Se conectan variables porque suenan relacionadas. Cada flecha debe admitir la frase «porque…».
2. **Variables que no pueden subir ni bajar.** «La cultura» o «la tecnología» no tienen signo. Se sustituyen por magnitudes.
3. **Confundir mediador con factor de confusión.** Ajustar por un mediador puede borrar parte del efecto que se quería estimar.
4. **Ubicar la causa en el carácter.** Ante una oscilación se culpa a quien decide, sin revisar con qué retraso recibía la información.
5. **Ampliar la frontera sin fin.** Un mapa con sesenta variables explica cualquier resultado y no predice ninguno.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Variables | Temas vagos | Magnitudes con signo | Acumulaciones y flujos distinguidos |
| Bucles | Flechas sueltas | Bucles cerrados e identificados | Demoras localizadas y cuantificadas |
| Confusión | No se considera | Un factor plausible dibujado | Distingue confusión, mediación y causalidad inversa |
| Predicción | El mapa lo explica todo | Una predicción contrastable | Predicción que separa el mapa de una rival |
| Límites | Flechas tratadas como hechos | Supuestos listados | Frontera explícita y flechas ausentes justificadas |

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Fuentes de apoyo

- Sterman, J. D. (1994). *Learning in and about complex systems*. System Dynamics Review. [DOI](https://doi.org/10.1002/sdr.4260100214) — Sostiene el papel de bucles, acumulaciones y demoras y la dificultad de aprender en esos sistemas; lee las secciones sobre barreras al aprendizaje.
- Greenland, S., Pearl, J. y Robins, J. M. (1999). *Causal Diagrams for Epidemiologic Research*. Epidemiology. [DOI](https://doi.org/10.1097/00001648-199901000-00008) — Sostiene la distinción entre confusión y otras estructuras, y el uso de grafos acíclicos; lee la parte sobre confusión.

## Para seguir

- [B12C02 — Traducción entre disciplinas](B12C02-traduccion-entre-disciplinas.md): cuándo una misma estructura puede llevarse de un campo a otro.
- [B12C04 — Síntesis de evidencia entre disciplinas](B12C04-sintesis-de-evidencia-entre-disciplinas.md): cómo reunir evidencia para flechas que estudian comunidades distintas.
- [B11C01 — Escritura científica](../11-publicacion-cientifica/B11C01-escritura-cientifica.md): un ejemplo numérico completo de confusión por rendimiento previo.
- [Solución orientativa de esta clase](../../solutions/B12C01.md). Ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11C06 · Presentar en un congreso: póster y ponencia](../11-publicacion-cientifica/B11C06-presentar-en-un-congreso-poster-y-ponencia.md) | [Bloque 12](README.md) · [Índice](../INDEX.md) | [B12C02 · Traducción entre disciplinas →](B12C02-traduccion-entre-disciplinas.md) |
<!-- /nav -->
