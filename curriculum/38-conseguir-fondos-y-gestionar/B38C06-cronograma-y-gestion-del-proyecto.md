<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B38C05 · El presupuesto de un proyecto](B38C05-presupuesto-de-un-proyecto.md) | [Bloque 38](README.md) · [Índice](../INDEX.md) | [B39C01 · Investigación histórica y de archivo →](../39-metodos-de-otras-disciplinas/B39C01-investigacion-historica-y-de-archivo.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B38C06 — Cronograma y gestión del proyecto

Bloque: Conseguir fondos y gestionar · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Construir un cronograma con dependencias, calcular su ruta crítica y sus holguras y decidir de antemano qué hacer y qué recortar si algo se atrasa.

## Concepto y glosario
Gestionar un proyecto es saber, en cualquier semana, qué tiene que estar listo para seguir, cuánto puede atrasarse cada cosa y qué harás cuando algo se atrase.

Una **dependencia** es una relación de orden: B no empieza hasta que termine A. La **ruta crítica** es la cadena de actividades dependientes que suma más tiempo y fija la duración. La **holgura** es cuánto puede atrasarse una actividad sin atrasar el final. El **colchón** es el tiempo entre el final calculado y el plazo real.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Escribe unas diez actividades de tu tesis, pon una flecha solo donde una **no puede** empezar sin la otra y estima duraciones. Predice tu ruta crítica antes de calcularla con el script.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Red de diez actividades de una tesis ficticia: la ruta crítica de 40 semanas pasa por ética, piloto, campo, análisis, escritura y revisión; instrumento, scripts y método tienen holguras de 5, 10 y 17 semanas](../../assets/diagramas/clases/B38C06.svg)

## Caso de apertura

Daniela tiene 48 semanas para entregar su tesis (persona y plazos ficticios) y una carta Gantt donde todo cabe. En marzo, el comité de ética se atrasa seis semanas. Ella reacciona trabajando más: adelanta los scripts de análisis y pule el capítulo de método. Dos meses después la fecha de entrega no ha mejorado ni un día.

Su Gantt decía **cuándo** pensaba hacer cada cosa, pero no **qué dependía de qué**. Nada de lo que aceleró estaba en la cadena que fijaba la fecha.

> 💡 **Ejemplo breve.** Si el arroz tarda 20 minutos y la ensalada 5, picar la ensalada en 3 minutos no adelanta el almuerzo. La ensalada tiene 15 minutos de holgura; el arroz es la ruta crítica.

## Conceptos clave en detalle

**Actividad.** Unidad de trabajo con inicio, término y producto. *Definición operacional:* se nombra con lo que queda hecho y tiene duración. *Contraejemplo:* «avanzar con la tesis».

**Dependencia.** Restricción de orden. *Definición operacional:* puedes completar «B no puede empezar sin A porque…». *Contraejemplo:* escribir el método después del análisis solo porque así está en el índice.

**Ruta crítica.** Secuencia de actividades con holgura cero. *Definición operacional:* un día de atraso en ella es un día de atraso en el final. *Contraejemplo:* llamar crítica a la actividad que más miedo te da.

**Holgura.** Margen de una actividad. *Definición operacional:* fin más tardío permitido menos fin más temprano posible. *Contraejemplo:* sumar holguras de actividades encadenadas; a menudo comparten el mismo margen.

**Riesgo.** Algo que puede ocurrir y cambiaría el plan. *Definición operacional:* tiene señal temprana, respuesta preparada y fecha en que se decide. *Contraejemplo:* «pueden surgir imprevistos».

## Desarrollo

### De la lista a la red

Parte desde la entrega y pregunta hacia atrás qué necesitas tener para llegar. Revisa cada flecha: ¿es imposible empezar B sin A, o solo más cómodo? Los scripts de análisis pueden escribirse con datos de prueba mientras esperas al comité; pilotear con personas, no. E incluye **las esperas** (ética, permisos, lectura de la dirección): no trabajas en ellas, pero suelen estar en la ruta crítica.

