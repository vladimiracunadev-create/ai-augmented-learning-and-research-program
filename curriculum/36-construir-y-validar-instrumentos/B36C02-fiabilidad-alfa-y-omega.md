<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B36C01 · Del constructo a los ítems](B36C01-del-constructo-a-los-items.md) | [Bloque 36](README.md) · [Índice](../INDEX.md) | [B36C03 · Análisis factorial →](B36C03-analisis-factorial.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B36C02 — Fiabilidad: alfa de Cronbach y omega

Bloque: Construir y validar instrumentos · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Calcular, elegir e informar alfa y omega sabiendo qué suponen y qué no pueden demostrar.

## Concepto y glosario
La **fiabilidad** (también se dice confiabilidad) es la parte de la variación de un puntaje que no se debe a error de medición. **Alfa de Cronbach** y **omega** la estiman con una sola aplicación, a partir de cuánto covarían los ítems de una escala: alfa usa varianzas y covarianzas bajo supuestos bastante estrictos; omega usa las cargas de un modelo factorial, es decir, cuánto se relaciona cada ítem con la dimensión común.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Antes de ejecutar el script del ejemplo trabajado, escribe qué alfa esperas para doce ítems que en realidad miden dos cosas casi independientes. Ejecútalo, compara con tu predicción y después cambia la correlación entre factores de `0.15` a `0.60`.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Matriz de correlaciones de doce ítems ficticios con dos bloques separados, junto a los coeficientes: alfa de 0,78 para los doce ítems juntos y alfa de 0,81 y 0,79 para cada subescala](../../assets/diagramas/clases/B36C02.svg)

## Caso de apertura

Daniela aplicó a 400 estudiantes de posgrado una escala de doce ítems llamada «malestar con la tesis» y le pidió a un asistente de IA «la confiabilidad». Respuesta: alfa de 0,78, «consistencia aceptable, la escala mide un único constructo».

Pero seis ítems hablan de bloquearse al escribir y seis de la relación con quien guía la tesis. Alguien con un bloqueo severo y una guía excelente obtiene el mismo total que alguien que escribe sin problemas y lleva meses sin respuesta de su guía. El alfa era correcto; la frase, falsa. Los datos son sintéticos y están construidos para que ocurra eso.

> 💡 **Ejemplo breve.** Junta cinco preguntas sobre cuánto cocinas y cinco sobre cuánto corres. Cada grupo correlaciona por dentro. El alfa de las diez puede ser respetable, y el «puntaje de cocinar-correr» seguirá sin significar nada.

## Conceptos clave en detalle

**Alfa de Cronbach.** Para *k* ítems, alfa = k/(k − 1) × (1 − suma de las varianzas de los ítems / varianza del total). *Definición operacional:* estima la fiabilidad del puntaje suma si hay una dimensión, errores no correlacionados y todos los ítems aportan por igual (**tau-equivalencia**). *Contraejemplo:* usarlo como prueba de la unidimensionalidad que supone.

**Omega.** Con un factor, cargas estandarizadas λ y errores no correlacionados, omega = (Σλ)² / [(Σλ)² + Σ(1 − λ²)]. *Definición operacional:* permite que cada ítem tenga su propia carga. *Contraejemplo:* calcularlo sobre ítems de dos dimensiones; devuelve un número y el modelo es falso.

**Unidimensionalidad.** Que una sola variable latente baste para explicar por qué los ítems correlacionan. *Definición operacional:* se examina con correlaciones y análisis factorial, antes de sumar. *Contraejemplo:* «alfa mayor que 0,70, luego es unidimensional».

**Error estándar de medición.** La fiabilidad traducida a puntos: desviación estándar × √(1 − fiabilidad). *Definición operacional:* cuánto podría moverse el puntaje de una persona por puro error. *Contraejemplo:* derivar a alguien a atención por un punto sobre el corte cuando el error es de tres.

## Desarrollo

### Primero, qué fiabilidad necesitas

