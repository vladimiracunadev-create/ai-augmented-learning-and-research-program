<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B36C02 · Fiabilidad: alfa de Cronbach y omega](B36C02-fiabilidad-alfa-y-omega.md) | [Bloque 36](README.md) · [Índice](../INDEX.md) | [B36C04 · Adaptar una escala a otro idioma o población →](B36C04-adaptar-una-escala.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B36C03 — Análisis factorial

Bloque: Construir y validar instrumentos · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Decidir cuántas dimensiones tiene una escala y leer e informar un análisis factorial exploratorio sin sobreinterpretarlo.

## Concepto y glosario
El análisis factorial explica por qué muchos ítems correlacionan entre sí postulando unas pocas variables no observadas, llamadas **factores**. Cada ítem tiene una **carga** en cada factor (cuánto se relaciona con él), una **comunalidad** (qué parte de su varianza explican los factores juntos) y una **unicidad** (lo que queda: error y contenido propio del ítem).

El **exploratorio** (AFE) pregunta qué estructura es razonable; el **confirmatorio** (AFC), si ajusta una estructura fijada de antemano.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Antes de ejecutar el script, lee cómo se fabricaron los datos y predice cuántos factores saldrán, qué ítem será problemático y qué pasará al rotar.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Ítems ficticios ubicados según su carga en dos factores: cinco junto al eje de bloqueo al escribir, cinco junto al eje de relación con la guía y uno, X1, en medio de ambos](../../assets/diagramas/clases/B36C03.svg)

## Caso de apertura

Daniela, la tesista de [B36C02](B36C02-fiabilidad-alfa-y-omega.md), reescribió su escala en once ítems: cinco de bloqueo al escribir (B1 a B5), cinco de relación con quien guía (G1 a G5) y uno que a su comité le encanta, X1: «Evito escribir porque temo lo que dirá mi guía».

Pide a un asistente de IA «un análisis factorial» y recibe «un factor general y uno bipolar». Nadie le dijo que la tabla estaba **sin rotar**. Con los mismos datos y una rotación adecuada aparecen sus dos subescalas, limpias, y X1 sigue sin pertenecer a ninguna. Los datos son sintéticos.

> 💡 **Ejemplo breve.** Si quienes marcan alto en «me quedo en blanco frente al documento» también marcan alto en «borro lo que escribo», pero eso no predice nada sobre «mi guía tarda en contestar», es razonable pensar que los dos primeros ítems comparten una causa que el tercero no tiene.

## Conceptos clave en detalle

**Factor.** Variable latente que da cuenta de la covariación entre ítems. *Definición operacional:* un conjunto de cargas; el nombre se lo pones tú. *Contraejemplo:* «el análisis descubrió la resiliencia».

**Análisis paralelo.** Método para decidir cuántos factores retener. *Definición operacional:* se comparan los **autovalores** de tus datos (la varianza que recoge cada dimensión) con los de muchas matrices de puro azar del mismo tamaño. *Contraejemplo:* retener todo autovalor mayor que 1 como regla automática.

**Rotación.** Cambio de ejes que hace interpretable la solución sin alterar cuánto explica. **Ortogonal** (varimax) si impide que los factores correlacionen; **oblicua** (oblimin, promax) si lo permite. *Definición operacional:* las comunalidades no cambian. *Contraejemplo:* «roté para mejorar el ajuste».

**Carga cruzada.** Ítem que carga de forma apreciable en más de un factor. *Definición operacional:* por ejemplo, 0,30 o más en dos factores, con umbral declarado. *Contraejemplo:* sumarlo en silencio al factor donde carga un poco más.

## Desarrollo

### Factorial no es componentes principales

El **análisis de componentes principales** (ACP) resume toda la varianza, incluida la de error; el análisis factorial modela solo la compartida. Para preguntar por dimensiones latentes corresponde el segundo, y en varios programas la opción por defecto es ACP.

### Las cinco decisiones

