<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B25C04 · Manipulación de métricas](../25-metricas-bibliometricas-citas-e-indice-h/B25C04-manipulacion-de-metricas.md) | [Bloque 26](README.md) · [Índice](../INDEX.md) | [B26C02 · Disrupción, acceso y nuevas barreras →](B26C02-disrupcion-acceso-y-nuevas-barreras.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B26C01 — Estudio de la ciencia y reproducibilidad

Bloque: Metaciencia y transformación del sistema académico. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Analizar científicamente la producción de ciencia. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Metaciencia: estudia cómo se produce, valida y comunica conocimiento. Sesgo de publicación: difusión desigual de resultados según resultados o preferencias.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un conjunto de artículos positivos puede ocultar experimentos nulos. Pre-registro y reporte de resultados negativos ayudan a examinar el problema.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Tres literaturas sintéticas con las mismas 1.000 pruebas: la proporción visible de positivos pasa de 9,5 a 100 por ciento al dejar de publicar nulos](../../assets/diagramas/clases/B26C01.svg)

## Caso de apertura

Coordinas un seminario y debes decidir si el grupo dedicará el semestre a extender una técnica de estudio que «funciona»: encontraste doce artículos y los doce informan mejoras. Una integrante encontró, además, dos tesis depositadas en repositorios universitarios que probaron algo parecido y no observaron diferencia (todo el caso es ficticio). El grupo se divide. Unos dicen que doce contra dos es contundente. Otros responden que no sabéis cuántos intentos hubo para producir esos doce artículos, y que sin ese denominador el doce no significa nada.

La decisión difícil no es elegir un bando. Si descartas la técnica puedes abandonar algo útil; si construyes sobre ella puedes invertir meses en un efecto que no existe; si propones replicar primero, gastas el semestre en un trabajo que da menos visibilidad. Esta clase te da herramientas para argumentar esa elección: qué proceso generó los artículos que ves, qué significaría reproducir cada uno y qué comprobación barata cambiaría más tu opinión.

## Conceptos clave en detalle

**Reproducibilidad computacional.** *Definición:* obtener los mismos resultados con los mismos datos y el mismo procedimiento de análisis. *Definición operacional:* una persona ajena parte del paquete entregado, ejecuta las instrucciones escritas y obtiene las cifras declaradas dentro de una tolerancia fijada de antemano. *Contraejemplo:* el autor vuelve a correr su cuaderno en su propio equipo y coincide; eso no prueba que el paquete contenga lo necesario.

**Replicación.** *Definición:* someter la misma afirmación a datos nuevos. *Definición operacional:* se recogen observaciones independientes con un protocolo cuya correspondencia con el original está descrita, y se declara antes qué resultado contaría como apoyo. *Contraejemplo:* reanalizar el CSV original con otro lenguaje es reproducción o verificación, porque los datos no son nuevos. La terminología varía entre disciplinas: define el término en tu texto.

**Robustez analítica.** *Definición:* estabilidad de la conclusión ante decisiones de análisis razonables. *Definición operacional:* se enumeran las variantes defendibles (exclusiones, covariables, transformación) y se informa en cuántas se mantiene el signo y la magnitud relevante. *Contraejemplo:* probar veinte variantes y mostrar solo la favorable usa la misma maquinaria para lo contrario.

**Sesgo de publicación.** *Definición:* la probabilidad de que un estudio sea visible depende de su resultado. *Definición operacional:* comparar un universo de estudios conocido antes de sus resultados (registros, convocatorias, solicitudes) con los que terminaron publicados, por tipo de resultado. *Contraejemplo:* que haya pocos artículos sobre un tema no es, por sí solo, sesgo de publicación; quizá nadie lo estudió.

**Análisis confirmatorio y exploratorio.** *Definición:* el primero contrasta una predicción fijada antes de ver los datos; el segundo genera hipótesis a partir de ellos. *Definición operacional:* existe un documento fechado, anterior al acceso a los resultados, que contiene variable, comparación y regla de decisión. *Contraejemplo:* una hipótesis redactada en la introducción después de encontrar la correlación es exploratoria, aunque esté escrita en futuro.

**Valor predictivo positivo de una literatura.** *Definición:* proporción de hallazgos positivos que corresponden a efectos reales. *Definición operacional:* verdaderos positivos dividido entre todos los positivos, bajo supuestos explícitos de proporción de hipótesis verdaderas, potencia y tasa de falsos positivos. *Contraejemplo:* el nivel alfa de 0,05 no es esa proporción; alfa se calcula condicionando en que la hipótesis es falsa.