[B08C03](../08-evaluacion/B08C03-validez-y-confiabilidad.md) ya estableció que la confiabilidad se estima respecto de una fuente de variación concreta. Alfa y omega cubren una: la consistencia entre ítems en una aplicación. La estabilidad en el tiempo exige aplicar dos veces; el acuerdo entre codificadores, kappa o correlación intraclase. Sijtsma (2009) advierte además que los estadísticos de una sola administración informan poco sobre la precisión con que se mide a cada persona.

### Qué hace alfa por dentro

Alfa **crece con la correlación promedio entre ítems** y **crece con el número de ítems**. Con muchos ítems, una correlación promedio modesta da un alfa de buen aspecto, aunque ese promedio mezcle dos grupos altos con correlaciones cercanas a cero. Schmitt (1996) mostró precisamente que alfa no mide homogeneidad ni unidimensionalidad.

### Cuándo omega

Con cargas muy desiguales, alfa tiende a **subestimar** la fiabilidad; con errores correlacionados (dos ítems casi idénticos), puede **sobrestimarla**. Dunn, Baguley y Brunsden (2014) proponen omega con intervalo de confianza como alternativa práctica, y McNeish (2018) revisa esta y otras. Omega depende de que el modelo factorial sea razonable, y con cargas parecidas sale casi igual que alfa.

### Qué valor basta

No hay umbral universal. El 0,70 de tantas tesis es una convención, y lo satisfactorio depende del uso (Schmitt, 1996): comparar promedios de grupos grandes tolera más error que clasificar personas. Un valor sobre 0,95 tampoco es un premio: suele indicar ítems redundantes.

### Los malos usos frecuentes

1. **Alfa como prueba de unidimensionalidad.** El caso de Daniela.
2. **Alfa del total de un instrumento con subescalas.** Cronbach (1951) ya indicaba que los tests divisibles en subtests distintos debían dividirse antes de usar la fórmula.
3. **No recodificar los ítems invertidos.** Alfa se desploma y alguien elimina un ítem sano.
4. **Subirlo con ítems redundantes.** La fórmula lee la repetición como consistencia.
5. **Borrar ítems hasta que suba.** «Alfa si se elimina el ítem» optimiza sobre el ruido de tu muestra.
6. **Citar el alfa de otro estudio como propio.** La fiabilidad es de unos puntajes en una población.
7. **Informarlo sin intervalo con muestras pequeñas.**
8. **Aplicarlo a un índice formativo**, cuyos componentes no tienen por qué correlacionar.
9. **Rescatar un alfa bajo citando críticas a alfa**, sin cambiar el análisis, algo que McNeish (2018) reprocha expresamente.

### Cómo informarlo

Qué puntaje, cuántos ítems, n, evidencia de dimensionalidad, coeficiente con intervalo y método, software con versión e ítems eliminados con su motivo.

## Ejemplo trabajado paso a paso

Reproduzcamos el problema de Daniela. Todos los datos son sintéticos: conocemos la verdad porque la fabricamos.

