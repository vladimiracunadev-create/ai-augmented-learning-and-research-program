<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B06C04 · Gestión de referencias y notas](B06C04-gestion-de-referencias-y-notas.md) | [Bloque 06](README.md) · [Índice](../INDEX.md) | [B07C01 · Entorno reproducible →](../07-laboratorios/B07C01-entorno-reproducible.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B06C05 — Cómo leer un artículo científico

Bloque: Motor de conocimiento · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Leer un paper con método y decidir cuánto creerle.

## Concepto y glosario
Leer un artículo científico es reconstruir un argumento: qué se preguntó, qué se hizo, qué se observó y qué se concluye a partir de ello. Leerlo con método es decidir de antemano cuánto tiempo merece, en qué orden se recorre y qué tendría que verse para creer su afirmación principal.

**En palabras sencillas:** no se lee como una novela, de la primera página a la última. Se lee como un expediente: primero averiguas qué dice que encontró, después miras con qué lo demuestra y solo al final escuchas qué opinan los autores que significa.

![Tres pasadas de lectura con su pregunta y su salida, y la escalera que separa método, resultado e interpretación en el ejemplo ficticio](../../assets/diagramas/clases/B06C05.svg)

## Caso de apertura

El coordinador de un centro de formación debe decidir antes del viernes si compra trescientas licencias de una aplicación de repaso. El proveedor le envió un artículo que dice: «la aplicación mejoró significativamente el aprendizaje». Él leyó resumen, introducción y discusión, y le pareció convincente.

Una colega va directamente a la segunda tabla y hace dos preguntas: por qué se destaca la prueba tomada el mismo día si el resultado principal era la prueba a los treinta días, y por qué en el grupo de la aplicación terminó mucha menos gente. Nada estaba oculto. Estaba en lugares a los que una lectura lineal llega tarde y ya persuadida. La clase trata de leer como ella.

## Conceptos clave en detalle

**Afirmación principal.** La frase que el artículo quiere que te lleves. *Definición operacional:* cabe en una línea con población, comparación, medida y plazo. *Contraejemplo:* «va sobre aplicaciones educativas», que es un tema.

**Resultado.** Lo que se observó al aplicar el método. *Definición operacional:* se puede señalar en una tabla, figura o dato. *Contraejemplo:* «motiva a los estudiantes», cuando nadie midió motivación.

**Interpretación.** Lo que los autores proponen que el resultado significa. *Definición operacional:* podría ser falsa aunque todos los números fueran correctos. *Contraejemplo:* tratar la última frase de la discusión como un hallazgo.

**Resultado principal declarado.** La medida fijada de antemano como criterio de éxito. *Definición operacional:* consta en métodos o en el registro previo. *Contraejemplo:* aceptar como principal la que salió mejor.

**Ficha de lectura.** Registro breve de lo leído y de cuánto lo crees. *Definición operacional:* separa resultado, interpretación, dudas y veredicto. *Contraejemplo:* un PDF lleno de subrayado amarillo.

## Desarrollo

### Anatomía: a qué pregunta responde cada parte

| Parte | Pregunta | Qué buscas |
|---|---|---|
| Resumen | ¿Qué dicen que encontraron? | La afirmación principal |
| Introducción | ¿Por qué importaría? | La pregunta exacta |
| Métodos | ¿Qué hicieron? | Diseño, muestra, comparación, medida, plazo |
| Resultados, figuras, tablas | ¿Qué observaron? | Tamaños, incertidumbre, denominadores |
| Discusión | ¿Qué creen que significa? | Saltos y explicaciones alternativas |
| Limitaciones | ¿Dónde puede fallar? | Lo que afecta a la afirmación principal |
| Declaraciones | ¿Quién gana y qué se puede comprobar? | Financiación, conflictos, datos, código |

### Tres pasadas

Keshav (2007) propone leer en hasta tres pasadas, con permiso para detenerse al acabar cada una.

```mermaid
flowchart TD
    A[Pasada 1: 5 a 10 min<br>de que trata] --> B{Me sirve?}
    B -- no --> X[Ficha de dos lineas]
    B -- si --> C[Pasada 2: hasta 1 hora<br>que sostiene]
    C --> D{Voy a apoyar<br>algo en el?}
    D -- no --> Y[Ficha breve]
    D -- si --> E[Pasada 3: horas<br>donde podria fallar]
```

La **primera** recorre título, resumen, introducción, encabezados, conclusiones y referencias por encima, y debe dejarte responder sus cinco C: categoría, contexto, corrección de los supuestos, contribuciones y claridad. La **segunda** lee el cuerpo sin detalles finos y con atención a las figuras; al salir puedes contar la idea central con su evidencia. La **tercera** intenta rehacer mentalmente el trabajo desde los mismos supuestos; ahí aparecen los supuestos no dichos. Keshav le asigna unas cuatro o cinco horas a un principiante y alrededor de una a alguien con experiencia.

### En qué orden leer

Para la segunda pasada de un artículo empírico, esta clase propone:

1. **Resumen**, para escribir la afirmación principal.
2. **Métodos**, lo justo para saber diseño, muestra y resultado principal declarado.
3. **Figuras, tablas y resultados.** Escribe tú, en dos frases, qué muestran.
4. **Discusión**, ahora sí, comparando su lectura con la tuya.
5. **Limitaciones y declaraciones**, preguntando qué cambiaría el veredicto.

Las tablas van antes porque la discusión está escrita para persuadir. Si la lees primero, mirarás los datos buscando la historia que ya te contaron.

### Leer una figura o una tabla

Cinco preguntas: ¿qué es cada eje o columna, y en qué unidades?, ¿cuántos casos hay detrás?, ¿dónde empieza la escala?, ¿qué representa la barra de error?, ¿se ve la dispersión o solo un promedio? La última importa: Weissgerber et al. (2015) muestran que distribuciones muy distintas pueden producir el mismo gráfico de barras.

### Separar resultado de interpretación

Toma cada frase importante y pregúntate si podría ser falsa con los números intactos.

| Frase | ¿Puede ser falsa con los mismos números? | Qué es |
|---|---|---|
| «A obtuvo 6 puntos más» | No | Resultado |
| «La aplicación causó la diferencia» | Sí, si los grupos no eran comparables | Interpretación causal |
| «Mejora el aprendizaje» | Sí, si la ventaja no dura | Generalización |
| «Deberían adoptarla» | Sí, por coste o por población | Recomendación |

Se le cree a cada afirmación por separado, no al artículo entero.

### Señales de alerta

Ninguna prueba que el trabajo sea malo; cada una es razón para leer más a fondo o bajar la confianza.

- El resumen encabeza con un resultado que no era el principal.
- Muchas medidas o subgrupos, y se destaca el favorable.
- Abandonos altos o distintos entre grupos.
- Valor p sin tamaño del efecto: un valor p no mide el tamaño ni la importancia de un efecto (Wasserstein y Lazar, 2016).
- Resultado principal no significativo y texto desplazado hacia lo que sí; es una forma del *spin* que documentaron Boutron et al. (2010) en ensayos aleatorizados.
- Lenguaje causal en un diseño observacional.
- Totales que no cuadran, o una retractación posterior.

### La ficha de lectura

Va en la nota de fuente de [B06C04](B06C04-gestion-de-referencias-y-notas.md):

```text
clave:            autor2024
leído:            pasada 2, fecha, secciones
afirmación:       población + comparación + medida + plazo
diseño y muestra:
resultado:        cifra, incertidumbre, tabla o página
ellos dicen:      su interpretación
yo dudo:          explicación alternativa más fuerte
alertas:
le creo:          qué sí / qué no / qué me haría cambiar
asistencia de IA: qué se pidió y qué comprobé en el original
```

El campo `le creo` obliga a terminar la lectura con una decisión.

### Leer con IA sin delegar la comprobación

Un asistente puede explicarte un método o hacer de revisor hostil de tu ficha. También puede atribuir al artículo cifras que no contiene o resumir la discusión como si fueran resultados. Cuatro reglas: escribe tu afirmación principal antes de pedir un resumen, pide localizador para cada dato, abre el original para toda cifra que entre en la ficha y redacta tú el veredicto. Y antes de subir un PDF, comprueba que licencia y confidencialidad lo permiten.

## Ejemplo trabajado paso a paso

Este resumen es **ficticio**: el estudio, la aplicación y todas sus cifras están inventados para la clase.

> Asignamos al azar a 120 estudiantes a repasar con la aplicación RecuerdaYa o con sus apuntes. Quienes usaron la aplicación puntuaron significativamente más al finalizar el curso (p = 0,03). RecuerdaYa mejora el aprendizaje y su adopción debería generalizarse.

1. **Primera pasada.** Afirmación: en 120 estudiantes, la aplicación frente a los apuntes aumenta la puntuación al finalizar. Faltan cuánto, en qué prueba y cuántos terminaron.
2. **Métodos (ficticios).** El resultado principal declarado es una prueba a los 30 días; la inmediata es secundaria. Primera alerta: el resumen habla solo de la secundaria.
3. **Tabla, antes de la discusión (ficticia).**

   | | Aplicación | Apuntes | Diferencia (IC 95 %) |
   |---|---:|---:|---|
   | Asignados | 60 | 60 | |
   | Evaluados | 38 | 54 | |
   | Prueba inmediata, media | 74 | 68 | 6,0 (0,6 a 11,4) |
   | Prueba a 30 días, media | 61,5 | 60 | 1,5 (−4,5 a 7,5) |

4. **Las cuentas que el resumen no hizo.** Faltan 22 de 60 con la aplicación (36,7 %) y 6 de 60 con apuntes (10 %). Segunda alerta, grave: si se fue la gente a la que le iba peor, la comparación entre quienes quedaron favorece a la aplicación aunque no haga nada.
5. **Mis dos frases.** Hay ventaja inmediata entre quienes terminaron. El resultado principal es compatible con un perjuicio pequeño y con un beneficio moderado.
6. **Ahora, la discusión (ficticia).** Los autores atribuyen la ventaja al algoritmo de espaciado. No compararon algoritmos: es interpretación sin prueba directa.
7. **Veredicto en la ficha.** «Le creo que se observó una ventaja inmediata entre quienes terminaron. No le creo, con estos datos, que mejore el aprendizaje a 30 días. Cambiaría de opinión con un análisis de todos los asignados o una réplica con poco abandono».
8. **Volver a la decisión.** El artículo no demuestra que la aplicación sea inútil y tampoco justifica trescientas licencias. Un piloto pequeño con prueba diferida es la compra razonable.

## Qué sostiene la evidencia y qué no

**Sostiene** que la presentación puede favorecer conclusiones que el resultado principal no respalda (Boutron et al., 2010, en ensayos clínicos), que ciertos gráficos ocultan información (Weissgerber et al., 2015) y, por consenso metodológico, que un valor p aislado no basta (Wasserstein y Lazar, 2016).

**No sostiene** que las tres pasadas sean el mejor método: Keshav describe su propia práctica. El orden de lectura de esta clase es una recomendación sin ensayo comparativo detrás. Y una lectura cuidadosa no detecta por sí sola datos fabricados.

## Laboratorio guiado
Elige tres artículos empíricos de acceso abierto sobre un tema tuyo.

1. Primera pasada a los tres, diez minutos cada uno, con la afirmación principal en una línea. Elige uno.
2. Lee métodos, figuras y tablas sin abrir la discusión y escribe en dos frases qué muestran.
3. Lee la discusión y marca dónde dice más que tus dos frases: causa, generalización o recomendación.
4. Recorre las señales de alerta y comprueba si el artículo tiene correcciones o retractación.
5. Completa la ficha. Si usas un asistente, hazlo después, pídele objeciones y contrástalas con el original.

## Autonomía y transferencia
Sin IA: te entregan un informe de ocho páginas, sin revisión por pares y escrito por la empresa que vende el producto evaluado, y tienes cuarenta minutos antes de opinar. Planifica esos minutos, di en qué orden leerías y escribe tres preguntas para sus autores.

## Producto evaluable
Ficha de lectura de un artículo real, con localizador para cada cifra, veredicto acotado y las dos frases que escribiste antes de leer la discusión.

## Verificación
- ¿La afirmación principal incluye población, comparación, medida y plazo?
- ¿Comprobaste cuál era el resultado principal declarado?
- ¿Cada cifra de la ficha tiene tabla, figura o página?
- ¿Se distingue lo que dicen los datos de lo que dicen los autores?
- ¿Alguna cifra entró desde un asistente sin abrir el original?

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica (frases ficticias): (a) «el 42 % de los encuestados dijo estudiar de noche»; (b) «estudiar de noche perjudica el rendimiento»; (c) «la biblioteca debería cerrar antes».

<details><summary>Solución</summary>

(a) Resultado. (b) Interpretación causal: podría ser falsa con el mismo 42 %, que ni siquiera mide rendimiento. (c) Recomendación: necesita además supuestos sobre efectos y costes.

</details>

**Ejercicio 2 (intermedio).** Un ensayo ficticio asigna 200 personas a cada grupo. Evalúa a 150 de intervención, con 90 éxitos, y a 190 de control, con 95. El resumen dice «60 % frente a 50 %». Recalcula contando como fracaso a toda persona no evaluada y di qué cambia.

<details><summary>Solución</summary>

Sobre asignados: 90/200 = 45 % y 95/200 = 47,5 %. La ventaja de 10 puntos pasa a una desventaja de 2,5. Contar ausentes como fracasos es un supuesto extremo y tampoco da «la verdad»; muestra que la conclusión depende de qué pasó con quienes faltan, así que el signo del efecto no está establecido.

</details>

**Ejercicio 3 (avanzado).** Un estudio observacional ficticio con 8.000 estudiantes halla que quienes usan un tutor de IA tienen notas 0,05 desviaciones estándar más altas, p < 0,001. Se titula «El tutor de IA mejora sustancialmente el rendimiento». Escribe el campo `le creo` de tu ficha.

<details><summary>Solución</summary>

Sí: hay una asociación positiva en esa muestra. No a «mejora»: el diseño es observacional y los usuarios pueden diferir en motivación o notas previas. No a «sustancialmente»: 0,05 desviaciones estándar es poco, y el valor p bajo refleja en buena parte el tamaño muestral. Cambiaría de opinión con asignación aleatoria.

</details>

## Errores frecuentes

- **Leer de principio a fin.** Las tablas llegan cuando ya no queda atención.
- **Citar desde el resumen.** Es la parte que más condiciones pierde.
- **Confundir significativo con grande.** Con muestras grandes, diferencias irrelevantes dan valores p muy bajos.
- **Pedir el veredicto a un asistente.** Obtienes una opinión fluida sobre un texto que sigues sin haber leído.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Afirmación principal | Enuncia un tema | Una línea con población y medida | Contrastada con el resultado principal declarado |
| Lectura de datos | Solo prosa | Tablas y figuras con denominadores | Cuentas propias que el artículo no presenta |
| Separación | Todo fundido | Resultado aparte de interpretación | Distingue causa, generalización y recomendación |
| Alertas | No revisadas | Señala las pertinentes | Explica cuánto afecta cada una al veredicto |
| Veredicto | «Me convence» | Qué sí y qué no | Incluye qué evidencia lo cambiaría |

## Fuentes de apoyo

- Keshav, S. (2007). *How to read a paper*. ACM SIGCOMM Computer Communication Review. [DOI](https://doi.org/10.1145/1273445.1273458) — Origen de las tres pasadas y las cinco C; son dos páginas.
- Greenhalgh, T. (1997). *How to read a paper: getting your bearings (deciding what the paper is about)*. BMJ. [DOI](https://doi.org/10.1136/bmj.315.7102.243) — Ampliación para literatura médica: cómo identificar pregunta y diseño.
- Weissgerber, T. L. et al. (2015). *Beyond bar and line graphs: Time for a new data presentation paradigm*. PLOS Biology. [DOI](https://doi.org/10.1371/journal.pbio.1002128) — Acceso abierto; compara sus figuras de barras y de puntos.
- Boutron, I. et al. (2010). *Reporting and interpretation of randomized controlled trials with statistically nonsignificant results for primary outcomes*. JAMA. [DOI](https://doi.org/10.1001/jama.2010.651) — Respalda la alerta sobre *spin*.
- Wasserstein, R. L. y Lazar, N. A. (2016). *The ASA statement on p-values: Context, process, and purpose*. The American Statistician. [DOI](https://doi.org/10.1080/00031305.2016.1154108) — Lee sus seis principios.

## Para seguir

- Antes: [B06C01 · Búsqueda bibliográfica y fuentes](B06C01-busqueda-bibliografica-y-fuentes.md), [B06C04 · Gestión de referencias y notas](B06C04-gestion-de-referencias-y-notas.md) y [B04C04 · Validez y amenazas a la inferencia](../04-metodologia-cientifica/B04C04-validez-y-amenazas-a-la-inferencia.md).
- Después: [B07C01 · Entorno reproducible](../07-laboratorios/B07C01-entorno-reproducible.md), donde pasas de juzgar la evidencia de otros a hacer comprobable la tuya.
- Solución orientativa: [B06C05](../../solutions/B06C05.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B06C04 · Gestión de referencias y notas](B06C04-gestion-de-referencias-y-notas.md) | [Bloque 06](README.md) · [Índice](../INDEX.md) | [B07C01 · Entorno reproducible →](../07-laboratorios/B07C01-entorno-reproducible.md) |
<!-- /nav -->