### Calcular la ruta y las holguras

El método se llama CPM (*Critical Path Method*) y viene de la ingeniería de fines de los años cincuenta (Kelley y Walker, 1959). Son dos pasadas:

1. **Hacia adelante.** Cada actividad empieza cuando termina la última de sus predecesoras. El mayor de los fines es la duración del proyecto.
2. **Hacia atrás.** Desde esa duración, cada actividad debe terminar antes de que tenga que empezar la más apurada de sus sucesoras. Eso da el fin más tardío.

Holgura = fin tardío − fin temprano. Donde da cero, estás en la ruta crítica.

### Estimar duraciones

Buehler, Griffin y Ross (1994) documentaron la **falacia de la planificación**: sus participantes predecían con optimismo cuándo terminarían tareas, razonando desde el plan; en uno de los estudios el sesgo desapareció cuando se les indicó conectar la predicción con experiencias pasadas. Así que antes de estimar pregunta cuánto tardó la última vez, o cuánto tardaron tres tesistas de tu programa. PERT, desarrollada para el programa Polaris, trata además las duraciones en términos probabilísticos (Malcolm et al., 1959).

### Riesgos: decidir antes

Imagina que es la semana 48 y **no entregaste**, y escribe por qué. Pensar un resultado futuro como si ya hubiera ocurrido se llama *retrospección prospectiva* (Mitchell, Russo y Pennington, 1989) y es la idea detrás del *premortem*. Con esa lista arma un registro corto:

| Riesgo | Señal temprana | Respuesta preparada | Se decide en |
|---|---|---|---|
| Ética pide cambios mayores | Sin respuesta en la semana 9 | Plan con datos secundarios | Semana 12 |
| Reclutamiento lento | Menos de 10 entrevistas | Abrir un centro ya autorizado | Semana 20 |
| Directora ausente en enero | Aviso de vacaciones | Entregar borrador en diciembre | Semana 28 |

La columna decisiva es la última: te obliga a elegir cuándo dejas de esperar.

### Qué recortar y cómo seguir

Si el final supera el plazo tienes cuatro palancas: **acortar** una actividad crítica con más recursos, **solapar** actividades que no necesitaban ir en serie, **reducir alcance** de forma declarada o **mover el plazo** pidiéndolo temprano. Recortar fuera de la ruta crítica no adelanta nada, y al recortar dentro la ruta puede cambiar. No son palancas recoger datos sin aprobación ética ni eliminar el control de calidad. Escribe la **escalera de recortes** en el mes 1, cuando todavía decides sin angustia.

Después, quince minutos cada viernes: actualiza duraciones, recalcula y mira si algún riesgo llegó a su fecha de decisión. Conserva la primera versión (la **línea base**) para medir el desvío, y avisa a tu dirección la misma semana en que cambie el final ([B33C07](../33-escribir-en-la-academia/B33C07-trabajar-con-quien-te-dirige.md)). La escritura tiene su plan por capítulos en [B33C06](../33-escribir-en-la-academia/B33C06-escribir-la-tesis.md); aquí solo entra como actividades de la red.

La IA puede proponer riesgos que olvidaste o cuestionar dependencias. No sabe cuánto tarda tu comité, y una ruta crítica que te dé un chat se verifica con el script o a mano.

## Ejemplo trabajado paso a paso

Retomemos a Daniela. Todas las actividades y duraciones son ficticias.