| Decisión | Punto de partida razonable | Error habitual |
|---|---|---|
| 1. Qué matriz | Policórica con pocas categorías; Pearson con ítems continuos | Pearson con ítems sí/no |
| 2. Cómo extraer | Ejes principales, mínimos residuos o máxima verosimilitud | ACP |
| 3. Cuántos factores | Análisis paralelo más interpretabilidad | Solo autovalor mayor que 1 |
| 4. Cómo rotar | Oblicua | Varimax por costumbre |
| 5. Qué hacer con cada ítem | Decidir con cargas **y** contenido | Borrar por umbral |

Fabrigar y colaboradores (1999) muestran que estas decisiones cambian los resultados. Lloret-Segura y colaboradores (2014) ofrecen una guía en español para tomarlas.

### Antes de extraer

Mira correlaciones y faltantes, y recodifica los ítems invertidos. El índice **KMO** (Kaiser-Meyer-Olkin) resume de 0 a 1 si hay suficiente varianza compartida para factorizar. Sobre el **tamaño de muestra**, desconfía de «cinco personas por ítem»: depende de cuán altas sean las cargas y de cuántos ítems definan cada factor. Con 80 personas, mejor planifica usar un instrumento con estructura ya estudiada.

### Cuántos factores

Horn (1965) observó que el error de muestreo infla algunos autovalores y propuso descontar esa parte generando variables aleatorias. Usa su método junto con una pregunta sustantiva: ¿cada factor tiene al menos tres o cuatro ítems y puedes decir qué es sin forzar la lectura?

### Por qué oblicua

Bloqueo al escribir y mala relación con la guía probablemente correlacionan. Una rotación ortogonal impone que no; la oblicua lo estima. Se informan las cargas de **patrón** y la correlación entre factores.

### Y el confirmatorio

Un AFC se evalúa con índices de ajuste (CFI, TLI, RMSEA, SRMR), de cortes orientativos. La regla central: **no confirmes con los mismos datos con los que exploraste**, porque el buen ajuste estaría garantizado en parte por el procedimiento. Parte la muestra antes de mirar o recoge otra.

Y a la IA no le aceptes una tabla de cargas que no venga de código que puedas ejecutar: un modelo de lenguaje puede escribir una matriz verosímil sin haber calculado nada.

## Ejemplo trabajado paso a paso

Retomemos a Daniela, con datos sintéticos cuya verdad conocemos.

