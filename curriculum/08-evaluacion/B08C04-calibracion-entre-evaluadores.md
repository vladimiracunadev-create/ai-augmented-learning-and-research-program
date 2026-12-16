<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B08C03 · Validez y confiabilidad](B08C03-validez-y-confiabilidad.md) | [Bloque 08](README.md) · [Índice](../INDEX.md) | [B09C01 · Auditoría de dependencia →](../09-independencia-cognitiva/B09C01-auditoria-de-dependencia.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B08C04 — Calibración entre evaluadores

Bloque: Evaluación · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Medir y mejorar el acuerdo entre quienes califican.

## Concepto y glosario
Calibrar es hacer que personas distintas apliquen los mismos criterios de manera suficientemente parecida para la decisión que se va a tomar. El acuerdo se mide con juicios emitidos de forma independiente sobre los mismos trabajos; se mejora discutiendo los desacuerdos con evidencia.

**En palabras sencillas:** si tu nota depende de a quién le tocó corregirte, una parte de la nota no habla de tu trabajo.

![Dos tablas de acuerdo entre evaluadoras: 85% de acuerdo con kappa 0,70 y 90% de acuerdo con kappa negativo](../../assets/diagramas/clases/B08C04.svg)

## Caso de apertura

Dos tutores califican como «listo» o «pendiente» cien informes de laboratorio. Coinciden en 90. La coordinadora está satisfecha: 90% de acuerdo. Antes de archivar el asunto mira la tabla completa y ve algo raro. Cada tutor marcó 5 informes como pendientes, y **ninguno de esos cinco coincide con los del otro**. En los casos que importan, los que habría que devolver, no estuvieron de acuerdo ni una vez.

La decisión difícil es qué informar y qué hacer. Publicar «90% de acuerdo» es verdadero y tranquilizador. Decir «los tutores no detectan lo mismo» es más útil y abre un conflicto con dos personas que trabajaron bien según lo que se les explicó. Esta clase enseña a ver esa situación en los números y a conducir la conversación que sigue.

## Conceptos clave en detalle

**Juicio independiente.** Calificación emitida sin conocer la del otro evaluador. *Definición operacional:* cada persona registra nivel y evidencia antes de cualquier intercambio. *Contraejemplo:* «revisar juntos y ponerse de acuerdo»; produce consenso y no permite medir nada.

**Acuerdo observado.** Proporción de casos en que ambos asignan la misma categoría. *Definición operacional:* suma de la diagonal de la tabla de contingencia dividida por el total (p_o). *Contraejemplo:* la correlación entre notas no es acuerdo: si una persona pone siempre dos puntos menos que la otra, la correlación es perfecta y no coinciden jamás.

**Acuerdo esperado por azar.** Coincidencia que se obtendría si cada evaluador asignara categorías con sus propias proporciones, de forma independiente. *Definición operacional:* suma, por categoría, del producto de las proporciones marginales (p_e). *Contraejemplo:* no es 50% por tener dos categorías; si ambos aprueban al 95%, el azar ya produce más de 90% de coincidencias.

**Kappa de Cohen.** Índice de acuerdo entre dos evaluadores corregido por el esperado. *Definición operacional:* κ = (p_o − p_e) / (1 − p_e), para categorías nominales y los mismos casos calificados por ambos. *Contraejemplo:* aplicarlo sin más a tres evaluadores o a una escala ordinal donde confundir 1 con 2 no es tan grave como confundir 1 con 5; existen otros índices o versiones ponderadas.

**Deriva.** Cambio en la forma de calificar a lo largo del tiempo. *Definición operacional:* se detecta reinsertando trabajos ya calificados, sin avisar cuáles, y comparando. *Contraejemplo:* que las notas de mayo sean más altas que las de marzo no prueba deriva; los trabajos pueden haber mejorado.

## Desarrollo

### Construir la tabla antes que el índice

Con dos categorías, toda la información está en cuatro celdas. Míralas antes de calcular nada.

| | B: listo | B: pendiente |
|---|---|---|
| **A: listo** | acuerdo en listo | A aprueba, B retiene |
| **A: pendiente** | A retiene, B aprueba | acuerdo en pendiente |

Las dos celdas fuera de la diagonal dicen cosas distintas. Si están equilibradas, los evaluadores discrepan en casos diversos. Si una es mucho mayor, hay una diferencia de severidad: una persona exige sistemáticamente más. El remedio no es el mismo, y ningún índice único te lo muestra.

### Por qué kappa puede sorprender

Kappa compara el acuerdo logrado con el margen que quedaba por encima del azar. Cuando una categoría es muy frecuente, p_e se acerca a 1 y ese margen se vuelve minúsculo, de modo que un acuerdo observado alto puede acompañarse de un kappa bajo, nulo o negativo. Feinstein y Cicchetti (1990) analizaron estas paradojas. La conclusión práctica es informar siempre juntos la tabla, p_o y kappa.

Para rotular valores es habitual citar las bandas de Landis y Koch (1977), de acuerdo pobre a casi perfecto. Son una convención propuesta por sus autores, no umbrales derivados de la decisión que tú vas a tomar; McHugh (2012) argumenta que pueden ser demasiado indulgentes en ámbitos donde equivocarse es costoso. Fija tu exigencia según las consecuencias.

### El ciclo de calibración

```mermaid
flowchart TD
    A[Muestra común, con casos fronterizos] --> B[Calificación independiente con evidencia]
    B --> C[Tabla, acuerdo y kappa]
    C --> D[Sesión: discutir solo desacuerdos]
    D --> E[Clasificar: ambigüedad, evidencia no vista, severidad]
    E --> F[Cambiar descriptor, anclaje o regla]
    F --> G[Medir otra vez con trabajos NUEVOS]
    G -->|insuficiente| D
    G -->|suficiente| H[Uso, con reinserción periódica para detectar deriva]
```

El paso decisivo es medir de nuevo con trabajos nuevos. El acuerdo sobre los casos ya discutidos sube siempre, porque las personas recuerdan lo acordado.

### Un modelo de lenguaje como evaluador

Puede tratarse como un evaluador más y medirse igual: mismos trabajos, juicio independiente, tabla contra personas. Con cuidados adicionales: su salida puede cambiar entre ejecuciones, con el orden de presentación o con una actualización del modelo, así que registra versión e instrucciones y repite. Un acuerdo alto entre dos ejecuciones del mismo modelo habla de su consistencia, no de su acierto. Y enviar trabajos de estudiantes a un servicio externo requiere permiso.

## Ejemplo trabajado paso a paso

Datos ficticios. Dos tutoras califican los mismos 100 informes.

1. **Tabla.** Ambas «listo»: 40. A listo, B pendiente: 5. A pendiente, B listo: 10. Ambas «pendiente»: 45.
2. **Acuerdo observado.** p_o = (40 + 45)/100 = 0,85.
3. **Marginales.** A dijo listo en 45 casos y pendiente en 55. B dijo listo en 50 y pendiente en 50.
4. **Acuerdo esperado.** p_e = 0,45 × 0,50 + 0,55 × 0,50 = 0,50.
5. **Kappa.** (0,85 − 0,50)/(1 − 0,50) = 0,70.
6. **Contraste con el caso de apertura.** Allí la tabla era 90, 5, 5, 0. p_o = 0,90; p_e = 0,95 × 0,95 + 0,05 × 0,05 = 0,905; kappa = (0,90 − 0,905)/0,095 ≈ −0,05. Más acuerdo bruto y ningún acuerdo por encima del azar.
7. **Comprobar con código:**

   ```python
   def kappa(t):
       n = sum(map(sum, t))
       po = (t[0][0] + t[1][1]) / n
       pe = sum(sum(t[i]) * (t[0][i] + t[1][i]) for i in (0, 1)) / n**2
       return round(po, 3), round(pe, 3), round((po - pe) / (1 - pe), 3)

   print(kappa([[40, 5], [10, 45]]), kappa([[90, 5], [5, 0]]))
   ```

   Imprime `(0.85, 0.5, 0.7) (0.9, 0.905, -0.053)`.
8. **Decidir.** Para los tutores del caso de apertura: leer juntos los 10 informes que alguno retuvo, identificar qué buscaba cada uno, escribir la regla y volver a medir con una muestra nueva que incluya deliberadamente informes problemáticos.

## Qué sostiene la evidencia y qué no

La definición de kappa proviene de Cohen (1960), y sus limitaciones ante marginales desequilibrados están documentadas desde hace décadas (Feinstein y Cicchetti, 1990). Para rúbricas, la revisión de Jonsson y Svingby (2007) indica que ejemplos y formación de evaluadores pueden contribuir a una puntuación más confiable.

No existe un valor de kappa que sea suficiente para toda decisión. Un acuerdo alto no prueba que los evaluadores midan lo correcto: pueden coincidir en premiar la extensión del texto, que es un problema de validez. Y con pocos casos el índice es muy inestable: en una muestra de diez trabajos, cambiar un solo juicio puede moverlo de forma considerable.

## Ejercicios graduados

**Básico.** Dos personas califican 50 trabajos: ambas aprueban 20, ambas reprueban 20 y discrepan en 10, cinco en cada sentido. Calcula p_o, p_e y kappa.

<details><summary>Solución</summary>

p_o = 40/50 = 0,80. Cada persona aprobó 25 de 50, así que p_e = 0,5 × 0,5 + 0,5 × 0,5 = 0,50. Kappa = (0,80 − 0,50)/0,50 = 0,60. Como los desacuerdos están repartidos, no hay indicio de diferencia de severidad.

</details>

**Intermedio.** Una profesora puso 6, 7, 8, 9 a cuatro trabajos y su colega puso 4, 5, 6, 7 a los mismos. La coordinación dice que «correlacionan perfecto, están calibrados». Responde.

<details><summary>Solución</summary>

La correlación es 1 y no coinciden en ninguna nota: hay una diferencia constante de 2 puntos. La correlación mide si ordenan igual, no si asignan lo mismo. Si la nota decide una aprobación con corte en 6, la primera aprueba cuatro trabajos y el segundo solo dos. Hay que informar la diferencia media y los desacuerdos en la decisión, y calibrar la severidad con anclajes.

</details>

**Avanzado.** Te piden autorizar a un modelo de lenguaje como segundo corrector de informes, porque alcanzó kappa 0,82 con una tutora en 30 informes que ya se habían usado para ajustar sus instrucciones. Escribe tu dictamen.

<details><summary>Solución</summary>

El 0,82 no es evidencia suficiente: se midió sobre los mismos casos usados para ajustar las instrucciones, con una sola tutora y pocos informes. Condiciones: (1) muestra nueva, no vista durante el ajuste, con suficientes casos de la categoría minoritaria; (2) comparación contra dos personas, incluyendo el acuerdo entre ellas como referencia; (3) tabla completa y análisis de los desacuerdos, en especial aprobaciones indebidas; (4) repetición con orden distinto y registro de versión; (5) permiso para procesar los trabajos; (6) decisión final y apelación a cargo de una persona, con reinserción periódica para detectar deriva. Mientras tanto, uso limitado a marcar casos para revisión humana.

</details>

## Errores frecuentes

1. **Informar solo el porcentaje de acuerdo.** Con categorías desequilibradas puede ser alto por azar.
2. **Informar solo kappa.** Sin la tabla no se sabe si el problema es severidad, una categoría rara o ruido.
3. **Calificar conversando.** Destruye la independencia y con ella la medición.
4. **Medir la mejora sobre los casos discutidos.** Mide memoria de la sesión.
5. **Armar la muestra con trabajos típicos.** Los desacuerdos viven en la frontera; si no hay casos fronterizos, no se ponen a prueba los descriptores.
6. **Calibrar una vez.** Las personas derivan, entran evaluadores nuevos y cambian los trabajos, en especial cuando cambia la asistencia disponible.

## Laboratorio guiado
Toma la rúbrica que produjiste en [B08C01](B08C01-rubricas-y-anclajes.md) y reúne 12 trabajos o fragmentos, reales con permiso o sintéticos rotulados. Califícalos con otra persona por separado, construye la tabla, calcula p_o y kappa, conduce una sesión sobre los desacuerdos, modifica la rúbrica y repite con 12 nuevos. Cuando uses una IA, hazlo después de tus juicios, para proponer casos fronterizos, y registra el aporte humano.

## Autonomía y transferencia
Sin IA: construye dos tablas de 2 × 2 con 100 casos que tengan el mismo acuerdo observado y kappas claramente distintos. Calcula ambos a mano y explica a una persona que no sabe estadística por qué difieren y en cuál de los dos equipos confiarías más.

## Producto evaluable
Informe de calibración: tablas antes y después, desacuerdos clasificados, cambios a la rúbrica y alcance de la conclusión.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Independencia | Calificación conjunta | Juicios separados | Ciegos también a la identidad del autor |
| Medición | Solo porcentaje | Tabla, p_o y kappa | Análisis de severidad y de la categoría minoritaria |
| Sesión | Discutir notas | Discutir evidencia por desacuerdo | Desacuerdos clasificados con cambio asociado |
| Verificación de la mejora | Sobre los mismos casos | Con trabajos nuevos | Con plan para detectar deriva |
| Conclusión | «Estamos calibrados» | Acotada a muestra y rúbrica | Vincula la exigencia a las consecuencias de errar |

## Fuentes de apoyo

- Cohen, J. (1960). *A coefficient of agreement for nominal scales*. Educational and Psychological Measurement. [https://doi.org/10.1177/001316446002000104](https://doi.org/10.1177/001316446002000104) — Definición original de kappa.
- Feinstein, A. R. y Cicchetti, D. V. (1990). *High agreement but low kappa: I. The problems of two paradoxes*. Journal of Clinical Epidemiology, 43(6). [https://doi.org/10.1016/0895-4356(90)90158-L](https://doi.org/10.1016/0895-4356(90)90158-L) — Explica el caso de acuerdo alto y kappa bajo de la apertura.
- Landis, J. R. y Koch, G. G. (1977). *The measurement of observer agreement for categorical data*. Biometrics, 33(1). [https://doi.org/10.2307/2529310](https://doi.org/10.2307/2529310) — Origen de las bandas descriptivas habituales, que son convencionales.
- McHugh, M. L. (2012). *Interrater reliability: the kappa statistic*. Biochemia Medica. [https://doi.org/10.11613/BM.2012.031](https://doi.org/10.11613/BM.2012.031) — Guía legible sobre cálculo e interpretación, con crítica a umbrales indulgentes.
- Jonsson, A. y Svingby, G. (2007). *The use of scoring rubrics: reliability, validity and educational consequences*. Educational Research Review. [https://doi.org/10.1016/j.edurev.2007.05.002](https://doi.org/10.1016/j.edurev.2007.05.002) — Revisión sobre qué aportan y qué no garantizan las rúbricas; lee la discusión.

## Para seguir

- [B08C03 — Validez y confiabilidad](B08C03-validez-y-confiabilidad.md): por qué acordar no garantiza medir lo correcto.
- [B09C01 — Auditoría de dependencia](../09-independencia-cognitiva/B09C01-auditoria-de-dependencia.md): donde un juicio calibrado se usa para comparar trabajo con y sin IA.
- [B28C02 — Agentes revisores y adversariales](../28-agentes-de-investigacion-revision-y-publicacion/B28C02-agentes-revisores-y-adversariales.md): revisión con modelos y sus controles.
- [Solución orientativa de esta clase](../../solutions/B08C04.md): ábrela solo después de haber intentado por tu cuenta la pregunta de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B08C03 · Validez y confiabilidad](B08C03-validez-y-confiabilidad.md) | [Bloque 08](README.md) · [Índice](../INDEX.md) | [B09C01 · Auditoría de dependencia →](../09-independencia-cognitiva/B09C01-auditoria-de-dependencia.md) |
<!-- /nav -->