1. **Listar actividades y dependencias.** Diez actividades, de A a J. El piloto necesita la aprobación ética **y** el instrumento; el análisis necesita los datos **y** los scripts; la escritura final necesita el análisis **y** el capítulo de método.
2. **Predecir.** Antes de ejecutar, anota cuál crees que es la ruta crítica y cuánto dura.
3. **Ejecutar.** Guarda esto como `cronograma.py`. Solo usa la biblioteca estándar de Python 3.11; no hay nada que instalar.

   ```python
   # Tesis ficticia: actividad -> (duración en semanas, predecesoras)
   # Cada actividad aparece después de sus predecesoras.
   tareas = {
       "A protocolo":    (4,  []),
       "B ética":        (10, ["A protocolo"]),
       "C instrumento":  (5,  ["A protocolo"]),
       "D piloto":       (3,  ["B ética", "C instrumento"]),
       "E campo":        (8,  ["D piloto"]),
       "F scripts":      (6,  ["C instrumento"]),
       "G análisis":     (5,  ["E campo", "F scripts"]),
       "H método":       (4,  ["C instrumento"]),
       "I escritura":    (6,  ["G análisis", "H método"]),
       "J revisión":     (4,  ["I escritura"]),
   }
   PLAZO = 48


   def ruta(tareas):
       ini, fin = {}, {}
       for t, (d, previas) in tareas.items():  # pasada hacia adelante
           ini[t] = max((fin[p] for p in previas), default=0)
           fin[t] = ini[t] + d
       total = max(fin.values())
       tarde = {t: total for t in tareas}  # fin más tardío
       for t in reversed(list(tareas)):  # pasada hacia atrás
           for p in tareas[t][1]:
               tarde[p] = min(tarde[p], tarde[t] - tareas[t][0])
       return ini, fin, {t: tarde[t] - fin[t] for t in tareas}, total


   def con(**cambios):
       nuevas = dict(tareas)
       for clave, delta in cambios.items():
           t = next(n for n in tareas if n.startswith(clave + " "))
           d, previas = nuevas[t]
           nuevas[t] = (d + delta, previas)
       return nuevas


   ini, fin, holgura, total = ruta(tareas)
   print(f"{'actividad':<15}{'dura':>5}{'inicio':>8}{'fin':>5}{'holgura':>9}")
   for t, (d, _) in tareas.items():
       marca = "  crítica" if holgura[t] == 0 else ""
       print(f"{t:<15}{d:>5}{ini[t]:>8}{fin[t]:>5}{holgura[t]:>9}{marca}")
   print(f"duración: {total} semanas; colchón hasta el plazo: {PLAZO - total}")

   print()
   escenarios = {
       "ética se atrasa 6": con(B=6),
       "campo se atrasa 4": con(E=4),
       "scripts se atrasan 6": con(F=6),
       "ética 6 y campo 4": con(B=6, E=4),
       "lo mismo, recortando scripts 3": con(B=6, E=4, F=-3),
       "lo mismo, recortando análisis 2": con(B=6, E=4, G=-2),
   }
   for nombre, plan in escenarios.items():
       t = ruta(plan)[3]
       estado = "cabe" if t <= PLAZO else f"se pasa {t - PLAZO}"
       print(f"{nombre:<32}{t:>3}  {estado}")
   ```

4. **Leer la salida.** `uv run --no-project python cronograma.py` (o `python3 cronograma.py`) imprime:

   ```text
   actividad       dura  inicio  fin  holgura
   A protocolo        4       0    4        0  crítica
   B ética           10       4   14        0  crítica
   C instrumento      5       4    9        5
   D piloto           3      14   17        0  crítica
   E campo            8      17   25        0  crítica
   F scripts          6       9   15       10
   G análisis         5      25   30        0  crítica
   H método           4       9   13       17
   I escritura        6      30   36        0  crítica
   J revisión         4      36   40        0  crítica
   duración: 40 semanas; colchón hasta el plazo: 8

   ética se atrasa 6                46  cabe
   campo se atrasa 4                44  cabe
   scripts se atrasan 6             40  cabe
   ética 6 y campo 4                50  se pasa 2
   lo mismo, recortando scripts 3   50  se pasa 2
   lo mismo, recortando análisis 2  48  cabe
   ```