1. **Declarar la verdad fabricada.** 500 personas, dos factores que correlacionan 0,30, cinco ítems por factor con cargas entre 0,60 y 0,80, y X1 construido para cargar 0,45 en **ambos**. Son variables continuas, así que Pearson es adecuado aquí.
2. **Predecir.** Anota factores retenidos y destino de X1.
3. **Ejecutar.** Guarda esto como `factorial.py`. Necesita `factor_analyzer`, que al escribir esta clase requería una versión de scikit-learn anterior a la 1.6 para funcionar sin problemas. Con uv: `uv run --no-project --with factor_analyzer --with "scikit-learn<1.6" python factorial.py`; sin uv, `pip install factor_analyzer "scikit-learn<1.6"` en un entorno virtual.

   ```python
   import numpy as np
   from factor_analyzer import FactorAnalyzer
   from factor_analyzer.factor_analyzer import calculate_kmo

   rng = np.random.default_rng(20263)
   n = 500
   nombres = ["B1", "B2", "B3", "B4", "B5", "G1", "G2", "G3", "G4", "G5", "X1"]

   # Verdad conocida: dos factores que correlacionan 0,30, y un ítem (X1) de ambos
   phi = np.array([[1, 0.30], [0.30, 1]])
   verdad = np.zeros((11, 2))
   verdad[:5, 0] = [0.78, 0.74, 0.70, 0.66, 0.60]
   verdad[5:10, 1] = [0.80, 0.75, 0.70, 0.65, 0.60]
   verdad[10] = [0.45, 0.45]
   comun = np.diag(verdad @ phi @ verdad.T)
   f = rng.multivariate_normal([0, 0], phi, size=n)
   x = f @ verdad.T + rng.normal(size=(n, 11)) * np.sqrt(1 - comun)

   # 1. ¿Hay algo que factorizar?
   print(f"KMO global: {calculate_kmo(x)[1]:.2f}")

   # 2. ¿Cuántos factores? Análisis paralelo (Horn, 1965)
   observados = np.linalg.eigvalsh(np.corrcoef(x, rowvar=False))[::-1]
   azar = [
       np.linalg.eigvalsh(np.corrcoef(rng.normal(size=x.shape), rowvar=False))[::-1]
       for _ in range(1000)
   ]
   corte = np.percentile(azar, 95, axis=0)
   print("\nautovalor  datos  azar (p95)")
   for i in range(5):
       marca = "retener" if observados[i] > corte[i] else ""
       print(f"    {i + 1}      {observados[i]:5.2f}    {corte[i]:5.2f}   {marca}")
   print(f"autovalores mayores que 1: {(observados > 1).sum()}")


   # 3. Extraer y rotar
   def mostrar(rotacion):
       fa = FactorAnalyzer(n_factors=2, method="minres", rotation=rotacion).fit(x)
       L = fa.loadings_.copy()
       orden = [np.abs(L[0]).argmax()]
       orden.append(1 - orden[0])
       L = L[:, orden]
       signo = np.sign(L.sum(axis=0))
       L = L * signo
       r12 = 0.0
       if rotacion == "oblimin":
           r12 = fa.phi_[0, 1] * signo[0] * signo[1]
       # comunalidad: con factores oblicuos hay que incluir su correlación
       h2s = (L**2).sum(axis=1) + 2 * r12 * L[:, 0] * L[:, 1]
       print(f"\nrotación: {rotacion or 'ninguna'}")
       print("ítem    F1     F2    h2")
       for nom, fila, h2 in zip(nombres, L, h2s):
           print(f"{nom}   {fila[0]:5.2f}  {fila[1]:5.2f}  {h2:4.2f}")
       if rotacion == "oblimin":
           print(f"correlación entre factores: {r12:.2f}")


   for rotacion in [None, "oblimin"]:
       mostrar(rotacion)
   ```

4. **Leer la salida.** Al escribir esta clase, el script imprimió:

   ```text
   KMO global: 0.89

   autovalor  datos  azar (p95)
       1       4.21     1.30   retener
       2       2.19     1.22   retener
       3       0.68     1.16   
       4       0.61     1.11   
       5       0.58     1.06   
   autovalores mayores que 1: 2

   rotación: ninguna
   ítem    F1     F2    h2
   B1    0.64  -0.42  0.59
   B2    0.66  -0.36  0.57
   B3    0.60  -0.39  0.51
   B4    0.54  -0.37  0.43
   B5    0.50  -0.37  0.39
   G1    0.63   0.51  0.66
   G2    0.58   0.43  0.52
   G3    0.50   0.44  0.44
   G4    0.50   0.41  0.42
   G5    0.43   0.37  0.33
   X1    0.75  -0.03  0.56

   rotación: oblimin
   ítem    F1     F2    h2
   B1    0.78  -0.03  0.59
   B2    0.74   0.03  0.57
   B3    0.72  -0.02  0.51
   B4    0.67  -0.04  0.43
   B5    0.64  -0.06  0.39
   G1   -0.01   0.81  0.66
   G2    0.02   0.71  0.52
   G3   -0.03   0.67  0.44
   G4   -0.01   0.65  0.42
   G5   -0.03   0.58  0.33
   X1    0.52   0.39  0.56
   correlación entre factores: 0.35
   ```

