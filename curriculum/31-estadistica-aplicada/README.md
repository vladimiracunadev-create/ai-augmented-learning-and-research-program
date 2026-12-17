<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 31 — Estadística aplicada

**AI-Augmented Learning and Research Program · 44 bloques · 209 clases · 788 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-209-7c5cff?style=flat-square)](../INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[📋 Clases](../INDEX.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Las clases del bloque 31, en orden](../../assets/diagramas/bloques/B31.svg)
<!-- figura:fin -->


[← Bloque 30 · Nuevos paradigmas de formación e investigación](../30-nuevos-paradigmas-de-formacion-e-investigacion/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 32 · Investigación cualitativa →](../32-investigacion-cualitativa/README.md)

## De qué trata

Este bloque se ocupa de lo que pasa cuando la comparación de dos grupos ya no alcanza: hay una tercera variable de por medio, el desenlace es sí o no, las personas vienen en cursos, faltan respuestas, no hubo sorteo, los datos están ordenados en el tiempo o la pregunta es de predicción. En cada caso un análisis puede correr sin errores y contestar otra cosa que la que se preguntó, o contestarla con una precisión que no tiene.

Son ocho clases y ninguna exige infraestructura especial. Se trabaja con scripts cortos de Python, unos pocos paquetes (numpy, pandas, statsmodels y, en la última clase, scikit-learn) que se pueden instalar en un entorno temporal con uv o con pip, y datos sintéticos. Como los datos se fabrican, casi siempre se conoce la respuesta correcta y se puede ver cuándo un método la recupera y cuándo no.

## Por qué está en este lugar de la ruta

Conviene cursarlo después del bloque de [laboratorios](../07-laboratorios/README.md): da por sabidos el entorno reproducible, la estadística descriptiva y, sobre todo, el valor p, el intervalo de confianza y el tamaño de efecto de [B07C07](../07-laboratorios/B07C07-estadistica-inferencial.md). Ayuda también haber visto [inferencia causal](../04-metodologia-cientifica/B04C05-inferencia-causal.md), porque la decisión de por qué variables ajustar y qué se puede llamar efecto atraviesa varias clases. Y se complementa con [investigación cualitativa](../32-investigacion-cualitativa/README.md), el bloque siguiente, que se ocupa de otro tipo de evidencia.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B31C01 · Regresión lineal](B31C01-regresion-lineal.md) | Ajustar, diagnosticar e informar una regresión múltiple sin atribuir de más a sus coeficientes | 4 | [Ver](../../solutions/B31C01.md) |
| [B31C02 · Regresión logística](B31C02-regresion-logistica.md) | Modelar un desenlace de sí o no y traducirlo a probabilidades y diferencias de riesgo | 4 | [Ver](../../solutions/B31C02.md) |
| [B31C03 · Modelos multinivel](B31C03-modelos-multinivel.md) | Reconocer datos agrupados y analizarlos sin fabricar precisión | 4 | [Ver](../../solutions/B31C03.md) |
| [B31C04 · Datos faltantes](B31C04-datos-faltantes.md) | Hacer una imputación múltiple y acompañarla de un análisis de sensibilidad | 4 | [Ver](../../solutions/B31C04.md) |
| [B31C05 · Cuasiexperimentos](B31C05-cuasiexperimentos.md) | Estimar un efecto con diferencias en diferencias o regresión discontinua, atacando antes sus supuestos | 4 | [Ver](../../solutions/B31C05.md) |
| [B31C06 · Series de tiempo](B31C06-series-de-tiempo.md) | No confundir tendencia con relación y evaluar un pronóstico sin mirar el futuro | 4 | [Ver](../../solutions/B31C06.md) |
| [B31C07 · Estadística bayesiana](B31C07-estadistica-bayesiana.md) | Combinar previa y datos e informar cuánto dependen las conclusiones de lo supuesto | 4 | [Ver](../../solutions/B31C07.md) |
| [B31C08 · Machine learning como método de investigación](B31C08-machine-learning-como-metodo.md) | Evaluar un modelo predictivo sin fuga de datos y contra una línea base | 4 | [Ver](../../solutions/B31C08.md) |

En total son unas 32 horas sugeridas, adaptables. Abre cada solución solo después de tu propio intento.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B31C01 · Regresión lineal

La pregunta es qué dice un coeficiente cuando hay más de una variable en juego. La idea central es que ajustar cambia la comparación: se comparan casos que difieren en el predictor y se parecen en lo demás que entró al modelo. En el ejemplo, unas tutorías a las que van sobre todo quienes llegan peor muestran una asociación de −0,09 puntos sin ajustar y de 1,61 al ajustar por el puntaje de ingreso.

