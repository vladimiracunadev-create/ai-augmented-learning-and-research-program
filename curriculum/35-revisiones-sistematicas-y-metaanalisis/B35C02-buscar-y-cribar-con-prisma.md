<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B35C01 · Protocolo de una revisión sistemática](B35C01-protocolo-de-revision-sistematica.md) | [Bloque 35](README.md) · [Índice](../INDEX.md) | [B35C03 · Extracción de datos y riesgo de sesgo →](B35C03-extraccion-y-riesgo-de-sesgo.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B35C02 — Buscar y cribar con PRISMA

Bloque: Revisiones sistemáticas y metaanálisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Ejecutar una búsqueda exhaustiva y una selección por dos personas cuyos números cuadren y puedan reportarse según PRISMA 2020.

## Concepto y glosario
Cribar es aplicar los criterios de elegibilidad del protocolo a todo lo que devolvió la búsqueda, en dos pasadas: primero por título y resumen, después a texto completo. PRISMA 2020 es la guía que dice qué debe informarse de ese proceso y del resto de la revisión; su diagrama de flujo muestra cuántos registros entraron, cuántos salieron en cada paso y por qué.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Busca tu tema en dos bases, criba 100 registros por separado con otra persona, calcula el acuerdo y dibuja un diagrama de flujo que cuadre. Documenta decisiones y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Diagrama de flujo de una revisión ficticia: 1176 registros identificados, 887 cribados, 82 informes evaluados a texto completo y 7 estudios incluidos, con las salidas de cada etapa](../../assets/diagramas/clases/B35C02.svg)

## Caso de apertura

Javiera depositó su protocolo sobre tutorías entre pares (caso y cifras ficticios; viene de [B35C01](B35C01-protocolo-de-revision-sistematica.md)). Tras dos semanas de cribado le lleva a su directora un diagrama: 1.176 registros al comienzo, 9 estudios al final.

La directora hace las restas y hay informes que desaparecen sin motivo. Siete textos nunca se consiguieron y Javiera los había borrado. Dos «estudios» eran la tesis y el artículo de la misma intervención. Y nadie sabe cuántos resúmenes excluyó ella que otra persona habría dejado pasar, porque cribó sola. Quedan seis semanas: tiene que decidir qué rehace y qué solo documenta.

> 💡 **Ejemplo breve.** Si de 500 registros excluyes 430 y pasan 70 a texto completo, la suma cuadra. Si después lees «60 textos evaluados», faltan 10: o no se recuperaron, y eso tiene su propia caja, o hay un error. En una revisión sistemática, un número que no cierra es un hallazgo.

## Conceptos clave en detalle

**Registro, informe y estudio.** El registro es la ficha que devuelve una base (título, resumen, autores); el informe, el documento que la ficha describe (artículo, tesis, acta); el estudio, la investigación misma, que puede tener varios informes. *Definición operacional:* cada uno tiene su identificador en tu planilla. *Contraejemplo:* contar la tesis y el artículo derivado como dos estudios duplica a sus participantes.

**Estrategia de búsqueda.** La secuencia completa de términos, campos, operadores, filtros y límites usada en cada fuente. *Definición operacional:* se puede pegar en la base y ejecutar; lleva fecha. *Contraejemplo:* «se usaron las palabras tutoría y matemáticas».

**Cribado independiente por duplicado.** Dos personas deciden sobre los mismos registros sin ver la decisión de la otra. *Definición operacional:* quedan guardadas ambas decisiones antes de conciliar. *Contraejemplo:* una persona criba y la otra «revisa que esté bien» con las exclusiones ya marcadas.

**Acuerdo entre revisores.** Grado en que dos personas deciden lo mismo. *Definición operacional:* se informa la tabla de 2×2 y, si se quiere, la kappa de Cohen, que descuenta el acuerdo esperable por azar. *Contraejemplo:* presentar 95% de acuerdo cuando el 93% de los registros era obviamente irrelevante.

