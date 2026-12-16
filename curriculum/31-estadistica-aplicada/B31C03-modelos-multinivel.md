<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C02 · Regresión logística](B31C02-regresion-logistica.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C04 · Datos faltantes →](B31C04-datos-faltantes.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B31C03 — Modelos multinivel

Bloque: Estadística aplicada · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Reconocer cuándo tus observaciones vienen agrupadas, medir cuánto se parecen dentro de cada grupo y analizarlas sin fabricar precisión.

## Concepto y glosario
Un modelo multinivel (también llamado jerárquico o de efectos mixtos) es una regresión para datos **anidados**: unidades que están dentro de otras, como estudiantes dentro de cursos, pacientes dentro de consultorios o mediciones repetidas dentro de una persona. Separa la variación que ocurre **entre** grupos de la que ocurre **dentro** de ellos, y calcula la incertidumbre teniendo en cuenta que dos casos del mismo grupo se parecen.

En [B07C07](../07-laboratorios/B07C07-estadistica-inferencial.md) quedó una advertencia en una línea: si asignaste por equipos, la unidad es el equipo. Esta clase desarrolla esa línea y supone que ya manejas [B31C01](B31C01-regresion-lineal.md).

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Antes de ejecutar, predice: con 600 estudiantes repartidos en 24 cursos, ¿el intervalo del efecto se parecerá más al de un estudio con 600 personas o al de uno con 24? Ejecuta el script del ejemplo y repítelo con otra semilla.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Tres intervalos de confianza para el mismo efecto en datos ficticios: el que trata a 600 estudiantes como independientes es estrecho y excluye el cero; el multinivel y el de medias de curso son casi tres veces más anchos e incluyen el cero](../../assets/diagramas/clases/B31C03.svg)

## Caso de apertura

Javiera evaluó un método para enseñar fracciones en 24 cursos de sexto básico, con 25 estudiantes cada uno, y sorteó el método por curso (datos ficticios). Comparó a los 600 estudiantes con una regresión común: 4,9 puntos de ventaja, intervalo de 3,1 a 6,7, p < 0,0001.

Pero el sorteo no se hizo 600 veces: se hizo 24, y los compañeros de curso comparten profesora, horario y clima de aula. Al analizar los datos respetando los cursos, la ventaja sigue siendo 4,9 y el intervalo va de −0,2 a 9,9. El hallazgo «indudable» era una pregunta abierta.

> 💡 **Ejemplo breve.** Quieres saber la estatura media de Chile y puedes medir a 100 personas. Cien personas tomadas de cien ciudades te dicen mucho. Cien personas de cuatro equipos de básquetbol te dicen bastante sobre cuatro equipos.

## Conceptos clave en detalle

**Niveles.** El **nivel 1** es la unidad más pequeña (estudiante) y el **nivel 2**, el grupo que la contiene (curso). *Definición operacional:* para cada variable, escribe en qué nivel varía: el pretest varía entre estudiantes; la experiencia de la profesora, entre cursos. *Contraejemplo:* tratar «años de experiencia docente» como si tuvieras 600 mediciones de ella; tienes 24.

**Correlación intraclase (CCI).** Proporción de la varianza total que corresponde a diferencias entre grupos: τ² / (τ² + σ²), donde τ² (tau cuadrado) es la varianza entre grupos y σ² (sigma cuadrado) la varianza dentro. *Definición operacional:* va de 0 (ser del mismo curso no hace parecerse) a 1 (todos los de un curso son idénticos). *Contraejemplo:* confundirla con el CCI usado como índice de acuerdo entre evaluadores; la fórmula es pariente, la pregunta es otra.

**Efecto de diseño.** Factor por el que el agrupamiento infla la varianza de una estimación. *Definición operacional:* con grupos de tamaño m es 1 + (m − 1) · CCI; dividir n por ese factor da el **tamaño muestral efectivo**. *Contraejemplo:* «la CCI es solo 0,05»; con 40 personas por grupo, la varianza casi se triplica.

**Intercepto aleatorio.** Desviación propia de cada grupo respecto del promedio general. *Definición operacional:* aparece al declarar `groups=` en `mixedlm`. *Contraejemplo:* creer que «aleatorio» significa que hubo sorteo; se refiere a cómo se modela la diferencia entre grupos.

## Desarrollo

### Cómo reconocerlo y qué cambia

Tus filas no son independientes si conseguiste a las personas por grupos, si el predictor que te interesa varía entre grupos o si hay varias filas por persona. El modelo se escribe en dos pisos:

```text
puntaje_ij = a_j + e_ij            estudiante i del curso j (varianza σ²)
a_j = b0 + b1 · metodo_j + u_j     curso j (varianza τ²)
```