Lo que cuesta es elegir la lista de ajuste antes de ver los coeficientes, no ajustar por mediadores y no leer las variables de control como hallazgos. Prepara B31C02, que repite el ajuste en otra escala, y B31C03, que levanta el supuesto de independencia.

### B31C02 · Regresión logística

Pregunta cómo modelar algo que ocurre o no ocurre y contarlo sin exagerar. La idea central es que la razón de odds no es una razón de riesgos: en el ejemplo, una OR de 2,40 corresponde a pasar de 30,2% a 47,6% de reprobación, es decir, 17,4 puntos más y un riesgo 1,58 veces mayor.

Lo difícil es mantener separados odds, probabilidad, puntos porcentuales y por ciento en cada frase. Se apoya en B31C01 para la idea de ajuste y reaparece en B31C08, donde la logística es una de las líneas base.

### B31C03 · Modelos multinivel

La pregunta es cuántas observaciones tienes de verdad cuando las personas vienen en grupos. La idea central es que quienes comparten curso se parecen, y que ese parecido, medido con la correlación intraclase, infla la varianza. En el ejemplo, 600 estudiantes en 24 cursos dan el mismo coeficiente con los tres análisis, pero el intervalo ingenuo excluye el cero y los dos que respetan los cursos lo incluyen.

Cuesta porque nada en el coeficiente avisa del problema: hay que saberlo desde el diseño. La misma cuestión de la unidad vuelve en B31C05, con colegios, y en B31C08, con personas que aportan varias filas.

### B31C04 · Datos faltantes

Pregunta qué hacer con los huecos sin fingir que se vieron esos datos. La idea central es la imputación múltiple: completar muchas veces con valores plausibles distintos, analizar cada base y combinar con las reglas de Rubin. El ejemplo muestra que rellenar con la media conserva el sesgo y además encoge el error estándar, y que la imputación múltiple recupera la media en un mundo programado como MAR.

Lo que cuesta es aceptar que MAR no se comprueba con los datos observados y fijar un rango de sensibilidad por razones sustantivas. Continúa lo que empezó en [B13C04](../13-analitica-de-aprendizaje/B13C04-datos-faltantes-y-abandono.md).

### B31C05 · Cuasiexperimentos

La pregunta es cuándo se puede hablar de efecto si hubo intervención y no hubo sorteo. La idea central es que diferencias en diferencias y regresión discontinua descansan cada una en un supuesto que hay que escribir y atacar: tendencias paralelas en un caso, continuidad y no manipulación en el otro. Con el supuesto roto, el ejemplo estima 8,3 puntos donde la verdad es 4, y con un intervalo igual de estrecho.

Lo difícil es entender que ese intervalo mide ruido y no protege de un mal diseño. Se apoya en [B04C05](../04-metodologia-cientifica/B04C05-inferencia-causal.md) y conecta con B31C06, para cuando hay muchos periodos y quizá ningún grupo de comparación.

### B31C06 · Series de tiempo

Pregunta qué cambia cuando el orden de las filas contiene información. La idea central es doble: dos series con memoria pueden correlacionarse mucho sin tener nada que ver, y un pronóstico se evalúa con datos posteriores a los de entrenamiento y contra un método ingenuo. En la simulación, cerca de cuatro de cada diez pares de paseos aleatorios independientes superan 0,5 de correlación en valor absoluto, y diferenciados, ninguno.

Lo que cuesta es renunciar a un r = 0,8 que parecía un capítulo. La fuga temporal que aparece aquí es un caso de la fuga de datos que ordena B31C08.

### B31C07 · Estadística bayesiana

La pregunta es qué tan probable es que algo ayude, y que ayude lo suficiente para decidir. La idea central es combinar una previa declarada con los datos y contestar con la posterior. En el ejemplo, con 40 personas por grupo, la probabilidad de que un recordatorio aporte más de 10 puntos es 0,66, 0,58 o 0,16 según la previa; con 400, los datos pesan bastante más.

Cuesta fijar la previa, el umbral y la regla de término antes de mirar, e informar la sensibilidad aunque debilite la conclusión. Se lee junto a [B07C07](../07-laboratorios/B07C07-estadistica-inferencial.md), que presenta el enfoque clásico.

### B31C08 · Machine learning como método de investigación