**Motivo de exclusión.** La regla por la que un informe leído quedó fuera. *Definición operacional:* un motivo principal por informe, tomado de una lista cerrada y ordenada. *Contraejemplo:* «no pertinente».

## Desarrollo

### Qué pide PRISMA 2020 para esta etapa

PRISMA 2020 es una lista de 27 ítems, con una lista para el resumen y plantillas de diagrama de flujo (Page et al., 2021). Es una guía de **reporte**: dice qué informar, no cómo hacer una buena revisión. Para lo que ocupa a esta clase:

| Ítem | Qué pide informar |
|---|---|
| 6, fuentes de información | Todas las bases, registros, sitios, organizaciones, listas de referencias y otras fuentes, con la fecha en que cada una se consultó por última vez |
| 7, estrategia de búsqueda | Las estrategias completas para todas las bases, registros y sitios, con filtros y límites |
| 8, proceso de selección | Cuántas personas cribaron cada registro y cada informe, si trabajaron de forma independiente y, si corresponde, qué herramientas de automatización se usaron |
| 16a, resultados de la selección | De los registros identificados a los estudios incluidos, idealmente en un diagrama de flujo |
| 16b, exclusiones notables | Los estudios que parecían cumplir los criterios y fueron excluidos, citados y con la razón |

El sitio oficial ofrece cuatro plantillas de diagrama: para revisiones nuevas o actualizadas, y en cada caso con búsqueda solo en bases y registros o también en otras fuentes. Para la búsqueda existe la extensión PRISMA-S, de 16 ítems (Rethlefsen et al., 2021).

### Buscar para no perder

[B06C01](../06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md) enseña a construir la ecuación, probarla con artículos semilla y deduplicar. En una revisión sistemática se prioriza la exhaustividad, porque un estudio que la búsqueda no trajo puede cambiar la conclusión sin que lo sepas. Cinco prácticas: deja el desenlace fuera de la ecuación salvo que sea indispensable; guarda una versión de la estrategia por base; incluye fuentes regionales (SciELO, repositorios de tesis) y términos en español y portugués; persigue referencias y citas de los incluidos; y haz revisar la estrategia antes de ejecutarla con PRESS, una guía para esa revisión por pares (McGowan et al., 2016).

### Organizar antes de cribar

Conserva las exportaciones originales sin tocar, con fuente y fecha, y deduplica sobre una copia. Para cribar sirven una planilla o una aplicación como Rayyan (Ouzzani et al., 2016); revisa sus condiciones vigentes antes de depender de ella.

### Las dos pasadas

En **título y resumen** la pregunta es «¿puedo excluirlo con seguridad por una regla?». Ante la duda, pasa. No se exige motivo detallado por registro.

A **texto completo** la pregunta es «¿cumple todos los criterios?». Aquí cada exclusión lleva un motivo, y para que dos personas lleguen al mismo se ordena la lista: se registra el primero que falla. Javiera usa: (1) sin grupo de comparación, (2) no es tutoría entre pares, (3) no es primer año, (4) sin examen de contenido. Un estudio de segundo año sin grupo de comparación se cuenta en (1).

Antes de cada pasada se **calibra** con una muestra común. Los desacuerdos se resuelven conversando y, si persisten, decide una tercera persona fijada en el protocolo.

### Leer la kappa

Con muchas exclusiones obvias, dos personas coinciden mucho sin hacer nada difícil. La kappa compara el acuerdo observado $p_o$ con el esperable por azar, $p_e$: kappa = $(p_o - p_e)/(1 - p_e)$. No la uses como semáforo: mira la tabla de 2×2 y lee los desacuerdos.

### Automatización e IA

Un programa o un modelo de lenguaje puede ordenar la cola o dar una señal adicional. Reemplazar a un revisor es una decisión de método: va en el protocolo, se prueba contra registros cribados por personas midiendo cuántos incluidos verdaderos deja escapar y se informa (ítem 8), con herramienta, versión y fecha.