5. **Nombrar la ruta.** A → B → D → E → G → I → J: 40 semanas, con 8 de colchón.
6. **Leer las holguras.** El instrumento tiene 5 semanas, los scripts 10 y el método 17. Si el instrumento gasta sus 5, a los scripts ya no les quedan 10.
7. **Probar los riesgos de a uno.** Ética +6 da 46; campo +4 da 44. Cualquiera cabe. Los scripts +6 no cambian nada.
8. **Probarlos juntos.** Están en la misma ruta, así que se suman: 50 semanas, dos sobre el plazo.
9. **Comparar recortes.** Sacar tres semanas a los scripts deja el final en 50: ese era el esfuerzo de Daniela. Sacar dos al análisis lo deja en 48. Cabe, sin colchón.
10. **Decidir y comunicar.** Escribe a su directora: «El final calculado es la semana 50. Propongo sacar el objetivo 3, que ahorra dos semanas de análisis, o pedir hoy un mes de prórroga. Necesito decidirlo antes de la semana 26». Adjunta la tabla.

## Qué sostiene la evidencia y qué no

La aritmética es exacta **dadas** las actividades y duraciones que escribiste. El optimismo al predecir tiempos propios tiene respaldo experimental (Buehler et al., 1994). No está demostrado aquí que usar CPM haga terminar más tesis, y Mitchell, Russo y Pennington (1989) no ensayaron premortems en tesistas. El método básico ignora además que eres una sola persona: dos actividades «paralelas» pueden competir por la misma semana tuya.

## Ejercicios graduados

**Básico.** Proyecto ficticio: A, revisar literatura, 6 semanas, sin predecesoras; B, conseguir autorización del archivo, 9 semanas, sin predecesoras; C, digitalizar documentos, 4 semanas, después de B; D, escribir, 5 semanas, después de A y C. Calcula a mano duración, ruta crítica y holgura de A.

<details><summary>Solución</summary>

B termina en la 9 y C en la 13. A termina en la 6. D empieza en la 13 (la mayor entre 6 y 13) y termina en la 18. Duración: 18 semanas. Ruta crítica: B → C → D. A puede terminar hasta la 13, así que su holgura es 13 − 6 = 7 semanas.

</details>

**Intermedio.** En el proyecto anterior, un compañero propone contratar ayuda para hacer la revisión de literatura en 3 semanas en vez de 6, por $400.000 ficticios. Otro propone un segundo escáner para digitalizar en 2 semanas en vez de 4, por el mismo precio. ¿Qué compras?

<details><summary>Solución</summary>

El escáner. La revisión de literatura tiene 7 semanas de holgura: acortarla deja el final en 18. La digitalización es crítica: con 2 semanas, C termina en la 11 y el proyecto en la 16. Antes de pagar conviene comprobar que la ruta no cambie: A sigue terminando en la 6, así que no.

</details>

**Avanzado.** En el script, el instrumento se atrasa 8 semanas (`con(C=8)`). Predice la nueva duración y la nueva ruta crítica, compruébalo y explica por qué el final no se corre 8 semanas.

<details><summary>Solución</summary>

El proyecto pasa de 40 a 43 semanas. El instrumento tenía 5 de holgura: las primeras cinco semanas de atraso se absorben y solo las tres restantes mueven el final. La ruta crítica pasa a ser A → C → D → E → G → I → J, y ética, que era crítica, queda con 3 semanas de holgura. Moraleja: después de cada atraso grande se recalcula, porque lo que había que vigilar puede haber cambiado.

</details>

## Errores frecuentes

1. **Hacer un Gantt sin dependencias.** No permite saber qué pasa si algo se corre.
2. **Dejar fuera las esperas.** Ocupan calendario aunque no trabajes en ellas.
3. **Acelerar lo que tiene holgura.** Da sensación de avance y no mueve la fecha.
4. **No recalcular.** La ruta crítica de septiembre puede no ser la de marzo.