## Desarrollo

### Qué hace la metaciencia como disciplina empírica

La metaciencia trata el sistema de investigación como objeto de estudio: formula preguntas sobre artículos, revisores, financiadores o incentivos, y las responde con diseños que también pueden fallar. Puede ser descriptiva (cuántos artículos de una muestra comparten código), explicativa (qué condiciones se asocian con que un resultado replique) o de intervención (qué ocurre si una revista exige datos). Cada nivel pide evidencia distinta. Encontrar que los artículos con datos abiertos se citan más no permite concluir que abrir los datos cause citas: quien abre sus datos puede diferir en muchas otras cosas.

### El mecanismo de selección

El sesgo de publicación no necesita fraude. Basta con que varias decisiones pequeñas dependan del resultado: el autor no redacta el nulo, el revisor lo encuentra poco interesante, el editor lo rechaza, el buscador lo ordena más abajo. Franco, Malhotra y Simonovits (2014) pudieron examinar este problema porque contaban con un conjunto de experimentos conocidos antes de su publicación, y encontraron que los resultados nulos tenían menos probabilidad de redactarse y de publicarse. El diseño importa tanto como el hallazgo: desde la literatura publicada sola, el denominador es invisible.

```mermaid
flowchart LR
    A[Estudios iniciados] --> B{¿Resultado llamativo?}
    B -->|Sí| C[Se redacta]
    B -->|No| D[Archivo del autor]
    C --> E{¿Acepta el canal?}
    E -->|Sí| F[Literatura visible]
    E -->|No| D
    F --> G[Revisión de literatura]
    D -.->|invisible| G
```

### Grados de comprobación

| Comprobación | Qué repite | Qué puede descubrir | Qué no puede descubrir |
|---|---|---|---|
| Reejecución | Datos y código | Archivos faltantes, errores de entorno | Que el código haga algo equivocado |
| Reimplementación | Datos, no el código | Errores de programación, ambigüedad del método | Datos mal recogidos |
| Robustez | Datos, variando decisiones | Dependencia de elecciones analíticas | Confusores no medidos |
| Replicación | Pregunta, con datos nuevos | Falsos positivos, dependencia de la muestra | Que la teoría sea la explicación correcta |
| Prueba con predicción rival | Nada: diseña otro caso | Explicaciones alternativas | Todas las alternativas posibles |

Lee la tabla de arriba abajo: el coste suele crecer y también cambia la clase de error detectable. Ninguna fila sustituye a las demás.

### Prácticas correctoras y sus límites

El preregistro separa predicción y posdicción (Nosek et al., 2018), pero no garantiza que la predicción sea interesante, que la medida sea válida ni que alguien compare el plan con el artículo final. Los informes registrados trasladan la decisión editorial a antes de conocer el resultado, y encajan mal con trabajo genuinamente exploratorio. Compartir código permite reejecutar, pero un código compartido puede contener un error conceptual perfectamente reproducible. Por eso conviene preguntar de cada práctica qué modo de fallo ataca y cuál deja intacto, en lugar de sumarlas como sellos de calidad.

## Ejemplo trabajado paso a paso

Construimos una literatura **sintética** para ver qué hace la selección. Los parámetros son inventados.

1. Se prueban 1.000 hipótesis. El 10 % es verdadero: 100 verdaderas y 900 falsas.
2. La potencia es 0,50: se detectan 50 efectos reales y se pierden 50.
3. La tasa de falsos positivos es 0,05: de las 900 falsas salen 45 positivos.
4. Hay, por tanto, 95 positivos y 905 nulos. El valor predictivo positivo es 50/95 = 52,6 %.
5. Si se publica todo, el lector ve 1.000 estudios y un 9,5 % de positivos.
6. Si se publica todo positivo y solo el 10 % de los nulos, ve 95 + 90,5 = 185,5 estudios esperados, con 51,2 % de positivos.
7. Si no se publica ningún nulo, ve 95 estudios y un 100 % de positivos.

El cálculo se puede comprobar con este script de biblioteca estándar:

