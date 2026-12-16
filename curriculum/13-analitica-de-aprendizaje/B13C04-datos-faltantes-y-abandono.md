<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B13C03 · Interpretación y mejora continua](B13C03-interpretacion-y-mejora-continua.md) | [Bloque 13](README.md) · [Índice](../INDEX.md) | [B14C01 · Integridad, autoría y datos →](../14-etica-seguridad-y-gobernanza/B14C01-integridad-autoria-y-datos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B13C04 — Datos faltantes y abandono

Bloque: Analítica de aprendizaje · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Analizar quién deja de aparecer y qué sesgo introduce.

Resultado de aprendizaje: al terminar podrás reconstruir el flujo de participantes de un estudio educativo, razonar sobre por qué faltan sus datos y reportar cuánto depende la conclusión de lo que supongas sobre quienes no están.

## Concepto y glosario
Un dato faltante es un valor que debía existir según el diseño y no se observó. El abandono es una de sus causas. La pregunta central es si la probabilidad de faltar está relacionada con aquello que se quiere medir: cuando lo está, analizar solo a quienes quedan cambia la respuesta.

**En palabras sencillas:** si preguntas qué tal estuvo la fiesta a quienes seguían ahí a las cuatro de la mañana, sabrás qué opinan quienes no se fueron.

![Cómo cambia la media de un grupo ficticio según lo que se suponga sobre quienes abandonaron](../../assets/diagramas/clases/B13C04.svg)

## Caso de apertura

Un curso vespertino de programación probó durante doce semanas un formato intensivo con tutor de IA. El informe final dice: «quienes cursaron con tutor promediaron 78 en la prueba final, contra 71 de la cohorte anterior». La coordinadora debe decidir esta semana si contrata licencias por un año.

En la lista de asistencia hay algo que el informe no menciona. Empezaron 40 personas y rindieron la prueba final 25. De las 15 que faltan, varias dejaron de conectarse en la semana cuatro, justo después de la primera entrega larga. La cohorte anterior también empezó con 40 y la rindieron 36.

El 78 es correcto. La decisión es si ese número describe lo que le ocurre a una persona que se inscribe, que es lo que la coordinadora va a comprar. Y lo difícil es que las 15 personas no dejaron un puntaje: cualquier cosa que se diga de ellas contiene un supuesto. Todos los datos son ficticios.

## Conceptos clave en detalle

**Ausencia completamente al azar (MCAR).** La probabilidad de faltar no depende de ninguna característica, observada o no. *Definición operacional:* quienes faltan son, en expectativa, una submuestra cualquiera; por ejemplo, se perdió un lote de hojas elegido por accidente. *Contraejemplo:* quienes faltan tenían peor pretest.

**Ausencia al azar condicional (MAR).** La probabilidad de faltar puede depender de variables observadas y, una vez tenidas en cuenta, no del valor que falta. *Definición operacional:* dentro de cada estrato observado, por ejemplo «trabaja» o «no trabaja», quienes faltan se parecen a quienes están. *Contraejemplo:* dentro del mismo estrato abandonan justamente quienes habrían reprobado.

**Ausencia no al azar (MNAR).** La probabilidad de faltar depende del propio valor no observado, incluso tras condicionar en lo observado. *Definición operacional:* puedes describir un mecanismo por el que un mal resultado futuro causa la ausencia. *Contraejemplo:* una persona que se mudó de país por razones ajenas al curso. Los datos observados por sí solos no permiten distinguir MAR de MNAR.

**Análisis de sensibilidad.** Recalcular la conclusión bajo distintos supuestos explícitos sobre los valores ausentes. *Definición operacional:* se reporta una tabla supuesto–resultado y el punto en que la conclusión cambia. *Contraejemplo:* imputar la media una vez y presentar el resultado como si fueran datos.

## Desarrollo

### Primero, el flujo

Antes de cualquier media se reconstruye el recorrido: cuántas personas eran elegibles, cuántas empezaron, cuántas estaban en cada hito, cuántas aportan el resultado y por qué salió cada una cuando se sabe. La forma de la curva sugiere mecanismos. Una caída concentrada tras una actividad concreta invita a revisar esa actividad; un goteo parejo sugiere causas externas; una caída en el día de la prueba sugiere evitación de la prueba.

### Después, los supuestos

Con el flujo a la vista hay cuatro familias de análisis, y cada una compra algo con un supuesto distinto:

| Método | Qué supone | Qué puede salir mal |
|---|---|---|
| Solo casos completos | En general, algo cercano a MCAR | Sobreestimar si se van los de peor pronóstico |
| Reponderar o imputar con covariables | MAR dadas esas covariables | Falla si la causa relevante no se midió |
| Imputación múltiple | MAR y un modelo razonable; propaga incertidumbre | Aparenta rigor con un modelo malo (Sterne et al., 2009) |
| Cotas y puntos de quiebre | Solo un rango de valores posibles | Los intervalos pueden ser tan anchos que no decidan |

Para un piloto pequeño, las cotas suelen ser lo más honesto: no requieren fingir que se conoce el mecanismo. El **punto de quiebre** es especialmente útil para decidir: se calcula qué media tendrían que haber obtenido los ausentes para que la conclusión desaparezca, y luego se pregunta si ese valor es plausible.

### Y antes de todo, la prevención

Ningún análisis recupera lo que no se recogió; Little et al. (2012) insisten, para ensayos clínicos, en que la prevención por diseño es la defensa principal. En educación eso se traduce en decisiones baratas: acordar desde el inicio que quien deja el curso puede rendir igual la prueba final; acortar la medición; registrar la razón de salida con una sola pregunta opcional; y separar «dejó la intervención» de «dejó de aportar datos». Todo ello respetando que nadie está obligado a explicar por qué se va.

## Ejemplo trabajado paso a paso

Retomamos el caso **ficticio**: 40 inician con tutor, 25 rinden, media observada 78. Referencia: 40 inician, 36 rinden, media observada 71. Pregunta: ¿es mejor el resultado por persona que empieza?

1. **Tasas de observación.** Tutor: 25/40 = 62,5 %. Referencia: 36/40 = 90 %.
2. **Sumas observadas.** Tutor: 25 × 78 = 1.950. Referencia: 36 × 71 = 2.556.
3. **Escenario «ausentes iguales a presentes».** Las medias quedan en 78 y 71. Ventaja: +7.
4. **Escenario «ausentes en 55».** Tutor: (1.950 + 15 × 55)/40 = 2.775/40 = 69,375. Referencia: (2.556 + 4 × 55)/40 = 2.776/40 = 69,4. Ventaja: prácticamente cero (−0,025).
5. **Escenario «ausentes en 45».** Tutor: (1.950 + 675)/40 = 65,625. Referencia: (2.556 + 180)/40 = 68,4. Ventaja: −2,775.
6. **Punto de quiebre.** Si los ausentes de ambos grupos tuvieran la misma media m, la ventaja es (1.950 + 15m)/40 − (2.556 + 4m)/40 = (11m − 606)/40. Se anula en m = 606/11 ≈ 55,1. **Si quienes no rindieron habrían promediado menos de unos 55 puntos, la ventaja se invierte.**
7. **Plausibilidad.** ¿Es verosímil que personas que abandonaron en la semana cuatro de doce hubieran sacado menos de 55? Sí, bastante. La conclusión depende de ellas.
8. **Redacción.** «Entre quienes rindieron, la media fue 7 puntos mayor con tutor. Rindió el 62,5 % frente al 90 % en la referencia. La ventaja desaparece si las personas sin prueba hubieran promediado unos 55 puntos o menos. Recomendamos no contratar por un año sobre esta base e investigar la salida de la semana cuatro».

Nota: la referencia es una cohorte anterior, así que incluso sin datos faltantes la comparación no sería causal.

## Qué sostiene la evidencia y qué no

**Sostiene** que el mecanismo de ausencia determina qué análisis pueden ser válidos (Rubin, 1976, es el punto de partida formal) y que excluir a quien falta puede sesgar estimaciones en cualquier dirección.

**No sostiene** que exista un porcentaje de pérdida por debajo del cual no haya que preocuparse: un 5 % muy selectivo puede importar más que un 20 % accidental. Tampoco que un método de imputación resuelva un problema MNAR, ni que se pueda comprobar MAR mirando solo los datos observados. Y un aumento de abandono no prueba por sí mismo que la intervención sea mala: puede haber cambiado la población o el momento.

## Laboratorio guiado

Copia [el dataset sintético](../../datasets/synthetic_learning.csv) a una carpeta de trabajo propia. Este programa mínimo, de biblioteca estándar, calcula la media de retención de IA directa agregando personas ausentes hipotéticas:

```python
observados = [62, 65, 61]
for ausentes in (0, 1, 3):
    for supuesto in (45, 60, 75):
        valores = observados + [supuesto] * ausentes
        print(ausentes, supuesto, round(sum(valores) / len(valores), 2))
```

Ejecútalo y explica por qué las tres primeras filas son iguales. Después modifica el script para leer el CSV con el módulo `csv`, inventa (y rotula como inventadas) dos salidas en una modalidad y busca el punto de quiebre frente a otra. Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Autonomía y transferencia

Sin IA: un club de lectura en línea anuncia que «el 92 % de quienes terminaron nuestro curso de lectura rápida duplicó su velocidad». Empezaron 500 personas y terminaron 60. Escribe en media página qué se puede afirmar, qué no, qué dos mecanismos de ausencia consideras, cuál es la cota inferior del porcentaje de inscritas que duplicó su velocidad y qué tres datos pedirías.

## Producto evaluable

Informe de dos páginas con diagrama de flujo de participantes, comparación inicial entre quienes quedaron y quienes salieron, tabla de sensibilidad con punto de quiebre y una recomendación.

## Verificación
- ¿El producto cumple el objetivo «analizar quién deja de aparecer y qué sesgo introduce»?
- ¿Cada valor supuesto está rotulado como supuesto?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica como MCAR, MAR o MNAR plausible: (a) se borró por error la carpeta de entregas de un martes; (b) rinden menos quienes trabajan de noche, dato registrado al inscribirse, y entre quienes trabajan de noche la ausencia no guarda relación con su nivel; (c) no se presentan quienes sienten que van a reprobar.

<details><summary>Solución</summary>

(a) MCAR, siempre que ese martes no correspondiera a un grupo particular. (b) MAR condicionado en trabajo nocturno. (c) MNAR: el resultado que se habría obtenido influye en la ausencia.

</details>

**Ejercicio 2 (intermedio).** En un grupo ficticio de 30 personas rinden 24 con media 66 en escala 0–100. Sin ningún supuesto sobre las otras 6 salvo la escala, ¿entre qué valores está la media de las 30?

<details><summary>Solución</summary>

Suma observada: 24 × 66 = 1.584. Cota inferior, ausentes en 0: 1.584/30 = 52,8. Cota superior, ausentes en 100: (1.584 + 600)/30 = 72,8. La media está entre 52,8 y 72,8: un 20 % de ausencia abre un intervalo de 20 puntos.

</details>

**Ejercicio 3 (avanzado).** Grupo A: 50 inician, 45 rinden, media 70. Grupo B: 50 inician, 30 rinden, media 76. Supón que los ausentes de ambos grupos tienen la misma media m. Encuentra el punto en que desaparece la ventaja de B.

<details><summary>Solución</summary>

Media de A: (45 × 70 + 5m)/50 = (3.150 + 5m)/50. Media de B: (30 × 76 + 20m)/50 = (2.280 + 20m)/50. Se igualan cuando 3.150 + 5m = 2.280 + 20m, es decir, 15m = 870 y m = 58. Con ausentes por debajo de 58, A supera a B. El supuesto de igual m en ambos grupos es a su vez discutible y conviene variarlo.

</details>

## Errores frecuentes

1. **Reportar la media sin el denominador inicial.** Oculta el resultado más importante del estudio.
2. **Imputar ceros o la media en silencio.** Ambas cosas son supuestos fuertes; la segunda además reduce artificialmente la variación.
3. **Concluir MCAR porque los grupos se parecen en el pretest.** Lo no medido puede diferir.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Flujo | Solo n final | n por hito | Razones de salida cuando se conocen |
| Mecanismo | No se discute | MCAR, MAR y MNAR razonados | Vincula la forma de la curva con una hipótesis comprobable |
| Sensibilidad | Un solo número | Tabla de escenarios | Punto de quiebre y juicio de plausibilidad |
| Recomendación | Ignora la ausencia | Condicionada a ella | Propone prevención para la próxima cohorte |

## Fuentes de apoyo

- Rubin, D. B. (1976). *Inference and missing data*. Biometrika. [DOI 10.1093/biomet/63.3.581](https://doi.org/10.1093/biomet/63.3.581) — Origen de la formalización de cuándo puede ignorarse el mecanismo de ausencia. Lee introducción y definiciones.
- Sterne, J. A. C. et al. (2009). *Multiple imputation for missing data in epidemiological and clinical research: potential and pitfalls*. BMJ. [DOI 10.1136/bmj.b2393](https://doi.org/10.1136/bmj.b2393) — Exposición accesible de MCAR, MAR y MNAR y de los riesgos de imputar. Lee los recuadros y las pautas de reporte.
- Little, R. J. et al. (2012). *The Prevention and Treatment of Missing Data in Clinical Trials*. New England Journal of Medicine. [DOI 10.1056/NEJMsr1203730](https://doi.org/10.1056/NEJMsr1203730) — Sostiene que prevenir la ausencia por diseño y hacer análisis de sensibilidad es parte del método. Lee las recomendaciones.

## Para seguir

- [B13C02 — Diseño comparativo de intervención](B13C02-diseno-comparativo-de-intervencion.md): la asignación aleatoria no protege por sí sola contra el abandono desigual.
- [B13C03 — Interpretación y mejora continua](B13C03-interpretacion-y-mejora-continua.md): cómo entra la sensibilidad en una tabla de decisiones.
- [B14C04 — Investigación con participantes](../14-etica-seguridad-y-gobernanza/B14C04-investigacion-con-participantes.md): el derecho a retirarse y sus consecuencias para los datos.
- [Solución orientativa de B13C04](../../solutions/B13C04.md): ábrela solo después de haber escrito tu propio intento de la pregunta sin IA.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B13C03 · Interpretación y mejora continua](B13C03-interpretacion-y-mejora-continua.md) | [Bloque 13](README.md) · [Índice](../INDEX.md) | [B14C01 · Integridad, autoría y datos →](../14-etica-seguridad-y-gobernanza/B14C01-integridad-autoria-y-datos.md) |
<!-- /nav -->