El `u_j` que comparten los compañeros es lo que los hace parecerse. En un diseño balanceado, `b1` coincide con el de la regresión común: **lo que cambia es el error estándar**, y por eso nada en el coeficiente te avisa.

### Cuánto pesa

Efecto de diseño con 25 estudiantes por curso:

| CCI | Efecto de diseño | 600 estudiantes equivalen aproximadamente a |
|---:|---:|---:|
| 0,00 | 1,0 | 600 |
| 0,05 | 2,2 | 273 |
| 0,10 | 3,4 | 176 |
| 0,20 | 5,8 | 103 |
| 0,30 | 8,2 | 73 |

Para planificar importa mucho: con una CCI de 0,20, pasar de 25 a 50 estudiantes por curso lleva el n efectivo de unos 103 a unos 111; duplicar los cursos lo lleva a 207. Sal a buscar colegios ([B04C07](../04-metodologia-cientifica/B04C07-muestreo-y-potencia.md)).

### Qué análisis usar

| Opción | Te sirve si | Cuidado |
|---|---|---|
| Comparar medias por grupo | El predictor es del grupo | Pierde las preguntas sobre personas |
| Errores por conglomerado | Solo quieres el coeficiente promedio | Poco fiables con pocos grupos |
| Indicadores por grupo (efectos fijos) | El predictor varía dentro del grupo | No estima efectos de variables del grupo |
| Modelo multinivel | Te interesan ambos niveles | Más supuestos; también sufre con pocos grupos |

Con pocos grupos, cuidado adicional: Maas y Hox (2005) encontraron en sus simulaciones que con 50 o menos los errores estándar de segundo nivel pueden estar sesgados, y muchos programas calculan el valor p con una normal, que ahí es optimista. Y si agregas un predictor individual, centrarlo por la media general o por la de su curso cambia la pregunta que contesta (Enders y Tofighi, 2007).

Al pedirle ayuda a una IA, la estructura va primero en el prompt: si le dices «600 estudiantes» sin mencionar los cursos, te propondrá un análisis para 600 personas independientes.

## Ejemplo trabajado paso a paso

Reproduzcamos la tesis de Javiera con datos sintéticos. En el código, el efecto verdadero del método es de 3 puntos, la desviación entre cursos 5 y la desviación dentro de cada curso 10, lo que implica una CCI verdadera de 25 / 125 = 0,20.

1. **Describir la estructura antes de calcular.** 24 cursos, 25 estudiantes por curso, asignación por curso. Unidad de asignación: curso.
2. **Predecir.** Con la tabla anterior, ¿de qué orden esperas que sea el n efectivo?
3. **Ejecutar.** Guarda esto como `multinivel.py`. Con uv: `uv run --no-project --with numpy --with pandas --with statsmodels python multinivel.py`. Con pip: `pip install numpy pandas statsmodels`.

   ```python
   import numpy as np
   import pandas as pd
   import statsmodels.formula.api as smf

   # Datos sintéticos: 24 cursos de 25 estudiantes; se sorteó el método por CURSO
   rng = np.random.default_rng(31003)
   J, m = 24, 25
   curso = np.repeat(np.arange(J), m)
   metodo_curso = rng.permutation(np.repeat([0, 1], J // 2))
   efecto_curso = rng.normal(0, 5, J)  # lo que comparte cada curso
   metodo = metodo_curso[curso]
   puntaje = 60 + 3 * metodo + efecto_curso[curso] + rng.normal(0, 10, J * m)
   d = pd.DataFrame({"puntaje": puntaje, "metodo": metodo, "curso": curso})

   vacio = smf.mixedlm("puntaje ~ 1", d, groups=d["curso"]).fit()
   tau2, sigma2 = vacio.cov_re.iloc[0, 0], vacio.scale
   cci = tau2 / (tau2 + sigma2)
   deff = 1 + (m - 1) * cci
   print(f"CCI = {cci:.3f}; efecto de diseño = {deff:.2f}; n efectivo = {J * m / deff:.0f} de {J * m}")


   def linea(nombre, b, ee, ic, p):
       print(f"{nombre:<22} b = {b:5.2f}  EE = {ee:.2f}  IC 95 % [{ic[0]:5.2f}; {ic[1]:5.2f}]  p = {p:.4f}")


   ols = smf.ols("puntaje ~ metodo", d).fit()
   linea("MCO, 600 'personas'", ols.params["metodo"], ols.bse["metodo"],
         ols.conf_int().loc["metodo"], ols.pvalues["metodo"])
   mix = smf.mixedlm("puntaje ~ metodo", d, groups=d["curso"]).fit()
   linea("Multinivel (z)", mix.params["metodo"], mix.bse["metodo"],
         mix.conf_int().loc["metodo"], mix.pvalues["metodo"])
   medias = d.groupby("curso").agg(puntaje=("puntaje", "mean"), metodo=("metodo", "first"))
   agg = smf.ols("puntaje ~ metodo", medias).fit()
   linea("Medias de curso, 22 gl", agg.params["metodo"], agg.bse["metodo"],
         agg.conf_int().loc["metodo"], agg.pvalues["metodo"])
   print(f"varianzas del modelo con método: entre cursos = {mix.cov_re.iloc[0, 0]:.1f}; dentro = {mix.scale:.1f}")
   print(f"convergió: {mix.converged}")
   ```