```python
def literatura(n=1000, verdaderas=0.10, potencia=0.50, alfa=0.05, publica_nulos=0.10):
    v = n * verdaderas
    f = n - v
    vp, fp = v * potencia, f * alfa
    nulos = n - vp - fp
    publicados = vp + fp + nulos * publica_nulos
    return vp, fp, nulos, publicados, vp / (vp + fp), (vp + fp) / publicados

for q in (1.0, 0.10, 0.0):
    vp, fp, nulos, pub, vpp, frac = literatura(publica_nulos=q)
    print(f"nulos publicados {q:4.0%}: {pub:6.1f} estudios, "
          f"{frac:6.1%} positivos, VPP {vpp:5.1%}")
```

8. Interpreta. En los tres mundos el valor predictivo de un positivo es el mismo, 52,6 %. Lo que cambia es la impresión del lector: en el tercero todo lo visible «funciona» y aproximadamente la mitad es falso. La selección no creó los falsos positivos; eliminó la información que permitía sospecharlos.
9. Vuelve al seminario. Doce artículos positivos son compatibles con los tres mundos. La comprobación que más cambia tu opinión no es leer un decimotercer positivo, sino buscar el denominador: registros, tesis, preprints y contacto con grupos que lo intentaron.

## Qué sostiene la evidencia y qué no

**Sostiene** que en algunos campos una parte considerable de hallazgos publicados no se ha replicado con la misma fuerza: el proyecto coordinado por la Open Science Collaboration (2015) en psicología es el caso de referencia. **Sostiene** que la publicación selectiva según el resultado existe y se ha medido con denominadores conocidos.

**No sostiene** trasladar una tasa de replicación de un campo, una década o una muestra de revistas a «la ciencia» en general. **No sostiene** que un fallo de replicación pruebe fraude o incompetencia: caben variación real del efecto, diferencias de protocolo y azar. El argumento de Ioannidis (2005) es un modelo que muestra qué se sigue de ciertos supuestos; no es una medición del porcentaje de artículos falsos.

**Sigue abierto** cuánto mejora cada reforma la verdad de los resultados, y no solo el cumplimiento de la reforma. Es más fácil contar artículos preregistrados que demostrar que sus conclusiones envejecen mejor.

## Ejercicio guiado

Diseña una revisión de prácticas de reproducibilidad en proyectos abiertos con criterios previos y datos autorizados.

## Laboratorio aplicado

Separa descubrimientos exploratorios de pruebas confirmatorias; registra protocolo y cambios antes de interpretar datos.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Reproducir un cálculo confirma causalidad o teoría?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B26C01.md).

## Producto de evaluación

Protocolo de metainvestigación.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Clasifica cada situación como reejecución, reimplementación, robustez o replicación: (a) descargas el repositorio de un artículo y corres `make`; (b) lees solo la sección de métodos y escribes tú el análisis sobre los datos originales; (c) repites la encuesta en otra ciudad; (d) rehaces el análisis excluyendo y sin excluir valores extremos.

<details><summary>Solución</summary>

(a) Reejecución. (b) Reimplementación. (c) Replicación, con una pregunta adicional de generalización porque cambia la población: un resultado distinto puede deberse a la ciudad. (d) Robustez. El criterio para clasificar es preguntar qué se mantiene fijo (datos, código, pregunta) y qué se renueva.

</details>

### Ejercicio 2 (intermedio)

En el modelo sintético de la clase, mantén 1.000 hipótesis, potencia 0,50 y alfa 0,05, pero supón que solo el 2 % de las hipótesis es verdadero. Calcula el valor predictivo positivo y explica por qué cambia si no se ha tocado ni la potencia ni alfa.

<details><summary>Solución</summary>

Hay 20 verdaderas y 980 falsas. Verdaderos positivos: 10. Falsos positivos: 49. El valor predictivo es 10/59, alrededor del 16,9 %. Cambia porque la fuente de falsos positivos (el número de hipótesis falsas) creció mientras la de verdaderos se redujo a la quinta parte. Consecuencia práctica: el mismo umbral estadístico merece distinta confianza en un área que prueba ideas muy especulativas y en otra que prueba predicciones bien fundadas.

</details>

### Ejercicio 3 (avanzado)

Quieres saber si exigir datos abiertos mejora la reproducibilidad computacional. Observas que los artículos de revistas con esa exigencia se reejecutan con éxito más a menudo que los de revistas sin ella. Escribe dos explicaciones rivales y propone un diseño que ayude a separarlas.

<details><summary>Solución</summary>

