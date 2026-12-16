<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B06C02 · RAG y fragmentación](B06C02-rag-y-fragmentacion.md) | [Bloque 06](README.md) · [Índice](../INDEX.md) | [B06C04 · Gestión de referencias y notas →](B06C04-gestion-de-referencias-y-notas.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B06C03 — Grafos y gestión de contradicciones

Bloque: Motor de conocimiento · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Modelar conceptos y procedencia.

## Concepto y glosario
Un grafo representa entidades y relaciones; dos afirmaciones contradictorias deben mantener fuentes y condiciones distintas.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Una estudiante de doctorado mantiene notas sobre ayudas graduadas en la resolución de problemas. En marzo apuntó «las pistas mejoran la retención (F1)». En octubre apunta «las pistas empeoran la retención (F2)». Su asistente, al que pidió consolidar el cuaderno, fusionó ambas en una frase: «la evidencia sobre pistas es mixta».

La frase no es falsa y le acaba de destruir su mejor pregunta de tesis. F1 estudiaba principiantes y F2, personas con experiencia. Puestas con sus condiciones, las dos notas no dicen que la evidencia sea mixta: sugieren que el efecto podría depender del nivel previo, que es una hipótesis contrastable.

Ahora tiene que decidir cómo guardar su conocimiento. Un documento corrido es rápido de escribir y colapsa matices en cada reescritura. Un grafo con fuente y condiciones por relación conserva la diferencia, a cambio de disciplina en cada entrada y de un esquema que habrá que mantener. La clase trata de ese segundo camino y de cuándo vale lo que cuesta.

> 💡 **Ejemplo breve.** A mejora B en población X, pero no en Y; el contexto evita una generalización indebida.

![Grafo de cinco relaciones ficticias sobre pistas, retención y velocidad, con su población y la clasificación de cada par opuesto](../../assets/diagramas/clases/B06C03.svg)

## Conceptos clave en detalle

**Triple.** Enunciado de la forma sujeto–relación–objeto. *Definición operacional:* sujeto y objeto son entidades con identificador y la relación pertenece a un vocabulario cerrado que has definido. *Contraejemplo:* («pistas», «tienen algo que ver con», «aprender») no permite decidir si otro triple lo contradice.

**Calificador.** Información adjunta a una relación que fija sus condiciones: población, periodo, medida, contexto. *Definición operacional:* cambiar su valor puede cambiar la verdad del enunciado. *Contraejemplo:* el color con que se dibuja la arista.

**Procedencia.** Registro de dónde salió un enunciado, quién lo introdujo y cuándo. *Definición operacional:* cada arista remite a fuente con localizador y a fecha de incorporación. *Contraejemplo:* una bibliografía al final del cuaderno que no dice qué fuente respalda qué arista.

**Contradicción.** Dos enunciados que no pueden ser verdaderos a la vez *bajo las mismas condiciones*. *Definición operacional:* mismos sujeto, relación, objeto y calificadores pertinentes, con polaridad opuesta. *Contraejemplo:* «mejora en principiantes» y «empeora en expertos» son compatibles.

**Inferencia inválida.** Arista derivada que no se sigue de las aristas de partida. *Definición operacional:* puedes construir un mundo en el que las premisas sean ciertas y la conclusión, falsa. *Contraejemplo de inferencia válida:* si «es subtipo de» se definió como transitiva, de A subtipo de B y B subtipo de C se sigue A subtipo de C.

**Registro de cambios.** Historial de altas, correcciones y retiradas en el grafo. *Definición operacional:* una arista retirada conserva su contenido, la fecha y el motivo. *Contraejemplo:* borrar la fila cuando aparece un estudio nuevo.

## Desarrollo

### Del texto al triple con calificadores

La frase «en un estudio con estudiantes de primer año, ofrecer pistas graduadas mejoró la puntuación en una prueba a los 30 días» se descompone así:

| Campo | Valor |
|---|---|
| sujeto | pistas graduadas |
| relación | mejora |
| objeto | puntuación en prueba diferida |
| población | primer año |
| medida y plazo | prueba a 30 días |
| fuente y localizador | F1, tabla correspondiente |
| estado | leído en fuente / tomado de resumen / propuesto por IA |
| fecha de alta | la de incorporación |

El campo `estado` evita que una arista sugerida por un asistente adquiera, por estar en el grafo, la misma apariencia que una leída en la fuente. Los modelos de grafos de conocimiento ofrecen varias formas técnicas de representar este contexto; Hogan et al. (2021) dan un panorama amplio de modelos de datos, esquemas, identidad y contexto.

### Tres situaciones que parecen contradicción

```mermaid
flowchart TD
    A[Dos aristas con signo opuesto] --> B{¿Se conocen los calificadores de ambas?}
    B -->|No| C[Indeterminada: volver a la fuente]
    B -->|Sí| D{¿Coinciden en población, medida y plazo?}
    D -->|No| E[Condiciones distintas: conservar ambas]
    D -->|Sí| F[Contradicción candidata: leer métodos]
    F --> G{¿Se explica por diseño o precisión?}
    G -->|Sí| H[Anotar la explicación]
    G -->|No| I[Contradicción abierta: posible pregunta de investigación]
```

El diagrama nunca llega a «elegir la ganadora y borrar la otra». Resolver una contradicción es añadir información: un calificador que faltaba, una explicación o la constancia de que sigue abierta.

### Inferencias que el grafo invita a hacer mal

Un grafo facilita seguir caminos, y eso es un peligro. De «las pistas aumentan el tiempo en tarea» y «el tiempo en tarea se asocia con la retención» no se sigue «las pistas mejoran la retención»: la primera arista puede ser causal, la segunda es una asociación y el tiempo extra inducido por pistas puede no ser del tipo que ayuda. Tampoco se transfieren calificadores: unir una arista sobre secundaria con otra sobre universidad produce una conclusión sobre ninguna población. Regla práctica: toda arista derivada se marca como derivada, lista sus premisas y no se cita como hallazgo.

### Cuándo no usar un grafo

Para veinte notas sobre un tema, una tabla con las mismas columnas hace el trabajo. El grafo empieza a compensar cuando necesitas consultar por varias entradas, cuando las entidades se repiten entre muchas fuentes o cuando otros van a ampliar el material. Y ningún formato corrige la extracción: un triple mal leído queda mal, con la agravante de parecer estructurado. «Exportable» puede significar algo tan simple como un CSV o un JSON con esas columnas.

## Ejemplo trabajado paso a paso

Cinco aristas **ficticias** y un detector mínimo.

1. **Datos.** F1: pistas mejoran retención en novatos. F2: no la mejoran en expertos. F3: no la mejoran en novatos. F4: pistas mejoran velocidad, población no registrada. F5: no mejoran velocidad en novatos.
2. **Regla.** Para cada par con mismos sujeto, relación y objeto y signo opuesto: si falta la población, `indeterminada`; si coincide, `candidata`; si difiere, `condiciones distintas`.
3. **Código.**

```python
from itertools import combinations
T = [  # sujeto, relación, objeto, signo, población, fuente
    ("pistas", "mejora", "retención", +1, "novatos", "F1"),
    ("pistas", "mejora", "retención", -1, "expertos", "F2"),
    ("pistas", "mejora", "retención", -1, "novatos", "F3"),
    ("pistas", "mejora", "velocidad", +1, None, "F4"),
    ("pistas", "mejora", "velocidad", -1, "novatos", "F5"),
]
for a, b in combinations(T, 2):
    if a[:3] == b[:3] and a[3] != b[3]:
        if a[4] is None or b[4] is None: tipo = "indeterminada"
        elif a[4] == b[4]: tipo = "candidata"
        else: tipo = "condiciones distintas"
        print(a[5], b[5], a[2], tipo)
```

4. **Salida.** `F1 F2 retención condiciones distintas`, `F1 F3 retención candidata`, `F4 F5 velocidad indeterminada`.
5. **Actuar sobre cada caso.** F1–F2: conservar ambas y anotar la hipótesis de moderación por experiencia. F1–F3: abrir los dos métodos; supón que F1 midió a los 7 días y F3 a los 60. Faltaba el calificador `plazo`. F4–F5: volver a F4 y completar la población antes de decir nada.
6. **Comprobar lo que no salió.** F2 y F3 tienen el mismo signo y el detector no los compara. Que ambos sean negativos no los vuelve equivalentes: sus poblaciones difieren.
7. **Registrar.** Alta del campo `plazo`, con fecha y motivo «F1 y F3 difieren en momento de medición». La versión anterior se conserva.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que los grafos de conocimiento son un modelo maduro para integrar entidades y relaciones de fuentes diversas, y que contexto y procedencia requieren tratamiento explícito (Hogan et al., 2021).

**Sostiene por lógica elemental** que dos enunciados con condiciones distintas no se contradicen por tener signo opuesto, y que encadenar asociaciones no produce una relación causal.

**Es materia de diseño** qué calificadores incluir. No hay lista universal: demasiado pocos generan contradicciones falsas; demasiados hacen que ningún par sea comparable.

**No sostiene** que construir un grafo mejore por sí mismo el aprendizaje o la calidad de una investigación, ni que un detector automático encuentre todas las contradicciones. Los efectos sobre pistas usados en la clase son inventados.

## Laboratorio guiado
Crea un conjunto de triples sujeto-relación-objeto con fuente, fecha y certeza; identifica contradicciones.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Justifica dos relaciones y elimina una inferencia inválida.

## Producto evaluable
Grafo exportable y registro de cambios.

## Verificación
- ¿El producto cumple el objetivo «modelar conceptos y procedencia»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Convierte en triple con calificadores: «En un curso en línea de estadística, los cuestionarios semanales se asociaron con menor abandono durante el primer mes». Señala qué palabra del original no puedes cambiar por «causan».

<details><summary>Solución</summary>

Sujeto: cuestionarios semanales. Relación: se asocia negativamente con. Objeto: abandono. Calificadores: población o contexto, curso en línea de estadística; plazo, primer mes; fuente y localizador, pendientes de completar. La palabra es «asociaron»: el enunciado no informa de un diseño que permita escribir «causan» o «reducen».

</details>

**Ejercicio 2 (intermedio).** Clasifica cada par como contradicción candidata, condiciones distintas o indeterminado: (a) «el método M supera a N en precisión, datos en inglés» / «N supera a M en precisión, datos en español»; (b) «M supera a N en precisión, conjunto D, versión 1» / «M no supera a N en precisión, conjunto D, versión 1»; (c) «M es mejor que N» / «N es mejor que M».

<details><summary>Solución</summary>

(a) Condiciones distintas: cambia el idioma de los datos. (b) Contradicción candidata: coinciden método, medida, conjunto y versión; toca leer particiones, semillas e incertidumbre. (c) Indeterminado: «mejor» no especifica medida ni condiciones; uno podría referirse a coste y otro a precisión. Antes de clasificar hay que volver a las fuentes.

</details>

**Ejercicio 3 (avanzado).** Un grafo contiene: A «inhibe» B (in vitro, fuente 1); B «se asocia con» C (cohorte humana, fuente 2). Un asistente propone añadir A «previene» C. Enumera las razones por las que la inferencia es inválida y escribe qué arista sí aceptarías.

<details><summary>Solución</summary>

Razones: se mezclan contextos (in vitro y humanos); la segunda relación es asociación, sin dirección causal establecida; inhibir B en un sistema no implica modificar C aun si B causara C; y «previene» es una relación nueva que ninguna premisa contiene. Aceptable: una arista de tipo «hipótesis derivada: A podría modificar C vía B», con estado «propuesto por IA», premisas enlazadas a ambas fuentes, fecha y la observación que permitiría contrastarla. No debe poder exportarse junto a los hallazgos sin su marca.

</details>

## Errores frecuentes

- **Fusionar en «la evidencia es mixta».** Elimina los calificadores, que suelen ser lo más informativo de la discrepancia.
- **Relaciones de texto libre.** Si cada arista usa un verbo distinto, ninguna consulta encuentra los pares comparables.
- **Seguir caminos como si fueran pruebas.** Encadenar aristas mezcla poblaciones y convierte asociaciones en causas.
- **Borrar la arista perdedora.** Se pierde la razón del cambio y la posibilidad de revisarlo cuando aparezca un tercer estudio.
- **No distinguir origen.** Una arista propuesta por un modelo y otra leída en una tabla terminan pareciendo igual de sólidas.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Modelado | Relaciones vagas | Vocabulario cerrado y calificadores | Justifica qué calificadores incluye y cuáles no |
| Procedencia | Bibliografía general | Fuente y localizador por arista | Estado de lectura y autoría de cada alta |
| Contradicciones | Se borran o se fusionan | Clasificadas según condiciones | Una contradicción abierta convertida en pregunta contrastable |
| Inferencias | Derivadas sin marcar | Marcadas y con premisas | Contraejemplo que invalida una derivación |
| Mantenimiento | Sin historial | Exportación y registro de cambios | Otra persona reconstruye una decisión pasada |

## Fuentes de apoyo

- Hogan, A. et al. (2021). *Knowledge Graphs*. ACM Computing Surveys. [DOI](https://doi.org/10.1145/3447772) — Panorama de modelos, identidad y contexto; lee las secciones sobre modelos de datos y contexto.
- Moreau, L. y Missier, P. (eds.). *PROV-DM: The PROV Data Model*. W3C. [Página oficial](https://www.w3.org/TR/prov-dm/) — Vocabulario estándar para registrar procedencia; lee la visión general de entidades, actividades y agentes.

## Para seguir

- Antes: [B06C02 · RAG y fragmentación](B06C02-rag-y-fragmentacion.md) y [B05C03 · Verificación y colaboración crítica](../05-agentes-e-ia/B05C03-verificacion-y-colaboracion-critica.md).
- Después: [B07C01 · Entorno reproducible](../07-laboratorios/B07C01-entorno-reproducible.md), para que el grafo y sus exportaciones puedan regenerarse.
- Solución orientativa de la prueba de autonomía: [B06C03](../../solutions/B06C03.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B06C02 · RAG y fragmentación](B06C02-rag-y-fragmentacion.md) | [Bloque 06](README.md) · [Índice](../INDEX.md) | [B06C04 · Gestión de referencias y notas →](B06C04-gestion-de-referencias-y-notas.md) |
<!-- /nav -->
