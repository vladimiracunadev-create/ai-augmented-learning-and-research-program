<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B20C03 · Preprints, informes, datos y software](B20C03-preprints-informes-datos-y-software.md) | [Bloque 20](README.md) · [Índice](../INDEX.md) | [B20C05 · Metaanálisis →](B20C05-metanalisis.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B20C04 — Revisión sistemática paso a paso

Bloque: Tipología de artículos, tesis y publicaciones. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Ejecutar y reportar una búsqueda reproducible. Antes de empezar, escribe cómo buscarías hoy literatura sobre una pregunta tuya y marca qué parte de ese procedimiento otra persona no podría repetir.

## Conceptos y definiciones

[B20C02](B20C02-papers-empiricos-teoricos-y-de-revision.md) distinguió la revisión sistemática de otros artículos. Esta clase la ejecuta: pregunta, protocolo, consulta, deduplicación, cribado en dos fases, extracción y reporte. La idea que organiza todo es simple: cada registro encontrado debe terminar en un destino conocido, y cada destino debe tener una razón escrita antes o en el momento de decidirlo.

![Flujo de registros del ejemplo: 612 identificados, 454 únicos, 61 a texto completo y 14 incluidos](../../assets/diagramas/clases/B20C04.svg)

## Caso de apertura

Ana prepara el marco de su tesina sobre retroalimentación automática en cursos de programación (caso ficticio). Tiene 37 artículos en una carpeta, reunidos durante un año a partir de recomendaciones, hilos y sugerencias de un chatbot. Su directora le hace una sola pregunta: «¿Cómo sé que no dejaste fuera los que contradicen tu hipótesis?».

Ana no puede contestar, y no porque haya actuado de mala fe. No registró dónde buscó, con qué palabras ni qué descartó. Tiene seis semanas. Puede maquillar la carpeta con un diagrama de flujo reconstruido a posteriori o rehacer la búsqueda desde cero, sabiendo que quizá aparezcan trabajos que debiliten su capítulo. La primera opción es más rápida y produce un documento falso. La segunda exige acotar la pregunta lo suficiente como para que quepa en seis semanas.

## Conceptos clave en detalle

**1. Pregunta estructurada.** Pregunta descompuesta en elementos que se pueden convertir en criterios. *Definición operacional:* están fijados población, intervención o fenómeno, comparación cuando aplica y resultado de interés. *Contraejemplo:* «¿qué se sabe sobre IA y programación?» no permite decidir si un artículo entra o sale.

**2. Protocolo.** Documento fechado que describe el método antes de conocer los resultados. *Definición operacional:* contiene fuentes, consultas, criterios, campos de extracción y plan de síntesis, con versión. *Contraejemplo:* la sección de métodos escrita después de terminar.

**3. Cadena de búsqueda.** Expresión ejecutable en una fuente concreta. *Definición operacional:* se puede copiar, pegar y ejecutar; se conserva con fuente, filtros, fecha y número de resultados. *Contraejemplo:* «buscamos con palabras clave relacionadas».

**4. Cribado.** Aplicación de los criterios en fases, primero sobre título y resumen y después sobre texto completo. *Definición operacional:* cada registro tiene decisión y, en texto completo, una razón principal de exclusión. *Contraejemplo:* borrar del gestor de referencias lo que no convenció.

**5. Acuerdo entre revisores.** Grado en que dos personas, decidiendo por separado, toman la misma decisión. *Definición operacional:* se calcula sobre decisiones independientes, por ejemplo con porcentaje de acuerdo y kappa de Cohen. *Contraejemplo:* que la segunda persona apruebe la lista ya hecha por la primera.

**6. Registro de desviaciones.** Lista de cambios respecto del protocolo. *Definición operacional:* cada cambio tiene fecha, motivo y si se decidió antes o después de ver resultados. *Contraejemplo:* editar el protocolo para que coincida con lo que se hizo.

## Desarrollo

### De la pregunta a la consulta

Cada elemento de la pregunta se convierte en un bloque de sinónimos unidos por `OR`, y los bloques se unen con `AND`. Para el caso de Ana:

```text
("automated feedback" OR "automatic feedback" OR "intelligent tutoring")
AND (programming OR "computer science education" OR CS1)
AND (novice OR undergraduate OR student*)
```

Dos comprobaciones antes de ejecutarla en serio. Primero, un **conjunto de oro**: cinco o diez artículos que sabes que deberían aparecer. Si la consulta recupera 6 de 10, su sensibilidad sobre ese conjunto es 60 % y hay que revisar sinónimos. Segundo, la sintaxis por fuente: truncamientos, campos y comillas no funcionan igual en todas. PRISMA-S (Rethlefsen et al., 2021) detalla qué informar de cada búsqueda.

### Elegir fuentes

No todos los buscadores sirven como fuente principal. Gusenbauer y Haddaway (2020) evaluaron 28 sistemas y distinguen entre los adecuados para búsquedas sistemáticas y los que conviene usar solo como complemento, entre otras razones por limitaciones para construir y repetir consultas. La regla práctica: dos o tres fuentes que admitan consultas reproducibles, elegidas por disciplina, más seguimiento de citas de los incluidos. Un bibliotecario o bibliotecaria especializada es la mejora más barata disponible.

### Cribado y acuerdo

El porcentaje de acuerdo engaña cuando casi todo se excluye: dos personas que excluyen el 90 % al azar coincidirán mucho. Kappa descuenta el acuerdo esperado por azar: κ = (p_o − p_e)/(1 − p_e), donde p_o es el acuerdo observado y p_e el esperado según las tasas de inclusión de cada persona. El uso práctico es un piloto: cribar 100 registros por separado, mirar los desacuerdos, aclarar los criterios y solo entonces continuar.

### Extracción y síntesis

La ficha de extracción se diseña con dos o tres artículos muy distintos y se congela. Cada celda lleva localización en la fuente (página, tabla), para que un dato pueda comprobarse en un minuto. La síntesis puede ser narrativa estructurada, tabular o, si los estudios lo permiten, cuantitativa; eso último es el tema de [B20C05](B20C05-metanalisis.md).

### Dónde ayuda la IA y dónde hay que medirla

| Tarea | Uso razonable | Control mínimo |
|---|---|---|
| Sinónimos | Proponer términos | Probar contra el conjunto de oro |
| Cribado por resumen | Segunda opinión o priorización | Medir exclusiones erróneas sobre una muestra humana |
| Extracción | Prellenar fichas | Verificar cada dato contra la fuente |
| Referencias | Ninguno como fuente | Solo entran registros recuperados de una base |
| Redacción | Borrador del método | Cotejar cada frase con los artefactos |

## Ejemplo trabajado paso a paso

Ana rehace su revisión. Todos los números son **sintéticos**.

1. **Ejecutar.** Tres fuentes devuelven 248, 219 y 145 registros. Total identificado: 612.
2. **Deduplicar.** Por DOI normalizado y luego por título y año se retiran 158. Quedan 612 − 158 = 454 únicos.
3. **Pilotear el cribado.** Ana y un compañero deciden por separado sobre 100 registros. Ambos incluyen 12, ambos excluyen 80 y discrepan en 8 (4 en cada sentido).
4. **Calcular acuerdo.** p_o = 92/100 = 0,92. Cada uno incluye 16, así que p_e = 0,16·0,16 + 0,84·0,84 = 0,7312. κ = (0,92 − 0,7312)/(1 − 0,7312) = 0,70.
5. **Aclarar.** Los 8 desacuerdos se concentran en cursos de educación secundaria. Añaden al protocolo, con fecha: «se excluye enseñanza escolar». Es una desviación registrada, decidida antes de ver resultados de los estudios.
6. **Cribar por título y resumen.** De 454 se excluyen 393. Pasan 61 a texto completo.
7. **Cribar texto completo.** Se excluyen 47: 21 sin resultado medido, 14 con otra población, 9 sin retroalimentación automática y 3 no recuperables. Suma: 47. Quedan 14 incluidos.
8. **Cerrar la contabilidad.** 158 + 393 + 47 + 14 = 612. Todo registro tiene destino.
9. **Leer lo incómodo.** Cuatro de los 14 informan que la retroalimentación automática no mejoró el resultado. Dos no estaban en la carpeta original de Ana. El capítulo cambia: su pregunta pasa a ser en qué condiciones ayuda.

## Qué sostiene la evidencia y qué no

**Se sostiene:** que existen estándares públicos de reporte para la revisión (PRISMA 2020) y para la búsqueda (PRISMA-S), y que los sistemas de búsqueda difieren en su idoneidad para este uso.

**Se sostiene con condiciones:** que una revisión sistemática reduce el sesgo de selección del revisor. Lo reduce respecto de lo que controla; no elimina el sesgo de publicación ni los errores de los estudios incluidos.

**No se sostiene:** que un diagrama de flujo pruebe que el procedimiento ocurrió, ni que exista un número de fuentes o un valor de kappa que valide por sí solo una revisión.

**Queda abierto:** qué fracción del cribado puede delegarse a modelos sin perder estudios relevantes. La respuesta depende del corpus y debe estimarse en cada revisión.

## Práctica y laboratorio

Elige una pregunta acotada que puedas revisar en una tarde con fuentes abiertas. Escribe un protocolo de una página, ejecuta la consulta en dos fuentes, criba los primeros 60 registros únicos y entrega: consultas literales con fecha y conteos, hoja de decisiones, lista de exclusiones a texto completo con razón y diagrama de flujo que cuadre. Si trabajas en solitario, repite a ciegas 30 decisiones una semana después y compara: no es acuerdo entre revisores y debes rotularlo como consistencia propia.

## Ejercicios graduados

**Ejercicio 1 (básico).** Convierte «¿sirven los chatbots para estudiar?» en una pregunta estructurada con cuatro elementos.

<details><summary>Solución</summary>

Una opción: en estudiantes universitarios de primer año (población), ¿estudiar con un chatbot generativo (intervención), frente a estudiar con los apuntes del curso (comparación), se asocia con diferencias en una prueba sin ayuda aplicada una semana después (resultado)? Hay otras válidas; el criterio es que puedas decidir, leyendo un resumen, si el estudio entra.

</details>

**Ejercicio 2 (intermedio).** Un informe declara: 300 identificados, 70 duplicados, 180 excluidos por resumen, 55 a texto completo, 38 excluidos y 17 incluidos. Audita la contabilidad.

<details><summary>Solución</summary>

Tras deduplicar quedan 230. Si se excluyen 180 por resumen, deberían pasar 50 a texto completo, no 55. Y 55 − 38 = 17 cuadra con los incluidos. Hay por tanto 5 registros sin explicación entre las dos fases: pueden venir de otra vía (seguimiento de citas) o ser un error. El informe debe decir cuál es el caso.

</details>

**Ejercicio 3 (avanzado).** En un piloto de 200 registros, dos personas incluyen ambas 6, excluyen ambas 184 y discrepan en 10. Cada una incluyó 11. Calcula p_o y kappa y decide si seguirías cribando.

<details><summary>Solución</summary>

p_o = 190/200 = 0,95. Con tasa de inclusión 11/200 = 0,055 para ambas, p_e = 0,055² + 0,945² ≈ 0,896. κ = (0,95 − 0,896)/(1 − 0,896) ≈ 0,52. El 95 % de acuerdo sonaba excelente, pero sobre los casos que importan coinciden en 6 de 16 registros que al menos una quiso incluir. No seguiría: revisaría los 10 desacuerdos, reescribiría el criterio ambiguo y repetiría el piloto con registros nuevos.

</details>

## Autonomía y transferencia

Sin IA, responde: dos equipos ejecutan el mismo protocolo sobre el mismo tema con seis meses de diferencia e incluyen conjuntos distintos de estudios. ¿Significa eso que la revisión no era reproducible?

Acompaña tu respuesta con las comprobaciones que harías, en orden. Consulta la solución solo después del intento.

## Producto de evaluación

Paquete de búsqueda reproducible: protocolo fechado, consultas, hoja de decisiones, diagrama de flujo y registro de desviaciones.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. El resultado no constituye acreditación oficial.

## Errores frecuentes

- **Reconstruir el método al final.** La memoria rellena los huecos a favor de lo encontrado. Fecha el protocolo antes de buscar.
- **Usar una sola consulta sin probarla.** Sin conjunto de oro no sabes si es incapaz de recuperar lo central.
- **Informar porcentaje de acuerdo a secas.** Con muchas exclusiones obvias, es alto aunque los criterios fallen.
- **Excluir por el resultado.** «No encontró efecto» no es un criterio de elegibilidad.
- **Admitir referencias sugeridas por un chatbot.** Pueden no existir. Todo registro debe venir de una fuente consultable y quedar contado.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Pregunta | Tema | Cuatro elementos decidibles | Criterios probados en casos límite |
| Búsqueda | Palabras sueltas | Consultas literales con fecha y conteos | Validada con conjunto de oro |
| Cribado | Sin registro | Decisiones y razones | Piloto con kappa y criterios corregidos |
| Contabilidad | No cuadra | Cada registro con destino | Auditada por un tercero |
| Reporte | Método genérico | Sigue los ítems pertinentes de PRISMA | Incluye desviaciones y límites |

## Fuentes de apoyo

- Page et al. (2021). *The PRISMA 2020 statement: an updated guideline for reporting systematic reviews*. BMJ. [doi:10.1136/bmj.n71](https://doi.org/10.1136/bmj.n71) — Qué informar en la revisión; lee la lista de verificación y el diagrama de flujo.
- Rethlefsen et al. (2021). *PRISMA-S: an extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews*. Systematic Reviews. [doi:10.1186/s13643-020-01542-z](https://doi.org/10.1186/s13643-020-01542-z) — Sostiene la sección de consultas; lee los ítems sobre estrategias completas.
- Gusenbauer y Haddaway (2020). *Which academic search systems are suitable for systematic reviews or meta-analyses?* Research Synthesis Methods. [doi:10.1002/jrsm.1378](https://doi.org/10.1002/jrsm.1378) — Sostiene la elección de fuentes; lee la comparación entre sistemas.
- Cochrane. *Cochrane Handbooks and manuals*. [Página oficial](https://www.cochrane.org/authors/handbooks-and-manuals/handbook) — Manual de referencia en salud; útil por sus capítulos de búsqueda, selección y extracción. Comprueba la versión vigente.

## Para seguir

- [B20C05 — Metaanálisis](B20C05-metanalisis.md): qué hacer cuando los estudios incluidos admiten combinación cuantitativa.
- [B20C06 — Protocolos y registered reports](B20C06-protocolos-y-registered-reports.md): el compromiso previo, llevado a la investigación primaria.
- [B04C02 — Revisión del estado del arte](../04-metodologia-cientifica/B04C02-revision-del-estado-del-arte.md): la versión introductoria de la búsqueda.
- [B21C03 — Archivos, buscadores e infraestructura](../21-ecosistema-mundial-de-publicacion-cientifica/B21C03-archivos-buscadores-e-infraestructura.md): de dónde salen los registros que cribas.
- [Solución orientativa de B20C04](../../solutions/B20C04.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B20C03 · Preprints, informes, datos y software](B20C03-preprints-informes-datos-y-software.md) | [Bloque 20](README.md) · [Índice](../INDEX.md) | [B20C05 · Metaanálisis →](B20C05-metanalisis.md) |
<!-- /nav -->