1. **Construir los datos.** 400 personas, dos factores con correlación 0,15, seis ítems por factor, cargas entre 0,55 y 0,80, respuestas de 1 a 5.
2. **Predecir.** Anota qué alfa esperas para los doce ítems juntos.
3. **Ejecutar.** Guarda esto como `fiabilidad.py`. Necesita numpy: con uv, `uv run --no-project --with numpy python fiabilidad.py`; sin uv, `pip install numpy` en un entorno virtual. Tarda unos segundos por el bootstrap (remuestreo con reemplazo para obtener intervalos, visto en [B07C07](../07-laboratorios/B07C07-estadistica-inferencial.md)).

   ```python
   import numpy as np

   rng = np.random.default_rng(20261)
   n = 400

   # Datos sintéticos: dos factores casi independientes, seis ítems cada uno
   factores = rng.multivariate_normal([0, 0], [[1, 0.15], [0.15, 1]], size=n)
   cargas = np.zeros((12, 2))
   cargas[:6, 0] = [0.80, 0.75, 0.70, 0.65, 0.60, 0.55]  # bloqueo al escribir
   cargas[6:, 1] = [0.80, 0.75, 0.70, 0.65, 0.60, 0.55]  # relación con quien guía
   unico = np.sqrt(1 - (cargas**2).sum(axis=1))
   continuo = factores @ cargas.T + rng.normal(size=(n, 12)) * unico
   x = np.clip(np.round(3 + 1.1 * continuo), 1, 5)  # respuestas de 1 a 5


   def alfa(d):
       k = d.shape[1]
       return k / (k - 1) * (1 - d.var(axis=0, ddof=1).sum() / d.sum(axis=1).var(ddof=1))


   def omega(d):
       """Omega de un factor, extraído con ejes principales iterados."""
       r = np.corrcoef(d, rowvar=False)
       h2 = 1 - 1 / np.diag(np.linalg.inv(r))
       for _ in range(500):
           reducida = r.copy()
           np.fill_diagonal(reducida, h2)
           val, vec = np.linalg.eigh(reducida)
           lam = vec[:, -1] * np.sqrt(val[-1])
           if np.abs(lam**2 - h2).max() < 1e-7:
               break
           h2 = lam**2
       comun = lam.sum() ** 2
       return comun / (comun + (1 - lam**2).sum())


   def intervalo(f, d, reps=1000):
       v = [f(d[rng.integers(0, len(d), len(d))]) for _ in range(reps)]
       return np.percentile(v, [2.5, 97.5])


   a, b = x[:, :6], x[:, 6:]
   print(f"alfa, 12 ítems juntos: {alfa(x):.2f}")
   for nombre, d in [("bloqueo", a), ("guía", b)]:
       for coef, f in [("alfa", alfa), ("omega", omega)]:
           lo, hi = intervalo(f, d)
           print(f"{nombre:8} {coef:5} {f(d):.2f}  IC 95 % [{lo:.2f}; {hi:.2f}]")

   r = np.corrcoef(x, rowvar=False)
   arriba = np.triu_indices(6, 1)
   print(f"r media dentro de bloqueo: {r[:6, :6][arriba].mean():.2f}")
   print(f"r media dentro de guía:    {r[6:, 6:][arriba].mean():.2f}")
   print(f"r media entre subescalas:  {r[:6, 6:].mean():.2f}")
   print(f"r entre los dos puntajes:  {np.corrcoef(a.sum(1), b.sum(1))[0, 1]:.2f}")

   print("\nCuatro malos usos")
   invertido = a.copy()
   invertido[:, 0] = 6 - invertido[:, 0]
   print(f"bloqueo, un ítem invertido sin recodificar: {alfa(invertido):.2f}")
   tres = a[:, 3:]
   copias = np.column_stack([tres, tres[:, [0, 0, 0]]])
   print(f"tres ítems débiles:                         {alfa(tres):.2f}")
   print(f"los mismos, con uno repetido tres veces:    {alfa(copias):.2f}")
   print(f"los 12 ítems repetidos hasta llegar a 24:   {alfa(np.hstack([x, x])):.2f}")
   dos = x[:30, :6]
   lo, hi = intervalo(alfa, dos)
   print(f"bloqueo con solo 30 personas:               {alfa(dos):.2f}  IC 95 % [{lo:.2f}; {hi:.2f}]")
   ```

4. **Leer la salida.** Al escribir esta clase, el script imprimió:

   ```text
   alfa, 12 ítems juntos: 0.78
   bloqueo  alfa  0.81  IC 95 % [0.78; 0.83]
   bloqueo  omega 0.81  IC 95 % [0.78; 0.84]
   guía     alfa  0.79  IC 95 % [0.76; 0.82]
   guía     omega 0.80  IC 95 % [0.77; 0.82]
   r media dentro de bloqueo: 0.41
   r media dentro de guía:    0.39
   r media entre subescalas:  0.09
   r entre los dos puntajes:  0.18

   Cuatro malos usos
   bloqueo, un ítem invertido sin recodificar: 0.38
   tres ítems débiles:                         0.57
   los mismos, con uno repetido tres veces:    0.90
   los 12 ítems repetidos hasta llegar a 24:   0.90
   bloqueo con solo 30 personas:               0.84  IC 95 % [0.72; 0.91]
   ```

   La semilla está fija; con otra versión de numpy, algún decimal podría moverse.