## Ejemplo trabajado paso a paso

Reconstruyamos el flujo de Javiera. Todos los conteos son ficticios.

1. **Reunir las salidas.** Cuatro fuentes, los duplicados, las exclusiones de cada pasada, los no recuperados y los informes múltiples.
2. **Calcular cada caja desde la anterior.** Ninguna cifra intermedia se escribe a mano.
3. **Calibrar en paralelo.** Con su compañero, cribaron por separado 200 registros: ambos dijeron «sí» a 21, solo ella a 9, solo él a 6 y ambos «no» a 164.
4. **Ejecutar.** Guarda esto como `flujo.py`. Solo usa la biblioteca estándar.

   ```python
   # Conteos ficticios de la revisión de Javiera
   identificados = {"Scopus": 612, "ERIC": 341, "SciELO": 127, "repositorios de tesis": 96}
   duplicados = 289
   excluidos_titulo_resumen = 798
   no_recuperados = 7
   excluidos_texto = {
       "sin grupo de comparación": 31,
       "no es tutoría entre pares": 22,
       "no es primer año": 11,
       "sin examen de contenido": 9,
   }
   informes_de_un_mismo_estudio = 2  # informes que se suman a un estudio ya contado

   total = sum(identificados.values())
   cribados = total - duplicados
   buscados = cribados - excluidos_titulo_resumen
   evaluados = buscados - no_recuperados
   informes = evaluados - sum(excluidos_texto.values())
   estudios = informes - informes_de_un_mismo_estudio

   for etiqueta, n in [
       ("Registros identificados", total),
       ("Duplicados eliminados", duplicados),
       ("Registros cribados", cribados),
       ("Excluidos por título o resumen", excluidos_titulo_resumen),
       ("Informes buscados", buscados),
       ("Informes no recuperados", no_recuperados),
       ("Informes evaluados a texto completo", evaluados),
       ("Excluidos a texto completo", sum(excluidos_texto.values())),
       ("Informes incluidos", informes),
       ("Estudios incluidos", estudios),
   ]:
       print(f"{etiqueta:<38}{n:>5}")

   # Acuerdo entre dos revisores sobre 200 registros de calibración (ficticios)
   ambos_si, solo_a, solo_b, ambos_no = 21, 9, 6, 164
   n = ambos_si + solo_a + solo_b + ambos_no
   po = (ambos_si + ambos_no) / n
   a, b = (ambos_si + solo_a) / n, (ambos_si + solo_b) / n
   pe = a * b + (1 - a) * (1 - b)
   print(f"\nacuerdo observado: {po:.1%}")
   print(f"acuerdo esperado por azar: {pe:.1%}")
   print(f"kappa de Cohen: {(po - pe) / (1 - pe):.2f}")
   print(f"de lo que alguno incluyó, coincidieron en: {ambos_si / (ambos_si + solo_a + solo_b):.1%}")
   ```

5. **Leer la salida.** `uv run --no-project python flujo.py` imprime:

   ```text
   Registros identificados                1176
   Duplicados eliminados                   289
   Registros cribados                      887
   Excluidos por título o resumen          798
   Informes buscados                        89
   Informes no recuperados                   7
   Informes evaluados a texto completo      82
   Excluidos a texto completo               73
   Informes incluidos                        9
   Estudios incluidos                        7

   acuerdo observado: 92.5%
   acuerdo esperado por azar: 75.5%
   kappa de Cohen: 0.69
   de lo que alguno incluyó, coincidieron en: 58.3%
   ```

6. **Cerrar el diagrama.** Los siete desaparecidos tienen su caja, y el diagrama informa 9 informes y 7 estudios.
7. **Interpretar el acuerdo.** Coinciden en 92,5%, pero tres cuartos se explicarían por azar: kappa 0,69. De los 36 registros que alguno quiso incluir, coincidieron en 21 (58,3%). Ese es el número preocupante.
8. **Decidir.** Una sola lectora perdería registros que la otra conserva, así que el compañero criba de forma independiente los 687 restantes. Si cambian los incluidos, cambia el diagrama.
9. **Redactar.** «Se cribaron 887 registros tras eliminar 289 duplicados, por dos personas de forma independiente (calibración: n = 200, kappa = 0,69). De 89 informes buscados, 7 no pudieron recuperarse (anexo C). Se incluyeron 9 informes de 7 estudios».

