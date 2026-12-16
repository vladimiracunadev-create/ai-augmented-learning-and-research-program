<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B05C02 · Prompts, contexto y trazabilidad](B05C02-prompts-contexto-y-trazabilidad.md) | [Bloque 05](README.md) · [Índice](../INDEX.md) | [B05C04 · Alucinaciones y citas fabricadas →](B05C04-alucinaciones-y-citas-fabricadas.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B05C03 — Verificación y colaboración crítica

Bloque: Agentes e IA · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Controlar errores correlacionados.

## Concepto y glosario
Coincidencia entre modelos no es evidencia independiente; verificación exige fuente, cálculo o reproducción.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Un equipo de divulgación prepara una línea de tiempo sobre la historia de un instrumento de laboratorio. Para ahorrar, adopta una regla: una fecha se publica si tres modelos de proveedores distintos la confirman por separado. Con esa regla aprueban 140 fechas en una tarde.

Una lectora envía la fotografía de un catálogo de época que contradice una de ellas. Los tres modelos habían dado el mismo año equivocado, que es también el que repiten numerosas páginas web. La editora tiene que decidir qué hace con las otras 139. Verificarlas todas contra fuentes originales cuesta unas tres semanas. Retirar la línea de tiempo desperdicia un trabajo en su mayor parte probablemente correcto. Corregir solo la fecha denunciada supone que el fallo fue un accidente aislado.

Lo que necesita es un razonamiento sobre el *mecanismo* del error. Si los tres votos hubieran sido independientes, una coincidencia errónea sería muy rara. Si comparten origen, tres votos valen poco más que uno, y las 139 restantes tienen un nivel de garantía muy inferior al que la regla parecía ofrecer.

> 💡 **Ejemplo breve.** Tres modelos pueden repetir la misma fecha errónea debido a datos similares.

![Barras de la tasa de fallo simultáneo de tres evaluadores: 0,8, 5,3 y 14,9 por ciento según la causa común](../../assets/diagramas/clases/B05C03.svg)

## Conceptos clave en detalle

**Error correlacionado.** Fallo que tiende a aparecer a la vez en varios evaluadores por compartir una causa. *Definición operacional:* la frecuencia observada de fallos simultáneos supera el producto de las frecuencias individuales. *Contraejemplo:* dos personas que se equivocan en sumas distintas por distracciones sin relación.

**Evidencia independiente.** Evidencia cuyo camino hasta ti no pasa por la misma fuente o el mismo proceso que la anterior. *Definición operacional:* si la primera fuente estuviera equivocada, la segunda no lo estaría por esa razón. *Contraejemplo:* dos artículos periodísticos que copian la misma nota de prensa.

**Verificación.** Comparación de una afirmación con algo capaz de desmentirla: documento original, cálculo o reproducción. *Definición operacional:* puedes describir qué resultado de la comprobación te habría hecho marcarla como falsa. *Contraejemplo:* preguntar al mismo modelo «¿estás seguro?».

**Fuente original.** Documento, dato o registro más cercano al hecho afirmado. *Definición operacional:* se cita con localizador (página, tabla, folio, fila). *Contraejemplo:* una enciclopedia que resume el artículo es útil para orientarse y no es el original.

**Crítica y réplica.** Intercambio en el que una parte intenta tumbar una afirmación y otra responde con evidencia. *Definición operacional:* cada objeción termina en uno de tres estados: resuelta con evidencia, aceptada con cambio o pendiente. *Contraejemplo:* dos modelos que intercambian párrafos hasta que uno cede por cortesía.

**Afirmación no comprobada.** Enunciado para el que no se realizó o no pudo completarse una verificación. *Definición operacional:* figura con ese estado en la tabla y con el motivo. *Contraejemplo:* «refutada»; no haber encontrado la fuente no demuestra que sea falsa.

## Desarrollo

### Por qué la mayoría no salva

Con tres evaluadores independientes que fallan cada uno el 20 % de las veces, los tres fallan a la vez el 0,2³ = 0,8 % de las veces. Supón ahora que el 20 % individual tiene dos componentes: en un 15 % de los casos hay una causa común (la fuente que todos aprendieron está mal) y el resto son fallos propios. Cada evaluador sigue fallando el 20 %, pero los fallos simultáneos se disparan.

```python
import random
rng = random.Random(7)
N, p, q = 100_000, 0.20, 0.15
def fallan(q):
    propio = (p - q) / (1 - q)
    todos = 0
    for _ in range(N):
        if rng.random() < q:
            todos += 1
        else:
            todos += all(rng.random() < propio for _ in range(3))
    return todos / N
for q_ in (0.0, 0.05, 0.15):
    print(q_, round(fallan(q_), 3))
```

La salida es `0.0 0.008`, `0.05 0.053` y `0.15 0.149`: con la misma tasa individual, la tasa de fallo conjunto pasa de menos del 1 % a cerca del 15 %. Mirando solo la precisión de cada modelo, los tres escenarios son indistinguibles.

La idea no es nueva. Knight y Leveson (1986) pusieron a prueba el supuesto de independencia en la programación con múltiples versiones, donde equipos distintos escriben programas para la misma especificación, y encontraron fallos coincidentes en número incompatible con la independencia. Personas distintas, trabajando por separado, pueden equivocarse en los mismos lugares difíciles.

### Jerarquía de comprobaciones

| Comprobación | Qué detecta | Qué no detecta |
|---|---|---|
| Preguntar otra vez al mismo modelo | Inestabilidad de la respuesta | Errores estables |
| Preguntar a otro modelo | Algunos errores idiosincrásicos | Errores de origen común |
| Buscar en la web | Ausencia total de rastro | Errores muy copiados |
| Abrir la fuente original | Atribuciones falsas | Errores de la propia fuente |
| Recalcular desde los datos | Errores aritméticos y de proceso | Datos mal recogidos |
| Reproducir con método o datos nuevos | Parte de los errores del original | Sesgos compartidos por el método |

### Triaje: qué verificar primero

El tiempo de verificación es finito, así que se ordena por dos preguntas: ¿cuánto daño hace si es falsa? y ¿cuánto cambiaría mi conclusión? Las afirmaciones altas en ambas van a fuente original; las intermedias, a una muestra aleatoria; las bajas pueden publicarse con su estado declarado. La muestra debe ser aleatoria: si eliges a mano las filas que verificas, tenderás a elegir las que ya te parecen seguras.

```mermaid
flowchart TD
    A[Afirmación] --> B{¿Daño alto o cambia la conclusión?}
    B -->|Sí| C[Fuente original o recálculo]
    B -->|No| D{¿Entró en la muestra aleatoria?}
    D -->|Sí| C
    D -->|No| E[Publicar como no comprobada]
    C --> F{Resultado}
    F -->|Coincide| G[Verificada con localizador]
    F -->|Contradice| H[Corregir y buscar errores hermanos]
    F -->|Inaccesible| E
```

### Límites de la colaboración crítica

Pedir a un modelo que critique es útil para generar objeciones que no se te habían ocurrido. Tiene dos límites: puede producir objeciones infundadas con la misma fluidez que las válidas, y puede retirar una objeción correcta si le insistes. Por eso la crítica propone y la fuente dispone. El tono de la réplica no es un dato.

## Ejemplo trabajado paso a paso

Caso **ficticio**: un párrafo dice «La matrícula del programa pasó de 240 a 300 personas, un aumento del 20 %, según el informe anual».

1. **Descomponer.** C1: el valor inicial fue 240. C2: el valor final fue 300. C3: el aumento fue del 20 %. C4: esas cifras constan en el informe anual.
2. **Crítica.** Se pide a un modelo objetar. Propone que las dos cifras podrían referirse a poblaciones distintas y que «hay errores conocidos en ese informe», sin precisar.
3. **Clasificar la crítica.** La primera es comprobable; la segunda queda pendiente por falta de contenido verificable.
4. **Abrir la fuente.** La tabla 2 del informe ficticio da 240 matriculados de primer año en el primer periodo y 300 matriculados *totales* en el segundo. C1 y C2 existen, pero no son comparables. La objeción era correcta.
5. **Recalcular.** Incluso si lo fueran, (300 − 240)/240 = 25 %. El 20 % resulta de dividir 60 entre 300. C3 es falsa por cálculo, con independencia de la fuente.
6. **Buscar errores hermanos.** Se revisan los demás porcentajes del documento, porque dividir por el valor final puede ser un hábito de quien redactó.
7. **Tabla final.** C1 verificada con alcance «primer año»; C2 verificada con alcance «total»; C3 refutada por recálculo; C4 verificada con localizador.
8. **Conclusión propia.** «El informe no permite calcular la variación de matrícula con estas dos cifras. Solicitaría la serie de matrícula total para ambos periodos».

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que la independencia entre evaluadores no puede suponerse por el mero hecho de que sean distintos; Knight y Leveson (1986) lo mostraron experimentalmente para versiones de software, y el argumento probabilístico es general.

**Sostiene con firmeza** que un error de cálculo puede detectarse recalculando, sin recurrir a ninguna autoridad.

**Sostiene con menos precisión** cuánta correlación hay entre los errores de modelos de lenguaje concretos: depende de modelos, tareas y fechas. Los parámetros de la simulación (15 %, 20 %) son inventados para ilustrar.

**No sostiene** que consultar varios modelos sea inútil, ni que la fuente original sea infalible. Un catálogo de época también puede tener una errata. La verificación reduce tipos específicos de error y debe decir cuáles.

## Laboratorio guiado
Pide una crítica y una réplica; valida dos afirmaciones con fuentes originales y repite un cálculo.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Elabora la conclusión propia y reconoce lo no comprobado.

## Producto evaluable
Tabla afirmación-evidencia-resultado.

## Verificación
- ¿El producto cumple el objetivo «controlar errores correlacionados»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Indica qué comprobación usarías para cada afirmación: (a) «el artículo afirma que la muestra fue de 64 personas»; (b) «la media de 4, 7, 9 y 12 es 8»; (c) «este script produce la figura 3».

<details><summary>Solución</summary>

(a) Abrir el artículo y localizar la sección o tabla de muestra. (b) Recalcular: la suma es 32 y la media 8; es correcta. (c) Reproducir: ejecutar el script en un entorno declarado con los datos indicados y comparar la figura. Preguntarle a otro modelo no es la comprobación adecuada en ninguno de los tres.

</details>

**Ejercicio 2 (intermedio).** En una auditoría ficticia, el evaluador A falló en 30 de 200 afirmaciones, el B en 40 de 200 y ambos fallaron a la vez en 22. ¿Cuántos fallos simultáneos esperarías si fueran independientes? ¿Qué concluyes para una regla «publicar si ambos coinciden»?

<details><summary>Solución</summary>

Tasas: 15 % y 20 %. Bajo independencia, fallarían a la vez 0,15·0,20 = 3 %, es decir, 6 afirmaciones. Se observan 22 (11 %), unas 3,7 veces lo esperado. La coincidencia entre A y B aporta mucha menos garantía de la que sugiere multiplicar tasas. Falta además distinguir si en esos 22 casos dieron la *misma* respuesta errónea, que es lo que haría pasar la regla de acuerdo.

</details>

**Ejercicio 3 (avanzado).** En la línea de tiempo del caso quedan 139 fechas sin verificar y puedes revisar 30 contra fuente original. Diseña la selección. Después responde: si la verdadera tasa de error fuera del 10 % y las 30 se eligieran de forma aleatoria e independiente, ¿cuál sería la probabilidad de no encontrar ningún error?

<details><summary>Solución</summary>

Selección: primero separar las fechas de daño alto (las que sostienen titulares o atribuyen prioridad) y verificarlas todas; con el resto, sorteo con semilla registrada, idealmente estratificado por tipo de fuente. Probabilidad de ver cero errores con tasa 10 % y 30 extracciones independientes: 0,9³⁰ ≈ 4,2 %. No encontrar errores sería evidencia contra una tasa de 10 % o mayor, pero no demostraría que la tasa es cero: con tasa 3 %, se verían cero errores el 0,97³⁰ ≈ 40 % de las veces. Muestrear sin reemplazo de 139 cambia algo las cifras.

</details>

## Errores frecuentes

- **Contar modelos como testigos.** Comparten buena parte de sus datos de origen, así que sus votos no se suman.
- **Verificar lo fácil.** Se comprueban diez detalles accesibles y queda sin abrir la única afirmación que sostiene la conclusión.
- **Confundir «no encontrado» con «falso».** La ausencia en una búsqueda autoriza el estado «no comprobado», no el de «refutado».
- **Corregir el caso y no buscar a sus hermanos.** Un error con mecanismo suele repetirse; la corrección aislada deja el resto en pie.
- **Dejar que la insistencia decida.** Si un modelo cambia de respuesta porque lo presionaste, has medido su docilidad.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Descomposición | Párrafos enteros como una afirmación | Afirmaciones atómicas | Separa hecho, cálculo y atribución |
| Elección de comprobación | Consulta a otro modelo | Fuente original o recálculo según el caso | Explica qué error no detectaría su comprobación |
| Evidencia | Enlaces genéricos | Localizador por afirmación | Recálculo reproducible por un tercero |
| Correlación | No se considera | Identifica una causa común posible | Ajusta la regla de decisión en consecuencia |
| Conclusión | Todo «verificado» | Estados diferenciados | Declara lo no comprobado y qué haría falta |

## Fuentes de apoyo

- Knight, J. C. y Leveson, N. G. (1986). *An experimental evaluation of the assumption of independence in multiversion programming*. IEEE Transactions on Software Engineering. [DOI](https://doi.org/10.1109/TSE.1986.6312924) — Evidencia experimental de fallos coincidentes; lee diseño y resultados.
- Eckhardt, D. E. y Lee, L. D. (1985). *A Theoretical Basis for the Analysis of Multiversion Software Subject to Coincident Errors*. IEEE Transactions on Software Engineering. [DOI](https://doi.org/10.1109/TSE.1985.231895) — Da la base probabilística de por qué la mayoría no protege ante errores coincidentes; basta la introducción.

## Para seguir

- Antes: [B05C02 · Prompts, contexto y trazabilidad](B05C02-prompts-contexto-y-trazabilidad.md).
- Después: [B06C01 · Búsqueda bibliográfica y fuentes](../06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md), para localizar fuentes originales, y [B06C03 · Grafos y gestión de contradicciones](../06-motor-de-conocimiento/B06C03-grafos-y-gestion-de-contradicciones.md), para cuando dos fuentes verificadas no coinciden.
- Solución orientativa de la prueba de autonomía: [B05C03](../../solutions/B05C03.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B05C02 · Prompts, contexto y trazabilidad](B05C02-prompts-contexto-y-trazabilidad.md) | [Bloque 05](README.md) · [Índice](../INDEX.md) | [B05C04 · Alucinaciones y citas fabricadas →](B05C04-alucinaciones-y-citas-fabricadas.md) |
<!-- /nav -->