Pregunta cómo saber si un modelo predice de verdad en casos que no vio. La idea central es validar como se va a usar y comparar contra una línea base. En el ejemplo, con datos sin ninguna señal, un bosque aleatorio obtiene un AUC de 0,95 cuando se reparten filas y de 0,42 cuando se reparten personas.

Lo que cuesta es desconfiar de un buen número, sobre todo si lo produjo código que corre sin errores. Cierra el bloque porque reúne lo anterior: la unidad de B31C03, la fuga temporal de B31C06 y la logística de B31C02 como punto de comparación.

## Al terminar podrás

- Ajustar una regresión lineal múltiple e informar cada coeficiente con unidades, intervalo y lista de ajuste.
- Traducir una razón de odds a riesgos estandarizados, diferencia de riesgos y razón de riesgos.
- Reconocer datos anidados, calcular el efecto de diseño y elegir un análisis que respete los grupos.
- Hacer una imputación múltiple, combinarla con las reglas de Rubin y acompañarla de un ajuste delta.
- Estimar un efecto con diferencias en diferencias o regresión discontinua y poner a prueba su supuesto.
- Evaluar un pronóstico con datos posteriores y contra un método ingenuo.
- Informar una distribución posterior con su intervalo de credibilidad y su sensibilidad a la previa.
- Detectar fuga de datos en un modelo predictivo y validarlo según su uso real.

## El hilo entre las clases

El bloque va levantando, uno por uno, los supuestos de un análisis sencillo. Primero entra **otra variable** que puede cambiar la comparación (01) y después un **desenlace que no es numérico** y obliga a cuidar la escala (02). Luego dejan de ser ciertas la **independencia de las filas** (03) y la **completitud de los datos** (04). Con eso se enfrenta la pregunta por el **efecto sin sorteo** (05) y los datos en que **el orden importa** (06). Las dos últimas clases cambian la forma de responder: decir **cuán probable es algo dado lo que se supuso** (07) y decir **cuán bien se puede predecir en casos nuevos** (08).

## Debates abiertos

No hay acuerdo completo sobre varias decisiones del bloque: cuántos grupos bastan para un modelo multinivel, qué regla de tamaño muestral usar en regresión logística, si conviene informar razones de odds o efectos en probabilidades, qué delta es plausible cuando faltan datos y cómo elegir una previa. También se discute cuánto tranquiliza que unas tendencias previas parezcan paralelas, dado que esas pruebas pueden tener poca potencia, y hasta dónde una buena validación interna dice algo sobre el funcionamiento de un modelo en otra institución o en otro año.

## Cómo estudiar el bloque

Haz B31C01 antes que el resto y, en lo posible, sigue el orden. En cada clase escribe tu predicción antes de ejecutar el script, ejecútalo y recién después lee la interpretación; luego cambia un supuesto o la semilla y explica qué se movió. Usa la IA para pedir pistas, objeciones y explicaciones de errores; reserva para ti la lista de ajuste, la unidad de análisis, la previa, la forma de validar y cada verbo causal del informe.

## Para dar el bloque por cerrado

El producto es un informe de unas dos páginas sobre una pregunta propia, con datos sintéticos o públicos y el método del bloque que le corresponda: justificación del método, script con semilla, resultado principal con su incertidumbre, una comprobación o análisis alternativo y un párrafo de alcance.

Comprueba antes de cerrar:

- [ ] Otra persona regeneró las cifras principales con lo que entregaste.
- [ ] La incertidumbre está calculada en la unidad correcta y el informe dice cuántos grupos y cuántas filas hay.
- [ ] Los datos faltantes, los supuestos y, si las hay, las previas están declarados.
- [ ] Ningún resultado predictivo se informa sin línea base ni con fuga de datos conocida.
- [ ] Ninguna frase del informe afirma causalidad que el diseño no sostenga.
- [ ] Todos los datos sintéticos están rotulados como tales.

<!-- pie:inicio -->
---

<div align="center">

**Pregunta · intenta · contrasta · defiende · corrige**

**[Inicio](../../README.md)** · **[Índice](../INDEX.md)** · **[Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](../../docs/GLOSARIO.md)** · **[Fuentes](../../docs/FUENTES.md)** · **[Roadmap](../../docs/ROADMAP.md)** ·
**[Cambios](../../CHANGELOG.md)** · **[Contribuir](../../CONTRIBUTING.md)** · **[Seguridad](../../SECURITY.md)** ·
**[Soporte](../../SUPPORT.md)** · **[Licencias](../../LICENSING_AUDIT.md)**

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 🎓 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