4. **Leer la salida.** Con Python 3.11 y statsmodels 0.15 imprime:

   ```text
   CCI = 0.309; efecto de diseño = 8.42; n efectivo = 71 de 600
   MCO, 600 'personas'    b =  4.88  EE = 0.91  IC 95 % [ 3.10;  6.66]  p = 0.0000
   Multinivel (z)         b =  4.88  EE = 2.57  IC 95 % [-0.15;  9.91]  p = 0.0571
   Medias de curso, 22 gl b =  4.88  EE = 2.57  IC 95 % [-0.44; 10.20]  p = 0.0702
   varianzas del modelo con método: entre cursos = 35.9; dentro = 90.2
   convergió: True
   ```

5. **Primero, la CCI.** 0,31. Sale del modelo vacío, así que incluye la diferencia debida al método, y con 24 cursos se estima con mucho ruido: por eso no coincide con el 0,20 programado.
6. **Después, los errores estándar.** 0,91 contra 2,57: el análisis ingenuo se atribuía casi el triple de precisión, con un coeficiente idéntico.
7. **Elegir el análisis principal.** `mixedlm` usa la normal y el análisis de medias, una t con 22 grados de libertad. Con 24 cursos informamos el más prudente. Y 4,88 sobreestima el efecto verdadero de 3.
8. **Informarlo en la tesis.** En métodos: «Los estudiantes (n = 600) estaban anidados en 24 cursos y el método se asignó al azar por curso (12 por condición). Se estimó un modelo lineal mixto con intercepto aleatorio por curso (REML; statsmodels 0.15) y, dado el número reducido de cursos, se contrastó con una comparación de medias de curso (22 grados de libertad). Se informa la CCI del modelo sin predictores». En resultados:

   | Análisis | Efecto (puntos) | EE | IC 95% | p |
   |---|---:|---:|---|---:|
   | Medias de curso (principal) | 4,88 | 2,57 | −0,44 a 10,20 | 0,070 |
   | Modelo mixto, aproximación normal | 4,88 | 2,57 | −0,15 a 9,91 | 0,057 |

   *Nota.* 24 cursos, 600 estudiantes. CCI del modelo vacío = 0,31. Varianzas del modelo con método: 35,9 entre cursos y 90,2 dentro. Datos ficticios.

   «Los cursos con el método obtuvieron 4,9 puntos más (IC 95%: −0,4 a 10,2; p = 0,070). Con 24 cursos asignados, los datos no permiten distinguir entre ausencia de efecto y un efecto de unos 10 puntos».

## Qué sostiene la evidencia y qué no

Que ignorar una CCI positiva subestima el error estándar de un efecto asignado por grupos es teoría estándar; Maas y Hox (2005) aportan simulaciones sobre el peso del número de grupos. No hay un número de grupos suficiente para todo. Y un modelo multinivel arregla la contabilidad de la incertidumbre; no arregla que los colegios que aceptaron participar sean distintos de los que no.

## Ejercicios graduados

**Básico.** Estudio ficticio: 15 municipios, 8 con ciclovías nuevas, y 100 vecinos encuestados por municipio sobre uso de bicicleta. ¿Cuáles son los niveles y de dónde viene la información sobre el efecto de las ciclovías?

<details><summary>Solución</summary>

Nivel 1: vecino; nivel 2: municipio. Las ciclovías varían en el nivel 2, así que la información sobre su efecto viene de 15 municipios aunque haya 1.500 encuestas. Además, no fueron sorteadas.

</details>

**Intermedio.** Puedes hacer 1.200 encuestas y esperas una CCI de 0,15. Compara el n efectivo de 20 colegios con 60 estudiantes frente a 60 colegios con 20.

<details><summary>Solución</summary>

Con 20 colegios: 1.200 / (1 + 59 × 0,15) ≈ 122. Con 60: 1.200 / (1 + 19 × 0,15) ≈ 312. Las mismas encuestas rinden unas 2,6 veces más, antes de contar el costo de entrar a cada colegio.

</details>

**Avanzado.** En el script, cambia `rng.normal(0, 5, J)` por `rng.normal(0, 0.5, J)`. Predice qué ocurrirá con la CCI, con el efecto de diseño y con la distancia entre el error estándar ingenuo y los otros dos. Ejecútalo. Si aparece un aviso sobre la frontera del espacio de parámetros, explica qué significa.

