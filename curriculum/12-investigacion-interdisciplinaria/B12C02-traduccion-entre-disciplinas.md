<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B12C01 · Pensamiento sistémico](B12C01-pensamiento-sistemico.md) | [Bloque 12](README.md) · [Índice](../INDEX.md) | [B12C03 · Proyecto con equipos mixtos →](B12C03-proyecto-con-equipos-mixtos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B12C02 — Traducción entre disciplinas

Bloque: Investigación interdisciplinaria · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Transferir modelos sin forzar equivalencias.

## Concepto y glosario
Una analogía ayuda a formular preguntas, pero no prueba que dos fenómenos compartan leyes.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Coordinas un servicio de retroalimentación sobre borradores de tesis. Los estudiantes se quejan: esperan semanas. Una ingeniera industrial te dice que es un problema de colas y que se resuelve en una tarde: mide llegadas, mide capacidad, aplica el modelo. Una docente con veinte años dirigiendo tesis te dice que eso es absurdo, porque un borrador no es un cliente en una ventanilla: vuelve tres veces, los estudiantes aceleran o frenan según cómo ven la fila y la profesora lee distinto cuando tiene cuarenta pendientes.

Con cifras ficticias: la capacidad es de 15 revisiones por semana y llegan 12. La ingeniera propone aceptar dos más por semana, ya que «sobra capacidad». El modelo más simple que ella conoce predice que ese cambio, de 12 a 14, triplicaría el tiempo de espera. Y si la docente tiene razón sobre los reenvíos, podría ser peor aún.

La decisión difícil no es elegir entre las dos personas. Es averiguar qué parte del modelo se traslada intacta, qué parte se traslada con supuestos que hay que comprobar y qué parte no se traslada. Rechazar la analogía entera desperdicia una advertencia valiosa; aceptarla entera importa conclusiones que nadie verificó en este lugar.

> 💡 **Ejemplo breve.** Un modelo de colas ayuda a observar espera en servicios; los supuestos pueden no ajustarse a decisiones humanas.

![Tres niveles de transferencia de la teoría de colas a un servicio de tesis, con lo que exige cada uno](../../assets/diagramas/clases/B12C02.svg)

## Conceptos clave en detalle

**Dominio fuente y dominio destino.** Definición: el campo de donde se toma el modelo y el campo donde se quiere usar. Definición operacional: ambos se nombran junto con la población y la escala en que el modelo fue validado. Contraejemplo: «aplicar teoría de redes a la educación» no identifica ni modelo ni destino.

**Correspondencia.** Definición: asignación explícita entre un elemento del modelo y uno del destino. Definición operacional: cada variable tiene contraparte, unidad y procedimiento de medición. Contraejemplo: hacer corresponder «energía» con «motivación» sin unidad ni medida es una metáfora.

**Analogía superficial y analogía estructural.** Definición: la primera comparte apariencia; la segunda comparte relaciones entre elementos. Definición operacional: la analogía es estructural si las mismas relaciones que producen el resultado en la fuente están presentes en el destino. Contraejemplo: que un foro «se viralice» no lo vuelve una epidemia; hay que ver si existe algo que funcione como contacto, transmisión e inmunidad.

**Supuesto portante.** Definición: condición sin la cual la conclusión importada deja de seguirse. Definición operacional: al negarla, el resultado cambia de signo o de orden de magnitud. Contraejemplo: el color de la interfaz de la fila no es portante; que las llegadas no dependan de la longitud de la fila puede serlo.

**Falso amigo.** Definición: término compartido por dos disciplinas con significados distintos. Definición operacional: dos especialistas definen la palabra por separado y sus definiciones clasifican distinto un mismo caso. Contraejemplo: un término desconocido para una de las partes es una laguna de vocabulario, menos peligrosa porque se nota. Ejemplos de falsos amigos: «modelo», «validación», «significativo».

**Objeto de frontera.** Definición: artefacto que distintas comunidades usan para coordinarse sin interpretarlo de manera idéntica; el concepto es de Star y Griesemer. Definición operacional: cada parte puede trabajar con él en sus términos y los cambios en él son visibles para ambas. Contraejemplo: un informe que solo entiende quien lo escribió.

## Desarrollo

### Tres niveles de transferencia

Conviene separar qué se está trasladando, porque cada nivel exige una prueba distinta.

| Nivel | Qué se importa | Qué exige | En el caso de las tesis |
|---|---|---|---|
| Pregunta | Qué mirar | Casi nada | ¿Cuántos borradores hay en espera y cuánto llevan? |
| Relación contable | Una identidad o ley general | Definiciones consistentes y régimen estable | Pendientes = llegadas por semana × semanas de permanencia |
| Predicción cuantitativa | Un modelo paramétrico | Validar sus supuestos en el destino | Cuánto subirá la espera con 14 llegadas |

La mayoría de los abusos consiste en ganar credibilidad en el primer nivel y gastarla en el tercero.

### Qué viaja bien y qué no

La ley de Little afirma que, en un sistema estable, el número medio de elementos dentro es igual a la tasa media de llegada por el tiempo medio de permanencia: L = λW. Su alcance es notable porque no exige una distribución particular de llegadas ni de servicio. Viaja bien a la oficina de tesis, siempre que se defina qué es «estar dentro» y el periodo sea razonablemente estacionario.

En cambio, la fórmula del tiempo medio en el sistema del modelo M/M/1, W = 1/(μ − λ), supone un servidor, llegadas de Poisson, tiempos de servicio exponenciales e independencia. Con μ = 15 y λ = 12 da un tercio de semana; con λ = 14 da una semana. Ese salto es la advertencia valiosa. El número concreto no debe creerse hasta comprobar los supuestos.

### El protocolo de traducción

```mermaid
flowchart TD
    A[Modelo de la disciplina fuente] --> B[Tabla de correspondencias con unidades]
    B --> C[Lista de supuestos]
    C --> D{¿Cuáles son portantes?}
    D --> E[Comprobar portantes con datos o con expertos del destino]
    E -->|se sostienen| F[Usar la predicción, con alcance declarado]
    E -->|fallan y se puede corregir| B
    E -->|fallan sin arreglo| G[Conservar solo la pregunta o la relación contable]
```

### El conocimiento tácito del destino

Los supuestos que más fallan suelen ser los que nadie de la disciplina fuente pensaría en escribir. En el caso: que los elementos no reaccionan a la fila. Los estudiantes sí reaccionan, envían antes «para coger sitio» cuando hay atraso, y la profesora lee más rápido bajo presión. Por eso el protocolo incluye preguntar a quien conoce el destino: «cuéntame una semana en que esto se comportó de forma rara». Las anécdotas no validan un modelo, pero localizan supuestos.

## Ejemplo trabajado paso a paso

Cifras **ficticias** para el servicio de tesis.

1. **Correspondencias.** Elemento: un borrador enviado. Llegada: recepción. Permanencia: desde la recepción hasta la devolución con comentarios. Unidad de tiempo: semana.
2. **Relación contable.** Se observan 12 recepciones por semana y, en promedio, 36 borradores dentro. Por Little, W = L / λ = 36 / 12 = 3 semanas. Es una estimación de la espera media que no requirió cronometrar ningún borrador.
3. **Coherencia.** Se muestrean devoluciones y la permanencia media registrada es de 2,9 semanas. Compatible.
4. **Predicción ingenua.** M/M/1 con μ = 15 y λ = 12 predice 1/3 de semana. Lo observado es 3 semanas: nueve veces más. El modelo paramétrico, tal cual, queda rechazado para este sistema.
5. **Diagnóstico.** Los docentes explican que hay semanas de exámenes sin revisiones y que cerca del 40 % de los borradores vuelve. Fallan la capacidad constante y la independencia entre llegadas.
6. **Qué se conserva.** Se mantiene Little para monitorear: si λ sigue en 12 y se quiere una espera de 2 semanas, el trabajo en curso debe bajar a L = 12 × 2 = 24 borradores.
7. **Qué no se afirma.** No se promete cuánto subirá la espera con 14 llegadas. Se afirma que aceptar más trabajo en un sistema que ya acumula tres semanas es arriesgado y se propone un tope de borradores en curso, evaluado durante un semestre.

## Qué sostiene la evidencia y qué no

**Sostiene con demostración matemática** la relación L = λW bajo sus condiciones (Little, 1961).

**Sostiene con un estudio de caso influyente** que comunidades con intereses distintos pueden cooperar mediante objetos de frontera (Star y Griesemer, 1989). Es un concepto analítico surgido de un caso histórico; no garantiza que crear un documento compartido produzca cooperación.

**No sostiene** que compartir una ecuación implique compartir mecanismo. Fenómenos distintos pueden ajustarse a la misma forma funcional.

**No sostiene** que el fracaso de M/M/1 en este ejemplo invalide la teoría de colas para servicios académicos. Existen modelos con reingreso y capacidad variable; lo rechazado es esta transferencia con estos supuestos.

## Laboratorio guiado
Selecciona dos campos y mapea variables, unidades, mecanismos y límites de la analogía.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Identifica un caso donde la transferencia no funciona.

## Producto evaluable
Tabla de correspondencias y límites.

## Verificación
- ¿El producto cumple el objetivo «transferir modelos sin forzar equivalencias»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Ejercicios graduados

**Ejercicio 1 (básico).** Indica qué podría significar «validación» para una ingeniera de software, una psicómetra y una investigadora en aprendizaje automático, y qué malentendido concreto podría producirse en una reunión.

<details><summary>Solución</summary>

Ingeniería de software: comprobar que el producto sirve a la necesidad de uso. Psicometría: reunir evidencia de que las interpretaciones de un puntaje están justificadas. Aprendizaje automático: con frecuencia, evaluar en un conjunto separado para elegir modelo o hiperparámetros. Malentendido posible: «la prueba con IA ya está validada» puede querer decir que obtuvo buena métrica en validación, y ser oído como que sus puntajes pueden usarse para calificar personas.

</details>

**Ejercicio 2 (intermedio).** Una mesa de ayuda universitaria recibe 90 consultas por semana y tiene en promedio 135 abiertas. Calcula la permanencia media y el número de abiertas compatible con una permanencia de una semana. Nombra un supuesto a revisar antes de usar el resultado en marzo, mes de matrícula.

<details><summary>Solución</summary>

W = 135 / 90 = 1,5 semanas. Para W = 1 con la misma tasa, L = 90 abiertas. En matrícula la llegada no es estacionaria: las consultas se concentran y la cola crece durante semanas, de modo que aplicar promedios de régimen estable a ese periodo puede dar cifras engañosas. También conviene definir si una consulta reabierta cuenta como nueva.

</details>

**Ejercicio 3 (avanzado).** Se propone importar la «curva dosis-respuesta» de la farmacología para fijar cuántas horas semanales de tutoría con IA recomendar. Construye una tabla de tres correspondencias, identifica dos supuestos portantes dudosos y decide qué nivel de transferencia aceptas.

<details><summary>Solución</summary>

Correspondencias posibles: dosis con horas de uso activo; respuesta con desempeño sin ayuda en una prueba diferida; efecto adverso con pérdida de capacidad de resolver sin asistencia. Supuestos dudosos: que una hora sea una unidad homogénea (leer soluciones y resolver con pistas no son la misma «sustancia») y que la dosis pueda tratarse como asignada (quien va mal puede usar más). Nivel aceptable: la pregunta, incluida la posibilidad de rendimientos decrecientes o daño. No se acepta derivar un número óptimo de horas desde datos observacionales con esta analogía.

</details>

## Errores frecuentes

1. **Importar la conclusión sin los supuestos.** La fórmula viaja en la memoria; sus condiciones se quedan en el manual de origen.
2. **Mapear palabras en vez de relaciones.** Que dos campos hablen de «red» no dice nada sobre si comparten estructura.
3. **No escribir unidades.** Muchas falsas equivalencias se caen en cuanto se pregunta en qué se mide cada lado.
4. **Consultar solo a la disciplina fuente.** Quien domina el modelo no conoce los comportamientos del destino que lo rompen.
5. **Descartar todo tras el primer fallo.** Que falle la predicción cuantitativa no invalida la pregunta ni la relación contable.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Correspondencias | Metáfora | Variables con unidades | Procedimiento de medición en el destino |
| Supuestos | No listados | Listados | Portantes identificados y al menos uno comprobado |
| Límites | «Es solo una analogía» | Un caso donde falla | Frontera precisa entre lo que viaja y lo que no |
| Vocabulario | Términos ambiguos | Falsos amigos señalados | Definiciones contrastadas con personas de ambos campos |
| Uso | Predicción sin validar | Nivel de transferencia declarado | Decisión reversible con seguimiento |

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Fuentes de apoyo

- Little, J. D. C. (1961). *A Proof for the Queuing Formula: L = λW*. Operations Research. [DOI](https://doi.org/10.1287/opre.9.3.383) — Sostiene la relación contable usada en el ejemplo; lee el enunciado y sus condiciones.
- Star, S. L. y Griesemer, J. R. (1989). *Institutional Ecology, 'Translations' and Boundary Objects: Amateurs and Professionals in Berkeley's Museum of Vertebrate Zoology, 1907-39*. Social Studies of Science. [DOI](https://doi.org/10.1177/030631289019003001) — Origen del concepto de objeto de frontera; lee la definición y el caso del museo.

## Para seguir

- [B12C01 — Pensamiento sistémico](B12C01-pensamiento-sistemico.md): estructuras de retroalimentación que suelen ser candidatas a trasladarse.
- [B12C03 — Proyecto con equipos mixtos](B12C03-proyecto-con-equipos-mixtos.md): cómo organizar a las personas que validan la traducción.
- [B12C04 — Síntesis de evidencia entre disciplinas](B12C04-sintesis-de-evidencia-entre-disciplinas.md): qué hacer cuando, además de modelos, hay que reunir hallazgos.
- [Solución orientativa de esta clase](../../solutions/B12C02.md). Ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B12C01 · Pensamiento sistémico](B12C01-pensamiento-sistemico.md) | [Bloque 12](README.md) · [Índice](../INDEX.md) | [B12C03 · Proyecto con equipos mixtos →](B12C03-proyecto-con-equipos-mixtos.md) |
<!-- /nav -->
