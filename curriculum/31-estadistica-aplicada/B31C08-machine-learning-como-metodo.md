<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 8 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C07 · Estadística bayesiana](B31C07-estadistica-bayesiana.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B32C01 · Codificación de datos cualitativos →](../32-investigacion-cualitativa/B32C01-codificacion-de-datos-cualitativos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B31C08 — Machine learning como método de investigación

Bloque: Estadística aplicada · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Evaluar un modelo predictivo con validación cruzada, sin fuga de datos y contra una línea base, e informarlo de modo que otra persona pueda comprobarlo.

## Concepto y glosario
El aprendizaje automático (*machine learning*, ML) supervisado ajusta un modelo con casos cuya respuesta se conoce para predecir la respuesta en casos que no vio. Como método de investigación, su afirmación central es siempre de la misma forma: «con estas variables se puede predecir este desenlace, en estos casos, con este error». Todo el rigor está en que la frase «que no vio» sea verdad.

**En palabras sencillas:** es como evaluar a un estudiante. Si las preguntas del examen estaban en la guía de ejercicios, la nota mide memoria. Con un modelo pasa igual, con la diferencia de que es muy fácil filtrarle el examen sin darse cuenta.

## Laboratorio guiado
Predice qué AUC dará un bosque aleatorio en datos sin ninguna señal, ejecuta el script del ejemplo y luego cambia `semanas` de 10 a 2 y a 20.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Caso de apertura

Diego hace su tesis de ingeniería (caso ficticio). Tiene registros semanales de una plataforma de cursos: 120 estudiantes, 10 semanas cada uno, 1.200 filas. Le pide a un asistente de IA un bosque aleatorio para predecir abandono, con validación cruzada, y obtiene 90% de exactitud.

El código corre sin errores. Pero solo abandonan 30 de los 120, así que responder «nadie abandona» acierta el 75%. Y la validación repartió **filas** al azar: la semana 4 de una estudiante quedó en entrenamiento y su semana 5, en evaluación. El modelo pudo aprender a reconocerla.

> 💡 **Ejemplo breve.** Entrenas un modelo para distinguir radiografías con y sin fractura, y todas las que tienen fractura vienen del mismo hospital, con su logo en la esquina. El modelo acierta el 99% y lo que aprendió es a leer el logo.

![Dos formas de repartir las mismas filas: por filas, la misma persona aparece en entrenamiento y en evaluación; por persona, cada persona queda entera en un solo lado](../../assets/diagramas/clases/B31C08.svg)

## Conceptos clave en detalle

**Validación cruzada.** Partir los datos en *k* grupos llamados **pliegues**, entrenar con *k* − 1, evaluar en el restante y rotar, de modo que cada caso se evalúe con un modelo que no lo usó. *Definición operacional:* informas *k* y qué unidad repartiste. *Contraejemplo:* repartir filas cuando cada persona aporta diez.

**Fuga de datos.** Entrada al entrenamiento de información que no estaría disponible al usar el modelo de verdad. *Definición operacional:* por cada variable y cada paso de preparación, preguntas cuándo y con qué casos se calculó. *Contraejemplo:* predecir abandono con «ramos inscritos el semestre siguiente».

**Línea base.** Desempeño de una alternativa simple contra la que se compara. *Definición operacional:* al menos una que no mire las variables, como predecir siempre la clase mayoritaria. *Contraejemplo:* informar 90% de exactitud sin decir que 75% se obtenía gratis.

**Sobreajuste.** Aprender particularidades de la muestra que no se repiten fuera. *Definición operacional:* se ve como una brecha entre el desempeño en entrenamiento y en casos nuevos. *Contraejemplo:* creer que la validación cruzada lo impide; solo lo detecta, y si los pliegues están bien hechos.

**Métricas.** La **exactitud** es la proporción de aciertos; la **sensibilidad**, la proporción de positivos reales detectados. El **AUC** (área bajo la curva ROC) es la probabilidad de que el modelo dé más puntaje a un positivo que a un negativo tomados al azar: 0,5 es ordenar como una moneda. *Definición operacional:* eliges por el costo de cada error, antes de ver resultados. *Contraejemplo:* informar solo exactitud cuando el 2% de los casos es positivo.

## Desarrollo

### Primero: ¿es una pregunta de predicción?

ML contesta «¿quién va a abandonar?», no «¿por qué?». Si tu pregunta es explicativa, mira [B31C02](B31C02-regresion-logistica.md) o [B31C05](B31C05-cuasiexperimentos.md). Si es de predicción, escribe antes qué se predice, para quién y con qué información disponible en ese momento.

### Validar como se va a usar

La separación entre entrenamiento y evaluación debe imitar la que habrá en el uso real.

| Vas a usar el modelo en | Reparte por | En scikit-learn |
|---|---|---|
| Casos nuevos e independientes | Filas | `StratifiedKFold` |
| Personas nuevas, con varias filas cada una | Persona | `StratifiedGroupKFold` |
| Colegios nuevos | Colegio | `GroupKFold` |
| El futuro | Fecha | `TimeSeriesSplit` |

*Estratificar* es mantener en cada pliegue una proporción de positivos parecida. Roberts y colaboradores (2017) revisan el problema general: con estructura temporal, espacial o jerárquica, validar al azar puede subestimar seriamente el error y conviene repartir por bloques, pensando cómo se hacen, porque también pueden obligar al modelo a extrapolar.

### Cinco fugas habituales

1. **La misma unidad en los dos lados.** Lo que le pasó a Diego.
2. **Preparar antes de separar.** Imputar, escalar o, peor, seleccionar variables con todos los datos. Se evita con un `Pipeline`, que reajusta cada paso dentro del pliegue.
3. **Variables del futuro.** Columnas que se llenaron después del momento de la predicción.
4. **El desenlace con otro nombre.** «Fecha de devolución del casillero».
5. **Duplicados.** La misma ficha dos veces, una en cada lado.

Kapoor y Narayanan (2023) encontraron fugas documentadas en 17 campos científicos, que afectan en conjunto a 294 artículos, y proponen una taxonomía de ocho tipos. No es un error de principiantes.

Hay una sexta, más sutil. Si pruebas veinte configuraciones con validación cruzada e informas la mejor, ese número está sesgado, porque elegiste mirándolo. Varma y Simon (2006) lo mostraron con datos sin diferencia alguna entre clases y evaluaron la solución: **validación cruzada anidada**, con un ciclo interno para elegir y uno externo para estimar el error.

### La línea base, en tres escalones

1. **Sin variables:** la clase mayoritaria (`DummyClassifier`).
2. **Modelo simple:** una regresión logística. Si empata con la red neuronal, quédate con la que puedes explicar en la defensa.
3. **Lo que se hace hoy:** «llamar a quien reprobó dos ramos». Si no le ganas a esa regla, no hay nada que implementar.

### Cómo se informa

En predicción clínica existe TRIPOD+AI (Collins y colaboradores, 2024), una lista de 27 ítems para modelos de regresión o de ML, útil también fuera de salud. Lo mínimo en una tesis:

- Qué se predice, para quién y en qué momento.
- Origen de los datos, número de unidades **y** de filas, número de positivos, faltantes.
- Cómo se separaron entrenamiento y evaluación, y por qué así.
- Qué modelos e hiperparámetros se probaron, incluidos los descartados.
- Desempeño junto a las líneas base, con más de una métrica.
- Código, semilla y versiones.
- En qué casos **no** debería usarse.

## Ejemplo trabajado paso a paso

Reconstruiremos la tesis de Diego con datos en los que no se puede predecir nada.

1. **Escribir la pregunta.** ¿Se puede predecir el abandono de estudiantes **nuevos** a partir de seis indicadores semanales de uso?
2. **Saber qué es verdad.** Cada estudiante tiene seis rasgos estables más ruido semanal, y el abandono se sortea entre ellos. La relación es cero.
3. **Fijar la comparación.** Clase mayoritaria, logística y bosque aleatorio, con 5 pliegues hechos de dos maneras: por filas y por persona.
4. **Ejecutar.** Guarda esto como `fuga.py` y córrelo con `uv run --no-project --with numpy==2.2.6 --with scikit-learn==1.7.2 python fuga.py` (o instala antes con `pip install numpy==2.2.6 scikit-learn==1.7.2`). Tarda cerca de un minuto.

   ```python
   import numpy as np
   import sklearn
   from sklearn.dummy import DummyClassifier
   from sklearn.ensemble import RandomForestClassifier
   from sklearn.linear_model import LogisticRegression
   from sklearn.metrics import accuracy_score, roc_auc_score
   from sklearn.model_selection import StratifiedGroupKFold, StratifiedKFold, cross_val_predict
   from sklearn.pipeline import make_pipeline
   from sklearn.preprocessing import StandardScaler

   rng = np.random.default_rng(3108)

   # 120 estudiantes ficticios, 10 semanas cada uno. 30 abandonan.
   # Ninguna variable tiene relación con el abandono, por construcción.
   personas, semanas = 120, 10
   abandona = rng.permutation(np.repeat([0, 1], [90, 30]))
   rasgos = rng.normal(size=(personas, 6))  # estables: comuna, horario, estilo de uso...
   X = np.repeat(rasgos, semanas, axis=0) + rng.normal(0, 0.3, (personas * semanas, 6))
   y = np.repeat(abandona, semanas)
   quien = np.repeat(np.arange(personas), semanas)

   modelos = {
       "línea base": DummyClassifier(strategy="prior"),
       "logística": make_pipeline(StandardScaler(), LogisticRegression()),
       "bosque": RandomForestClassifier(n_estimators=300, random_state=0, n_jobs=-1),
   }
   esquemas = {
       "por filas": (StratifiedKFold(5, shuffle=True, random_state=0), None),
       "por persona": (StratifiedGroupKFold(5, shuffle=True, random_state=0), quien),
   }
   print(f"scikit-learn {sklearn.__version__} · {len(y)} filas, {personas} personas, "
         f"{y.mean():.0%} de abandono")
   for esquema, (cv, grupos) in esquemas.items():
       print(f"\nvalidación cruzada {esquema}")
       for nombre, modelo in modelos.items():
           p = cross_val_predict(modelo, X, y, groups=grupos, cv=cv, method="predict_proba")[:, 1]
           auc = "  --" if nombre == "línea base" else f"{roc_auc_score(y, p):.2f}"
           hallados = ((p >= 0.5) & (y == 1)).sum() / y.sum()
           print(f"  {nombre:10s}  exactitud {accuracy_score(y, p >= 0.5):6.1%}   "
                 f"AUC {auc}   abandonos detectados {hallados:6.1%}")
   ```

5. **Leer la salida.** Con esas versiones imprime lo siguiente; con otras, algún decimal puede cambiar.

   ```text
   scikit-learn 1.7.2 · 1200 filas, 120 personas, 25% de abandono

   validación cruzada por filas
     línea base  exactitud  75.0%   AUC   --   abandonos detectados   0.0%
     logística   exactitud  73.1%   AUC 0.67   abandonos detectados   5.7%
     bosque      exactitud  89.8%   AUC 0.95   abandonos detectados  63.3%

   validación cruzada por persona
     línea base  exactitud  75.0%   AUC   --   abandonos detectados   0.0%
     logística   exactitud  69.5%   AUC 0.52   abandonos detectados   0.3%
     bosque      exactitud  66.8%   AUC 0.42   abandonos detectados   7.0%
   ```

6. **Primero la línea base.** 75% de exactitud sin detectar a nadie. «90% de exactitud» son 15 puntos sobre no hacer nada, y «73%» es peor que no hacer nada.
7. **Por filas.** El bosque obtiene un AUC de 0,95 **en datos donde no hay nada que aprender**: memorizó a cada estudiante por sus rasgos estables y la reconoció a la semana siguiente. La logística, menos flexible, se infla menos.
8. **Por persona.** El bosque cae a 0,42 y la logística a 0,52: alrededor de la moneda, con la dispersión esperable cuando hay 120 personas. Mismos datos y mismos modelos; cambió la unidad que se repartió.
9. **Redactar.** «En datos sintéticos de 120 estudiantes (1.200 registros, 30 abandonos; semilla 3108), con validación cruzada estratificada de 5 pliegues agrupada por persona, ni la regresión logística (AUC 0,52) ni un bosque de 300 árboles (AUC 0,42) mostraron capacidad predictiva útil. La clase mayoritaria obtuvo 75,0% de exactitud». Es un resultado nulo que se puede defender: mira [B11C05](../11-publicacion-cientifica/B11C05-resultados-nulos-y-negativos.md).

## Qué sostiene la evidencia y qué no

Es firme que la fuga produce estimaciones optimistas, a veces enormes (Kapoor y Narayanan, 2023). Una buena validación interna no garantiza que el modelo funcione en otra universidad o en otro año. Y con código escrito por una IA, que corra sin errores no dice que esté bien validado: eso lo revisas tú.

## Ejercicios graduados

**Básico.** De 1.000 trabajos ficticios, 40 tienen plagio. Un detector marca 30, de los cuales 10 tenían plagio. Calcula su exactitud, la de no marcar nada y su sensibilidad.

<details><summary>Solución</summary>

El detector acierta 10 positivos y 940 negativos: 95%. No marcar nada acierta 96%, más. La sensibilidad es 10 de 40: 25%. Y dos de cada tres personas señaladas no habían plagiado, algo que la exactitud ocultaba.

</details>

**Intermedio.** Borrador ficticio: «Imputamos con la media, seleccionamos las 15 variables más correlacionadas con la reprobación, estandarizamos y evaluamos con validación cruzada de 10 pliegues. Hay 12 liceos y el modelo se usará en liceos nuevos». Encuentra los problemas.

<details><summary>Solución</summary>

Imputación, selección y estandarización se calcularon antes de separar; la selección es la más grave, porque usa la respuesta. Y los pliegues mezclan estudiantes del mismo liceo, cuando el uso es en liceos nuevos. Corresponde dejar un liceo fuera cada vez, con los tres pasos dentro de un pipeline.

</details>

**Avanzado.** Aquí hay 100 casos, 5.000 variables que son ruido puro y una respuesta sorteada. Predice la exactitud en ambos casos y ejecútalo, con los mismos paquetes del ejemplo.

```python
import numpy as np
from sklearn.feature_selection import SelectKBest
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
rng = np.random.default_rng(31088)
X = rng.normal(size=(100, 5000))
y = rng.permutation(np.repeat([0, 1], 50))
cv = StratifiedKFold(5, shuffle=True, random_state=0)
Xs = SelectKBest(k=20).fit_transform(X, y)
mal = cross_val_score(LogisticRegression(), Xs, y, cv=cv)
bien = cross_val_score(make_pipeline(SelectKBest(k=20), LogisticRegression()), X, y, cv=cv)
print(f"selección antes de separar:  {mal.mean():.0%}")
print(f"selección dentro del pliegue: {bien.mean():.0%}")
```

<details><summary>Solución</summary>

Imprime:

```text
selección antes de separar:  86%
selección dentro del pliegue: 49%
```

Entre 5.000 columnas de ruido, algunas se parecen a la respuesta por casualidad en estos 100 casos. Si se eligen mirando los 100, incluidos los que después serán de prueba, la validación cruzada confirma la casualidad. Dentro del pipeline, cada pliegue elige sin ver sus casos de evaluación.

</details>

## Errores frecuentes

1. **Informar exactitud sin línea base.** Puede ser peor que no hacer nada.
2. **Repartir filas cuando la unidad es la persona.** Mides capacidad de reconocer individuos.
3. **Preparar antes de separar.** Todo paso que aprende de los datos va dentro del pliegue.
4. **Leer la importancia de variables como causa.** Dice qué usó el modelo, no qué pasaría al intervenir.

## Prueba de autonomía
Una tesista ficticia informa: «Con 3.000 ecografías de 400 pacientes, una red neuronal detecta la patología con 94% de exactitud en validación cruzada de 5 pliegues. El 8% de las imágenes es positivo. Probamos 25 arquitecturas y reportamos la mejor». Sin IA, escribe qué tres problemas ves, qué análisis pedirías para cada uno, qué línea base exigirías y cómo redactarías la conclusión mientras esos análisis no existan.

## Producto evaluable
Informe de dos páginas de un modelo predictivo sobre datos sintéticos o públicos: pregunta, validación justificada, dos líneas base, script con semilla y versiones, y revisión de las cinco fugas.

## Verificación
- ¿La unidad repartida en los pliegues es la unidad nueva del uso real?
- ¿Todo paso que aprende de los datos ocurre dentro del pliegue?
- ¿Puedes detectar la fuga en un protocolo ajeno sin IA?
- ¿Otra persona obtendría tus cifras con lo que entregaste?

## Profundización
Audita un artículo de tu área que use ML con la lista de «Cómo se informa». Registra autor, fecha, DOI, qué cumple y qué no pudiste determinar.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Pregunta | «Aplicar ML» | Desenlace, población y momento | Vincula la métrica con la decisión |
| Validación | Filas por defecto | Pliegues según la unidad de uso | Anidada o con prueba externa |
| Fuga | No se revisó | Preparación dentro del pliegue | Revisión variable por variable |
| Línea base | Ausente | Mayoritaria y modelo simple | Incluye la práctica vigente |
| Informe | Un porcentaje | Métricas, n, código y semilla | Intentos descartados y límites de uso |

## Fuentes de apoyo

- Kapoor, S. y Narayanan, A. (2023). *Leakage and the reproducibility crisis in machine-learning-based science*. Patterns, 4(9). [https://doi.org/10.1016/j.patter.2023.100804](https://doi.org/10.1016/j.patter.2023.100804) — Empieza por la taxonomía de ocho tipos de fuga.
- Varma, S. y Simon, R. (2006). *Bias in error estimation when using cross-validation for model selection*. BMC Bioinformatics, 7(1). [https://doi.org/10.1186/1471-2105-7-91](https://doi.org/10.1186/1471-2105-7-91) — Por qué elegir e informar con la misma validación cruzada sesga, y la versión anidada.
- Roberts, D. R., Bahn, V., Ciuti, S., Boyce, M. S., Elith, J., Guillera-Arroita, G., Hauenstein, S., Lahoz-Monfort, J. J., Schröder, B., Thuiller, W., Warton, D. I., Wintle, B. A., Hartig, F. y Dormann, C. F. (2017). *Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure*. Ecography, 40(8). [https://doi.org/10.1111/ecog.02881](https://doi.org/10.1111/ecog.02881) — Validación por bloques; escrito desde la ecología, se traslada bien.
- Collins, G. S., Moons, K. G. M., Dhiman, P. y colaboradores (2024). *TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods*. BMJ, 385. [https://doi.org/10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378) — Lista de 27 ítems para informar modelos de predicción.

## Para seguir

- [B31C02 — Regresión logística](B31C02-regresion-logistica.md): la línea base que casi siempre debes correr.
- [B27C04 — Notebooks y pipelines reproducibles](../27-laboratorio-autonomo-de-produccion-cientifica/B27C04-notebooks-y-pipelines-reproducibles.md): cómo entregar un análisis que corre de cero.
- [Solución orientativa de esta clase](../../solutions/B31C08.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 8 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C07 · Estadística bayesiana](B31C07-estadistica-bayesiana.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B32C01 · Codificación de datos cualitativos →](../32-investigacion-cualitativa/B32C01-codificacion-de-datos-cualitativos.md) |
<!-- /nav -->