## Prueba de autonomía
Tomás, tesista ficticio, debe entregar en 30 semanas. Actividades: A protocolo, 3 semanas; B permiso de dos liceos, 7, después de A; C construir la encuesta, 6, después de A; D aplicar, 5, después de B y C; E limpiar y analizar, 6, después de D; F marco teórico, 10, después de A; G escribir y revisar, 7, después de E y F. Sin IA y sin el script: calcula duración, ruta crítica y holguras de C y F. Luego el permiso se atrasa 3 semanas: di qué ocurre, propón un recorte y nombra uno que no harías.

## Producto evaluable
Cronograma de tu tesis: tabla de actividades con dependencias y fuente de cada duración, ruta crítica y holguras calculadas, registro de cinco riesgos con fecha de decisión y escalera de recortes de tres peldaños.

## Verificación
- ¿El producto cumple el objetivo «construir un cronograma con dependencias, calcular ruta crítica y holguras y decidir qué recortar»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Pregunta a tres personas que terminaron su tesis en tu programa cuánto habían previsto y cuánto tardaron, y recalcula tu plan. En ruta avanzada, agrega al script tres duraciones por actividad y compara el plan probable con el pesimista.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Actividades | Vagas o sin esperas | Con producto y duración | Cada duración tiene una fuente |
| Dependencias | No hay, o todo en serie | Solo las necesarias | Justifica qué puede solaparse |
| Ruta y holguras | No calculadas | Correctas | Identifica márgenes compartidos y recalcula ante un cambio |
| Riesgos | «Imprevistos» | Causa, efecto y respuesta | Con señal temprana y fecha de decisión |
| Recortes | Improvisados | Actúan sobre la ruta crítica | Escalera previa que declara qué no se recorta |

## Fuentes de apoyo

- Kelley, J. E. y Walker, M. R. (1959). *Critical-path planning and scheduling*. En Papers presented at the Eastern Joint IRE-AIEE-ACM Computer Conference, 160-173. [https://doi.org/10.1145/1460299.1460318](https://doi.org/10.1145/1460299.1460318) — Uno de los textos de origen del método.
- Malcolm, D. G., Roseboom, J. H., Clark, C. E. y Fazar, W. (1959). *Application of a technique for research and development program evaluation*. Operations Research, 7(5). [https://doi.org/10.1287/opre.7.5.646](https://doi.org/10.1287/opre.7.5.646) — Presentación de PERT, con estimaciones de tiempo probabilísticas.
- Buehler, R., Griffin, D. y Ross, M. (1994). *Exploring the "planning fallacy": why people underestimate their task completion times*. Journal of Personality and Social Psychology, 67(3). [https://doi.org/10.1037/0022-3514.67.3.366](https://doi.org/10.1037/0022-3514.67.3.366) — Por qué tu primera estimación es optimista.
- Mitchell, D. J., Russo, J. E. y Pennington, N. (1989). *Back to the future: temporal perspective in the explanation of events*. Journal of Behavioral Decision Making, 2(1). [https://doi.org/10.1002/bdm.3960020103](https://doi.org/10.1002/bdm.3960020103) — Retrospección prospectiva, la idea detrás del premortem.

## Para seguir

- [B38C05 — El presupuesto de un proyecto](B38C05-presupuesto-de-un-proyecto.md): cada recorte de plazo o de alcance cambia también el dinero.
- [B33C06 — Escribir la tesis](../33-escribir-en-la-academia/B33C06-escribir-la-tesis.md): el plan por dentro del tramo de escritura.
- [B19C02 — Recursos, tiempo y costo de investigación](../19-investigacion-cientifica-independiente/B19C02-recursos-tiempo-y-costo-de-investigacion.md): cómo estimar horas y reprocesos.
- [Solución orientativa de esta clase](../../solutions/B38C06.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B38C05 · El presupuesto de un proyecto](B38C05-presupuesto-de-un-proyecto.md) | [Bloque 38](README.md) · [Índice](../INDEX.md) | [B39C01 · Investigación histórica y de archivo →](../39-metodos-de-otras-disciplinas/B39C01-investigacion-historica-y-de-archivo.md) |
<!-- /nav -->