5. **¿Se puede factorizar?** KMO de 0,89: sí.
6. **¿Cuántos factores?** Dos autovalores superan al azar (4,21 y 2,19); el tercero, 0,68, queda muy por debajo de 1,16.
7. **Comparar las dos tablas.** Sin rotar, los diez ítems «puros» cargan entre 0,43 y 0,66 en F1 y el signo en F2 separa a los B de los G: es la tabla que confundió al asistente. Con oblimin, los B cargan de 0,64 a 0,78 en F1 y prácticamente nada en F2; los G, al revés. La columna h2, la comunalidad, es **idéntica** en ambas: no cambió lo que se explica, cambió desde dónde se mira.
8. **Leer la correlación entre factores.** Se estima 0,35; la verdadera era 0,30. Con varimax esa información habría quedado prohibida por construcción.
9. **Decidir sobre X1.** Carga 0,52 y 0,39. Su comunalidad es buena (0,56): no es un mal ítem, es un ítem de dos cosas, tal como lo fabricamos. Releído, se entiende: «evito escribir» es bloqueo y «porque temo lo que dirá mi guía» es la relación. Sale de ambas subescalas. Si al comité le interesa, se conserva como indicador aparte o se divide en dos ítems y se prueba en otra muestra.
10. **Redactar.** «En 500 casos (datos sintéticos) se realizó un AFE de 11 ítems sobre correlaciones de Pearson, con extracción por mínimos residuos y rotación oblimin (factor_analyzer, semilla 20263). KMO = 0,89. El análisis paralelo (1000 réplicas, percentil 95) sugirió dos factores, correlacionados 0,35. Los ítems B1 a B5 cargaron entre 0,64 y 0,78 en el primero y G1 a G5 entre 0,58 y 0,81 en el segundo, con cargas cruzadas inferiores a 0,10. X1 cargó en ambos (0,52 y 0,39) y se excluyó de los puntajes. La estructura no se ha sometido a prueba en una muestra independiente».

## Qué sostiene la evidencia y qué no

Que extracción, número de factores y rotación afectan las conclusiones está bien documentado (Fabrigar et al., 1999; Lloret-Segura et al., 2014). Se discuten variantes del análisis paralelo y los cortes de ajuste en AFC. Ninguna versión de la técnica muestra que un factor sea el constructo que tú nombras: dos ítems pueden agruparse solo porque comparten redacción.

## Ejercicios graduados

**Básico.** Un análisis paralelo con nueve ítems entrega autovalores observados 3,60; 1,45; 1,08; 0,71 y autovalores de azar (percentil 95) 1,31; 1,21; 1,13; 1,07. ¿Cuántos factores retienes? ¿Cuántos retendría la regla de «mayor que 1»?

<details><summary>Solución</summary>

Análisis paralelo: dos (3,60 > 1,31 y 1,45 > 1,21; 1,08 no supera 1,13). La regla de mayor que 1 retendría tres. El tercero es del tamaño de lo que produce el azar.

</details>

**Intermedio.** En una solución oblicua, un ítem tiene cargas de patrón 0,60 en F1 y 0,20 en F2, y los factores correlacionan 0,40. La comunalidad con factores oblicuos es λ₁² + λ₂² + 2·λ₁·λ₂·r. Calcúlala junto con la unicidad. ¿Qué habría pasado si sumabas solo los cuadrados?

<details><summary>Solución</summary>

0,36 + 0,04 + 2 × 0,60 × 0,20 × 0,40 = 0,40 + 0,096 = **0,496**. Unicidad: 0,504. Sumando solo cuadrados obtendrías 0,40 y subestimarías lo que los factores explican, porque omites la parte que pasa por su correlación. Es un buen motivo para revisar cómo calcula la comunalidad tu software tras una rotación oblicua; el script de la clase la calcula explícitamente.

</details>

**Avanzado.** En el script, cambia `n = 500` por `n = 90` y ejecútalo con las semillas 1, 2, 3, 4 y 5. Antes de hacerlo, predice qué será estable y qué no. Escribe qué le dirías a alguien que eliminó tres ítems a partir de un AFE con 90 personas.

<details><summary>Solución</summary>

Con factores tan bien definidos, el número de factores y la pertenencia de los ítems de carga alta suelen resistir bastante. Se mueven mucho más las cargas individuales, la correlación entre factores, los ítems más débiles (B5, G5) y, sobre todo, el reparto de X1, que en algunas muestras puede parecer un ítem limpio de un factor. Eliminar ítems por cargas observadas en una sola muestra pequeña es decidir con ruido: hay que reportarlo como exploratorio y comprobarlo en otros datos. Recuerda además que este ejemplo es más favorable que casi cualquier escala real.