5. **Mirar el 0,78.** Pasa el umbral habitual de 0,70. Sin embargo, los ítems de un grupo correlacionan en promedio 0,09 con los del otro, y los dos puntajes, 0,18. Sumarlos borra la información que a Daniela le interesa.
6. **Informar por dimensión.** Bloqueo: 0,81. Relación con quien guía: 0,79. Con cargas no muy distintas entre sí, omega y alfa prácticamente coinciden: pasar a omega no habría descubierto nada. Lo que descubrió el problema fue mirar la dimensionalidad.
7. **Leer los malos usos.** Olvidar recodificar *un* ítem de seis baja alfa de 0,81 a 0,38. Repetir tres veces la misma columna lo sube de 0,57 a 0,90 sin una sola observación nueva sobre nadie. Duplicar la escala bidimensional la lleva de 0,78 a 0,90: el mismo defecto, con mejor nota. Y con 30 personas, el 0,84 viene con un intervalo de 0,72 a 0,91.
8. **Redactar.** «La estructura de dos dimensiones se examinó antes de calcular fiabilidad. En 400 casos (datos sintéticos), la subescala de bloqueo al escribir obtuvo omega = 0,81 (IC 95 % bootstrap: 0,78 a 0,84) y la de relación con quien guía, omega = 0,80 (0,77 a 0,82); ejes principales, un factor por subescala, 1000 remuestras, semilla 20261. No se calculó un puntaje total, dado que las subescalas correlacionan 0,18. No se evaluó estabilidad temporal».
9. **Declarar el atajo.** La función `omega` trata las respuestas de 1 a 5 como numéricas. Con pocas categorías o distribuciones muy asimétricas se recomienda trabajar con correlaciones policóricas, que estiman la relación entre las variables continuas subyacentes. Para la tesis real, contrasta con un paquete mantenido (por ejemplo, `psych` en R o JASP) y anota cuál usaste.

## Qué sostiene la evidencia y qué no

Que alfa no demuestra unidimensionalidad, que crece con el número de ítems y que sus supuestos suelen incumplirse está bien establecido (Schmitt, 1996; Sijtsma, 2009; McNeish, 2018). Se sigue discutiendo cuál debe ser el coeficiente por defecto. Ningún valor de ninguno de ellos es evidencia de que la escala mida lo que su nombre dice.

## Ejercicios graduados

**Básico.** Una tesis dice: «La escala es válida y unidimensional (α = 0,91; 34 ítems)». ¿Qué se sostiene?

<details><summary>Solución</summary>

Que el puntaje suma tiene una consistencia interna estimada alta en esa muestra, con las reservas de los supuestos. Nada sobre validez. Nada sobre unidimensionalidad: con 34 ítems, un alfa de 0,91 es compatible con varias dimensiones. Faltan análisis factorial, intervalo y n.

</details>

**Intermedio.** Una subescala unidimensional de cuatro ítems tiene cargas estandarizadas de 0,8; 0,7; 0,6 y 0,5, y errores no correlacionados. Calcula omega a mano.

<details><summary>Solución</summary>

Σλ = 2,6, así que (Σλ)² = 6,76. Las varianzas únicas son 1 − λ²: 0,36; 0,51; 0,64 y 0,75, que suman 2,26. Omega = 6,76 / (6,76 + 2,26) = 6,76 / 9,02 ≈ **0,75**.

</details>

**Avanzado.** En el script, cambia la correlación entre factores de `0.15` a `0.60`. Predice qué pasará con el alfa de los doce ítems, con los alfas por subescala y con la decisión de sumar. Ejecútalo y argumenta.

<details><summary>Solución</summary>

El alfa de los doce sube, porque suben las correlaciones entre ítems de grupos distintos. Los alfas por subescala cambian poco (solo por azar de la simulación), porque dentro de cada factor el modelo es el mismo. Que el total tenga mejor alfa no decide que haya que sumar: con factores que correlacionan 0,60 puede defenderse un puntaje general para algunas preguntas, con un modelo que lo represente, y seguirá siendo engañoso si la hipótesis de la tesis es que bloqueo y relación con la guía tienen consecuencias distintas.

</details>

## Errores frecuentes