<details><summary>Solución</summary>

Los cursos pasan a ser casi intercambiables: la CCI verdadera queda en 0,25/100,25, prácticamente cero, el efecto de diseño se acerca a 1 y el error estándar ingenuo se acerca a los otros. Una varianza no puede ser negativa; cuando la varianza entre cursos estimada se va a cero, el optimizador choca con ese límite y puede avisar. Que la estimación sea cero en una muestra no prueba que no exista agrupamiento, y el diseño sigue siendo de asignación por curso.

</details>

## Errores frecuentes

1. **Informar n = número de filas cuando se asignó por grupos.** Es la diferencia entre 600 y 24, y cambia la conclusión.
2. **Decidir si usar el modelo según si la CCI es «significativa».** La estructura viene del diseño; con pocos grupos esa prueba tiene poca potencia.
3. **Atribuir a personas lo que se vio en grupos.** Que los colegios con más horas de matemática tengan mejores promedios no dice que al estudiante que estudia más le vaya mejor. Es la **falacia ecológica**.

## Prueba de autonomía
Una tesis ficticia informa: «Se evaluó un programa de autocuidado en 480 enfermeras de 6 hospitales; 3 hospitales recibieron el programa. Las enfermeras con programa mostraron menos agotamiento (t con 478 grados de libertad, p < 0,001), por lo que se recomienda escalarlo a la red». Los tamaños por hospital son de 80 y la CCI informada en estudios piloto del equipo es 0,10. Sin IA, identifica la unidad de asignación, calcula efecto de diseño y n efectivo, y escribe qué puede sostener la tesis.

## Producto evaluable
Informe de dos páginas sobre datos anidados, sintéticos o públicos: niveles, CCI, efecto de diseño, script con semilla, análisis ingenuo frente a uno adecuado y párrafo de resultados.

## Verificación
- ¿El producto cumple el objetivo «reconocer cuándo tus observaciones vienen agrupadas, medir cuánto se parecen y analizarlas sin fabricar precisión»?
- ¿Informaste el número de grupos además del número de personas?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca un artículo de tu área con datos de colegios, centros o empresas y localiza cuántos grupos hay y cómo se calcularon los errores estándar. Registra DOI o enlace y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Estructura | No menciona los grupos | Identifica niveles y unidad de asignación | Ubica cada variable en su nivel |
| Dependencia | Trata las filas como independientes | Informa CCI y efecto de diseño | Usa ambos para planificar la muestra |
| Análisis | Regresión común | Modelo o resumen adecuado al diseño | Contrasta dos análisis y explica la diferencia |
| Informe | Solo n de personas y p | Grupos, personas, varianzas e IC | Script con semilla que reproduce cada cifra |

## Fuentes de apoyo

- Gelman, A. y Hill, J. (2006). *Data analysis using regression and multilevel/hierarchical models*. Cambridge University Press. [https://doi.org/10.1017/CBO9780511790942](https://doi.org/10.1017/CBO9780511790942) — Manual para investigación aplicada, de la regresión a los modelos multinivel.
- Maas, C. J. M. y Hox, J. J. (2005). *Sufficient sample sizes for multilevel modeling*. Methodology, 1(3). [https://doi.org/10.1027/1614-2241.1.3.86](https://doi.org/10.1027/1614-2241.1.3.86) — Simulaciones sobre qué ocurre con pocos grupos.
- Enders, C. K. y Tofighi, D. (2007). *Centering predictor variables in cross-sectional multilevel models: a new look at an old issue*. Psychological Methods, 12(2). [https://doi.org/10.1037/1082-989X.12.2.121](https://doi.org/10.1037/1082-989X.12.2.121) — Centrado por la media general o por la media del grupo.
- statsmodels. *Linear mixed effects models* (documentación oficial). [https://www.statsmodels.org/stable/mixed_linear.html](https://www.statsmodels.org/stable/mixed_linear.html) — Referencia de `mixedlm`, la función del ejemplo.

## Para seguir

- [B04C07 — Muestreo y potencia](../04-metodologia-cientifica/B04C07-muestreo-y-potencia.md): planificar cuántas unidades conseguir.
- [B13C02 — Diseño comparativo de intervención](../13-analitica-de-aprendizaje/B13C02-diseno-comparativo-de-intervencion.md): la comparación entre cursos, desde el diseño.
- [B31C04 — Datos faltantes](B31C04-datos-faltantes.md): qué hacer cuando además hay huecos.
- [B31C07 — Estadística bayesiana](B31C07-estadistica-bayesiana.md): otra forma de estimar modelos jerárquicos con pocos grupos.
- [Solución orientativa de esta clase](../../solutions/B31C03.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C02 · Regresión logística](B31C02-regresion-logistica.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C04 · Datos faltantes →](B31C04-datos-faltantes.md) |
<!-- /nav -->