</details>

## Errores frecuentes

1. **Interpretar la solución sin rotar.** El primer factor tiende a recogerlo todo por cómo se extrae.
2. **Usar ACP y llamarlo análisis factorial.** Son modelos distintos.
3. **Explorar y confirmar con la misma muestra.** Ese ajuste no es una confirmación.
4. **Creer que el nombre del factor es un resultado.** Es una hipótesis tuya y necesita evidencia externa.

## Prueba de autonomía
Un capítulo ficticio de tesis informa: «Se aplicó la escala de pertenencia (15 ítems sí/no) a 110 estudiantes. Un análisis de componentes principales con rotación varimax mostró cuatro factores con autovalor mayor que 1; se eliminaron cinco ítems con cargas cruzadas. Un análisis factorial confirmatorio en la misma muestra confirmó la estructura (CFI = 0,97)». Sin IA, recorre las cinco decisiones, di qué objetarías en cada una y propón un plan realista para una tesista a la que le quedan seis meses.

## Producto evaluable
Informe de dos páginas de un AFE sobre datos sintéticos o abiertos: script con semilla, análisis paralelo, matriz de patrón completa, correlación entre factores, decisión sobre al menos un ítem dudoso y una limitación.

## Verificación
- ¿Declaraste matriz, extracción, criterio de retención y rotación?
- ¿Mostraste todas las cargas?
- ¿Evitaste llamar confirmación a lo hecho con la misma muestra?

## Profundización
Reconstruye las cinco decisiones en la validación factorial de una escala de tu área y marca las no informadas. Registra autor, fecha, DOI o enlace, sección y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Número de factores | Regla automática | Análisis paralelo | Compara soluciones vecinas |
| Rotación | Sin nombrar | Oblicua, con correlación informada | Explica qué ocultaría la alternativa |
| Ítems dudosos | Los borra o esconde | Informa cargas cruzadas | Lo vincula con la redacción |
| Alcance | «Se validó la escala» | «Se exploró la estructura» | Dice qué muestra independiente falta |

## Fuentes de apoyo

- Fabrigar, L. R., Wegener, D. T., MacCallum, R. C. y Strahan, E. J. (1999). *Evaluating the use of exploratory factor analysis in psychological research*. Psychological Methods, 4(3). [https://doi.org/10.1037/1082-989X.4.3.272](https://doi.org/10.1037/1082-989X.4.3.272) — Las decisiones de diseño y análisis, y qué pasa cuando se toman mal.
- Horn, J. L. (1965). *A rationale and test for the number of factors in factor analysis*. Psychometrika, 30(2). [https://doi.org/10.1007/BF02289447](https://doi.org/10.1007/BF02289447) — Origen del análisis paralelo.
- Lloret-Segura, S., Ferreres-Traver, A., Hernández-Baeza, A. y Tomás-Marco, I. (2014). *El análisis factorial exploratorio de los ítems: una guía práctica, revisada y actualizada*. Anales de Psicología, 30(3). [https://doi.org/10.6018/analesps.30.3.199361](https://doi.org/10.6018/analesps.30.3.199361) — Guía en español, con una versión abreviada al final.

## Para seguir

- [B36C04 — Adaptar una escala a otro idioma o población](B36C04-adaptar-una-escala.md): qué ocurre con esta estructura cuando cambia la población.
- [B36C02 — Fiabilidad: alfa de Cronbach y omega](B36C02-fiabilidad-alfa-y-omega.md): el coeficiente que se calcula después de decidir la estructura.
- [B08C03 — Validez y confiabilidad](../08-evaluacion/B08C03-validez-y-confiabilidad.md): por qué la estructura interna es solo una parte del argumento de validez.
- [Solución orientativa de esta clase](../../solutions/B36C03.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B36C02 · Fiabilidad: alfa de Cronbach y omega](B36C02-fiabilidad-alfa-y-omega.md) | [Bloque 36](README.md) · [Índice](../INDEX.md) | [B36C04 · Adaptar una escala a otro idioma o población →](B36C04-adaptar-una-escala.md) |
<!-- /nav -->