## Qué sostiene la evidencia y qué no

Lo que PRISMA 2020 pide informar es comprobable en su lista (Page et al., 2021). Los autores de PRESS concluyen que la revisión estructurada de una estrategia por un par podría detectar errores (McGowan et al., 2016); conviene conservar ese verbo prudente.

No se sostiene que cumplir PRISMA haga exhaustiva una búsqueda, ni que un valor de kappa certifique un cribado, ni que el desempeño de una herramienta de automatización medido en otra revisión valga para la tuya.

## Ejercicios graduados

**Básico.** Una revisión ficticia informa: 640 registros identificados, 140 duplicados, 430 excluidos por título y resumen, 4 no recuperados, 51 excluidos a texto completo y 15 informes incluidos. ¿Cuadra?

<details><summary>Solución</summary>

640 − 140 = 500 cribados; 500 − 430 = 70 buscados; 70 − 4 = 66 evaluados; 66 − 51 = 15 incluidos. Cuadra. Faltaría saber a cuántos estudios corresponden esos 15 informes.

</details>

**Intermedio.** En 300 registros, dos revisores dijeron ambos «sí» a 6, solo uno a 6, solo la otra a 6 y ambos «no» a 282. Calcula acuerdo observado y kappa, y di qué harías.

<details><summary>Solución</summary>

Acuerdo observado: 288/300 = 96%. Cada uno dijo «sí» a 12 de 300 (4%), así que $p_e$ = 0,04² + 0,96² = 0,9232. Kappa = (0,96 − 0,9232)/(1 − 0,9232) ≈ 0,48. El 96% parecía excelente, pero de los 18 registros que alguno quiso incluir coincidieron en 6. Antes de seguir: leer los 12 desacuerdos, identificar la regla ambigua, reescribirla (con enmienda si cambia el protocolo) y recalibrar en una muestra nueva.

</details>

**Avanzado.** Una tesista propone usar un modelo de lenguaje como único cribador. Lo probó en 500 registros ya cribados por dos personas: acuerdo de 97%. De los 20 que las personas incluyeron, el modelo incluyó 12. ¿Qué le contestas?

<details><summary>Solución</summary>

El 97% está dominado por las 480 exclusiones. Aquí importa la sensibilidad: 12/20 = 60%, es decir, habría dejado fuera 8 de 20 informes pertinentes sin dejar rastro. No sirve como único cribador; puede servir para ordenar la cola. Y 20 positivos es poco para estimar esa sensibilidad con precisión.

</details>

## Errores frecuentes

1. **Borrar lo que no se pudo conseguir.** Los no recuperados tienen caja propia.
2. **Contar informes como estudios.** La misma cohorte entra dos veces al metaanálisis.
3. **Reconstruir el diagrama al final, de memoria.** Los conteos se llevan desde el primer día.
4. **Escribir «se siguió PRISMA» como método.** PRISMA dice qué reportar; el método hay que contarlo.

## Prueba de autonomía
Recibes este párrafo ficticio de una tesis: «Siguiendo PRISMA, se buscó en varias bases y se encontraron 2.300 artículos. Tras eliminar los no pertinentes con ayuda de ChatGPT, quedaron 40, de los cuales se seleccionaron los 18 más relevantes». Sin IA, lista qué información falta según los ítems 6, 7, 8 y 16, señala qué problemas son de reporte y cuáles de método, y reescribe el párrafo dejando marcadores donde habría que ir a buscar el dato.