1. **Calcular fiabilidad antes de mirar la dimensionalidad.**
2. **Tratar 0,70 como aprobado**, sin pensar qué decisión tomarás con el puntaje.
3. **Eliminar ítems hasta maximizar alfa**, sobreajustando a tu muestra.
4. **Aceptar la interpretación que una IA escribe junto al número.** El cálculo puede estar bien y la frase no.

## Prueba de autonomía
Un informe ficticio de tesis dice: «Se aplicó un cuestionario de 20 ítems sobre clima de laboratorio a 38 doctorandos. Diez ítems tratan sobre carga de trabajo y diez sobre trato del equipo; tres están redactados en sentido inverso. Se eliminaron seis ítems hasta lograr α = 0,89, lo que confirma que el instrumento es válido y unidimensional». Sin IA, enumera los problemas, ordénalos por gravedad y reescribe el párrafo con lo que debería haberse hecho e informado.

## Producto evaluable
Informe de una página sobre la fiabilidad de una escala con datos sintéticos propios o abiertos: examen de dimensionalidad, coeficiente por puntaje con intervalo, script con semilla, salida real y una limitación.

## Verificación
- ¿Miraste la estructura antes de calcular un coeficiente?
- ¿Hay un coeficiente con intervalo por cada puntaje que interpretas?
- ¿Tu redacción evita «válido» y «unidimensional»?

## Profundización
Audita con los nueve malos usos un artículo de tu área que informe alfa. Registra autor, fecha, DOI o enlace, sección y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Dimensionalidad | La infiere desde alfa | La examina antes | Justifica qué puntajes se pueden formar |
| Coeficiente | Alfa por costumbre | Explica sus supuestos | Comprueba supuestos y compara estimadores |
| Precisión | Un número sin n | n e intervalo | Añade error estándar de medición |
| Informe | «Confiable y válida» | Acota a consistencia interna | Script reproducible y límites |

## Fuentes de apoyo

- Cronbach, L. J. (1951). *Coefficient alpha and the internal structure of tests*. Psychometrika, 16(3). [https://doi.org/10.1007/BF02310555](https://doi.org/10.1007/BF02310555) — El artículo original; el resumen ya advierte sobre los tests divisibles en subtests.
- Schmitt, N. (1996). *Uses and abuses of coefficient alpha*. Psychological Assessment, 8(4). [https://doi.org/10.1037/1040-3590.8.4.350](https://doi.org/10.1037/1040-3590.8.4.350) — Alfa no es homogeneidad, y lo satisfactorio depende del uso.
- Sijtsma, K. (2009). *On the use, the misuse, and the very limited usefulness of Cronbach's alpha*. Psychometrika, 74(1). [https://doi.org/10.1007/s11336-008-9101-0](https://doi.org/10.1007/s11336-008-9101-0) — La crítica de fondo, como fiabilidad y como índice de estructura.
- Dunn, T. J., Baguley, T. y Brunsden, V. (2014). *From alpha to omega: A practical solution to the pervasive problem of internal consistency estimation*. British Journal of Psychology, 105(3). [https://doi.org/10.1111/bjop.12046](https://doi.org/10.1111/bjop.12046) — Introducción práctica a omega y sus intervalos.
- McNeish, D. (2018). *Thanks coefficient alpha, we'll take it from here*. Psychological Methods, 23(3). [https://doi.org/10.1037/met0000144](https://doi.org/10.1037/met0000144) — Tutorial sobre alternativas, con ejemplos.

## Para seguir

- [B36C03 — Análisis factorial](B36C03-analisis-factorial.md): cómo se examina la dimensionalidad que aquí se exigió.
- [B08C03 — Validez y confiabilidad](../08-evaluacion/B08C03-validez-y-confiabilidad.md): qué más hace falta para sostener un uso.
- [B36C01 — Del constructo a los ítems](B36C01-del-constructo-a-los-items.md): la definición que no conviene recortar para subir un coeficiente.
- [Solución orientativa de esta clase](../../solutions/B36C02.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B36C01 · Del constructo a los ítems](B36C01-del-constructo-a-los-items.md) | [Bloque 36](README.md) · [Índice](../INDEX.md) | [B36C03 · Análisis factorial →](B36C03-analisis-factorial.md) |
<!-- /nav -->