Rival 1: selección de autores; quien ya trabaja de forma ordenada envía a revistas exigentes. Rival 2: diferencias de campo; las revistas que adoptan la política pueden concentrar trabajo computacional más estandarizado. Diseños posibles: comparar las mismas revistas antes y después de adoptar la política, con un grupo de revistas parecidas que no la adoptaron y comprobando que las tendencias previas eran similares; o, mejor si es factible, asignar al azar la exigencia entre envíos. En ambos casos hay que fijar antes qué cuenta como «reejecución con éxito» y contar en el denominador los artículos cuyos datos nunca llegaron: excluirlos reintroduce la selección.

</details>

## Errores frecuentes

1. **Llamar replicación a volver a correr el código.** Ocurre porque ambos procesos «repiten», pero sin datos nuevos no se pone a prueba la dependencia de la muestra.
2. **Contar artículos a favor y en contra.** El recuento hereda el filtro de publicación e ignora tamaño y calidad de cada estudio.
3. **Leer alfa como probabilidad de que el hallazgo sea falso.** Se invierte la condición; la proporción de falsos entre positivos depende también de la tasa base y de la potencia.
4. **Tratar el preregistro como garantía.** Fecha una intención; no valida la medida ni asegura que el plan se siguiera.
5. **Acusar a partir de un fallo de replicación.** Atribuir intención requiere evidencia sobre la conducta, que un resultado discrepante no aporta.
6. **Fijar el criterio de éxito después de ver el resultado.** Con suficiente flexibilidad, casi cualquier replicación puede declararse éxito o fracaso.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Distinción de comprobaciones | Usa «reproducir» para todo | Separa reejecución, robustez y replicación | Indica qué error detecta y cuál no cada una |
| Denominador | Razona solo con lo publicado | Identifica qué estudios podrían faltar | Propone una fuente concreta para reconstruirlo |
| Protocolo | Criterios redactados tras mirar datos | Criterios fechados antes del análisis | Registra desviaciones y su efecto sobre la conclusión |
| Cálculo | Cifras sin supuestos | Valor predictivo con supuestos explícitos | Análisis de sensibilidad a la tasa base |
| Alcance | Generaliza a toda la ciencia | Limita a la muestra estudiada | Enuncia qué observación refutaría su conclusión |

## Fuentes de apoyo

- Open Science Collaboration (2015). *Estimating the reproducibility of psychological science*. Science. [doi:10.1126/science.aac4716](https://doi.org/10.1126/science.aac4716) — Caso de referencia de replicación coordinada; leer el diseño y los distintos criterios de éxito.
- Franco, A., Malhotra, N. y Simonovits, G. (2014). *Publication bias in the social sciences: Unlocking the file drawer*. Science. [doi:10.1126/science.1255484](https://doi.org/10.1126/science.1255484) — Sostiene el mecanismo de selección; leer cómo se obtuvo el denominador.
- Ioannidis, J. P. A. (2005). *Why Most Published Research Findings Are False*. PLoS Medicine. [doi:10.1371/journal.pmed.0020124](https://doi.org/10.1371/journal.pmed.0020124) — Modelo detrás del valor predictivo positivo; leer los supuestos antes que las conclusiones.

## Para seguir

- [B26C02 — Disrupción, acceso y nuevas barreras](B26C02-disrupcion-acceso-y-nuevas-barreras.md): qué parte de este trabajo abarata la IA y cuál no.
- [B27C01 — Protocolo, datos y análisis reproducible](../27-laboratorio-autonomo-de-produccion-cientifica/B27C01-protocolo-datos-y-analisis-reproducible.md): la práctica de entregar algo reejecutable.
- [B25C03 — Bibliometría, redes y sesgos](../25-metricas-bibliometricas-citas-e-indice-h/B25C03-bibliometria-redes-y-sesgos.md): otros filtros que deforman lo que se ve de la literatura.

## Lecturas y fuentes de partida

- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.
- [San Francisco Declaration on Research Assessment](https://sfdora.org/read/). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B25C04 · Manipulación de métricas](../25-metricas-bibliometricas-citas-e-indice-h/B25C04-manipulacion-de-metricas.md) | [Bloque 26](README.md) · [Índice](../INDEX.md) | [B26C02 · Disrupción, acceso y nuevas barreras →](B26C02-disrupcion-acceso-y-nuevas-barreras.md) |
<!-- /nav -->