## Producto evaluable
Estrategias por fuente con fecha, planilla con las dos decisiones por registro, excluidos a texto completo con motivo y diagrama de flujo que cuadre.

## Verificación
- ¿El producto cumple el objetivo de la clase?
- ¿La explicación distingue hechos de suposiciones?
- ¿Puedes aplicarlo en un caso distinto sin IA?
- ¿Identificaste una limitación y un paso de mejora?

## Profundización
Intenta repetir en una base la búsqueda de una revisión publicada en tu área. Anota qué dato te faltó y qué ítem de PRISMA-S lo habría resuelto. Registra autor, fecha, DOI o enlace y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Búsqueda | Palabras sueltas | Estrategia completa por fuente, con fecha | Revisada por un par y probada con artículos semilla |
| Selección | Una persona, sin registro | Dos personas independientes | Calibración documentada y reglas afinadas con los desacuerdos |
| Exclusiones | «No pertinentes» | Motivo por informe a texto completo | Lista ordenada de motivos, con casos límite citados |
| Conteos | No cuadran | Cada caja se deriva de la anterior | Distingue registros, informes y estudios |
| Automatización | Sin mencionar | Declara herramienta y paso | Informa prueba contra decisiones humanas, incluidos los escapados |

## Fuentes de apoyo

- Page, M. J., McKenzie, J. E., Bossuyt, P. M. et al. (2021). *The PRISMA 2020 statement: an updated guideline for reporting systematic reviews*. BMJ, 372. [https://doi.org/10.1136/bmj.n71](https://doi.org/10.1136/bmj.n71) — La declaración y su lista de 27 ítems.
- PRISMA. *PRISMA 2020* (sitio oficial: lista de comprobación, plantillas de diagrama de flujo y traducciones; consultado en diciembre de 2026). [https://www.prisma-statement.org/prisma-2020](https://www.prisma-statement.org/prisma-2020) — De aquí se descargan las plantillas.
- Rethlefsen, M. L., Kirtley, S., Waffenschmidt, S. et al. (2021). *PRISMA-S: an extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews*. Systematic Reviews, 10(1). [https://doi.org/10.1186/s13643-020-01542-z](https://doi.org/10.1186/s13643-020-01542-z) — 16 ítems para reportar la búsqueda.
- McGowan, J., Sampson, M., Salzwedel, D. M., Cogo, E., Foerster, V. y Lefebvre, C. (2016). *PRESS Peer Review of Electronic Search Strategies: 2015 guideline statement*. Journal of Clinical Epidemiology, 75. [https://doi.org/10.1016/j.jclinepi.2016.01.021](https://doi.org/10.1016/j.jclinepi.2016.01.021) — Cómo revisar una estrategia antes de ejecutarla.
- Ouzzani, M., Hammady, H., Fedorowicz, Z. y Elmagarmid, A. (2016). *Rayyan—a web and mobile app for systematic reviews*. Systematic Reviews, 5(1). [https://doi.org/10.1186/s13643-016-0384-4](https://doi.org/10.1186/s13643-016-0384-4) — Una herramienta de apoyo al cribado.

## Para seguir

- [B35C03 — Extracción de datos y riesgo de sesgo](B35C03-extraccion-y-riesgo-de-sesgo.md): qué hacer con los incluidos.
- [B06C01 — Búsqueda bibliográfica y fuentes](../06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md): ecuaciones y deduplicación.
- [B20C04 — Revisión sistemática paso a paso](../20-tipologia-de-articulos-tesis-y-publicaciones/B20C04-revision-sistematica-paso-a-paso.md): la visión de conjunto.
- [Solución orientativa de esta clase](../../solutions/B35C02.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B35C01 · Protocolo de una revisión sistemática](B35C01-protocolo-de-revision-sistematica.md) | [Bloque 35](README.md) · [Índice](../INDEX.md) | [B35C03 · Extracción de datos y riesgo de sesgo →](B35C03-extraccion-y-riesgo-de-sesgo.md) |
<!-- /nav -->
