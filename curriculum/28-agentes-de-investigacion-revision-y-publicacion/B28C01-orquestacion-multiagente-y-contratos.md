<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B27C05 · Replicar un paper ajeno](../27-laboratorio-autonomo-de-produccion-cientifica/B27C05-replicar-un-paper-ajeno.md) | [Bloque 28](README.md) · [Índice](../INDEX.md) | [B28C02 · Agentes revisores y adversariales →](B28C02-agentes-revisores-y-adversariales.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B28C01 — Orquestación multiagente y contratos

Bloque: Agentes de investigación, revisión y publicación. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Dividir un proceso de investigación sin delegar responsabilidad. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Agente: perfil o sistema que ejecuta una función; contrato: entrada, salida, permisos y criterios; humano en el bucle: aprobación antes de cambios de riesgo.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Investigador define pregunta, bibliotecario registra fuentes, metodólogo diseña, estadístico critica, verificador revisa, editor prepara salida. La CLI prepara expedientes manuales.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Probabilidad de que seis revisores pasen por alto un error según la fracción de fallo que comparten](../../assets/diagramas/clases/B28C01.svg)

## Caso de apertura

Montaste una cadena de seis agentes para preparar una revisión de literatura: uno busca, otro resume, otro critica el método, otro revisa la estadística, otro verifica citas y el último redacta (escenario ficticio). El informe final llega impecable y con una nota: «aprobado por cinco revisores». Al abrir una referencia central descubres que no existe. Reconstruyes la historia: la inventó el primer agente, el segundo la resumió a partir del título, el crítico evaluó ese resumen y el verificador confirmó que la cita aparecía en el documento de entrada.

Tu tutora quiere el informe el lunes. Puedes eliminar esa referencia y entregar, pero entonces no sabes cuántas más siguieron el mismo camino. Puedes añadir un séptimo agente, que leería los mismos materiales que los otros seis. O puedes rediseñar el punto en que cada salida se acepta, de modo que ciertas cosas solo pasen con evidencia externa. Esta clase trata de esa tercera opción: qué se escribe en el contrato de cada paso y qué responsabilidad no se puede repartir.

## Conceptos clave en detalle

**Agente.** *Definición:* función delegada a un sistema o perfil, con instrucciones y un conjunto de acciones posibles. *Definición operacional:* se puede enumerar qué recibe, qué puede leer, qué puede escribir y qué produce. *Contraejemplo:* los perfiles de `agents/` en este repositorio son textos para uso manual; mientras nadie los ejecute con herramientas, no actúan sobre nada.

**Contrato de paso.** *Definición:* acuerdo verificable sobre entrada, salida, permisos y criterio de aceptación de una etapa. *Definición operacional:* dada una salida, una persona puede decir «se acepta» o «se rechaza» aplicando el criterio escrito. *Contraejemplo:* «produce un resumen de alta calidad» no permite rechazar nada.

**Orquestación.** *Definición:* reglas que deciden qué paso corre, con qué insumos y qué ocurre si falla. *Definición operacional:* existe un estado por paso y transiciones explícitas, incluida la de detenerse. *Contraejemplo:* pegar la salida de un chat en otro sin registrar nada es una secuencia, pero nadie puede reconstruirla después.

**Errores correlacionados.** *Definición:* fallos que tienden a ocurrir a la vez en varios revisores porque comparten modelo, insumos o instrucciones. *Definición operacional:* la probabilidad de que dos revisores fallen juntos es mayor que el producto de sus probabilidades individuales. *Contraejemplo:* un comprobador de DOI contra un registro bibliográfico y un lector humano del método pueden fallar por razones en gran medida distintas.

**Humano en el bucle.** *Definición:* persona con autoridad y medios para detener o modificar el proceso en un punto definido. *Definición operacional:* conoce el criterio, ve la evidencia, dispone de tiempo y su negativa cambia lo que ocurre. *Contraejemplo:* alguien que pulsa «aprobar» sobre cuarenta salidas en cinco minutos está en el bucle solo nominalmente.

**Responsabilidad no delegable.** *Definición:* obligación de responder por el resultado, que permanece en personas. *Definición operacional:* para cada afirmación publicada hay un nombre humano que puede explicar por qué se sostiene. *Contraejemplo:* «lo verificó el agente verificador» no identifica a nadie que pueda responder.

## Desarrollo

### Anatomía de un contrato

Un contrato útil cabe en seis campos. Este es el del paso bibliográfico del caso:

| Campo | Contenido |
|---|---|
| Entrada | Pregunta, criterios de inclusión, periodo, idiomas |
| Salida | Tabla con título, autores, año, identificador, URL consultada y fecha |
| Permisos | Leer índices públicos autorizados; escribir solo en `fuentes/` |
| Criterio de aceptación | Cada fila con identificador que resuelve y título coincidente |
| Condición de parada | Si una fila no puede comprobarse, pasa a `pending` y no alimenta al paso siguiente |
| Responsable | Nombre de la persona que acepta la salida |

El campo que más suele faltar es la condición de parada. Sin ella, el sistema tiene incentivo a completar: ante un hueco, produce algo con forma de respuesta.

### Cómo se propaga un error

En una cadena, cada paso tiende a tratar la salida anterior como dato. Una referencia fabricada en el paso 1 adquiere en el paso 3 el aspecto de un hecho revisado. Por eso las comprobaciones contra el mundo exterior deben estar lo antes posible, y los pasos posteriores deben recibir también el estado de verificación, no solo el texto.

```mermaid
flowchart TD
    A[Pregunta humana] --> B[Buscar fuentes]
    B --> C{¿Identificador comprobado fuera del modelo?}
    C -->|No| P[pending: se detiene]
    C -->|Sí| D[Resumir con localizadores]
    D --> E[Crítica de método y estadística]
    E --> F{¿Hallazgo bloqueante?}
    F -->|Sí| P
    F -->|No| G[Borrador]
    G --> H[Aceptación humana con nombre]
    P --> A
```

### Qué hace el `workflow` de este repositorio

El comando `python run.py workflow "tu pregunta" --out carpeta` crea ocho archivos numerados, uno por rol (`tutor`, `mentor`, `bibliographer`, `critic`, `specialist`, `experimenter`, `verifier`, `committee`), y un `status.json` con todos en `pending` y `"mode": "manual"`. No invoca modelos ni redes. Es, deliberadamente, orquestación con una persona como motor: tú llevas cada prompt, revisas cada entrega y decides si avanza. Los roles del ejemplo razonado (estadístico, editor) corresponden a perfiles adicionales de `agents/` que se aplican a mano; no forman parte de esos ocho. La carpeta de salida debe ser nueva: el comando no reutiliza una existente.

### Independencia: cuánto vale añadir revisores

Considera revisores que pasan por alto un error con probabilidad `p`. Si fallan de forma independiente, la probabilidad de que `n` revisores lo dejen pasar es `p` elevado a `n` y cae muy deprisa. Si parte del fallo es común (el error es invisible para ese modelo o no está en el material que todos reciben), esa parte no se reduce añadiendo copias. La consecuencia de diseño es buscar diversidad de evidencia antes que número de revisores: un registro externo, una reejecución del cálculo, una persona con la fuente abierta. Kleinberg y Raghavan (2021) estudian formalmente una preocupación relacionada: qué se pierde cuando muchos decisores dependen de un mismo algoritmo.

### Límites de la división en roles

Dividir ayuda a acotar permisos y a localizar dónde falló algo. También añade costos: más texto que revisar, pérdida de contexto en cada traspaso y una apariencia de proceso que puede rebajar la vigilancia. Para una tarea de una hora, un solo asistente y una lista de comprobación suelen ser mejores que seis agentes. Justifica cada paso por el error que detecta; si no puedes nombrar ese error, elimina el paso.

## Ejemplo trabajado paso a paso

Modelo **sintético** de seis revisores. Los parámetros son inventados para ver la forma del resultado.

1. Supón que cada revisor pasa por alto una cita fabricada con probabilidad `p = 0,30`.
2. Caso independiente: los seis la pasan por alto con probabilidad 0,30⁶ = 0,000729, alrededor de 0,07 %.
3. Introduce un fallo común. Sea `c` la fracción del 30 % que afecta a todos a la vez, y ajusta el fallo propio para que cada revisor, por separado, siga fallando el 30 % de las veces.
4. Ejecuta:

```python
def escapa(n, p=0.30, compartido=0.0):
    """Probabilidad de que n revisores pasen por alto el mismo error.
    p: fallo de cada revisor; compartido: fracción de ese fallo que es común a todos."""
    comun = p * compartido
    propio = (p - comun) / (1 - comun)
    return comun + (1 - comun) * propio ** n

for c in (0.0, 0.5, 0.9, 1.0):
    print(f"compartido {c:.1f}: 1 revisor {escapa(1, compartido=c):.4f}   6 revisores {escapa(6, compartido=c):.4f}")
```

5. La salida para seis revisores es 0,0007 con `c = 0`; 0,1500 con `c = 0,5`; 0,2700 con `c = 0,9`; y 0,3000 con `c = 1`.
6. Lee la tercera: con 90 % de fallo compartido, pasar de uno a seis revisores solo baja el escape de 30 % a 27 %. Has sextuplicado el trabajo por tres puntos.
7. Compara con otra intervención: un comprobador de identificadores contra un registro externo, colocado antes del resumen. No mejora a ningún revisor; elimina una causa común para esa clase de error.
8. Redacta el contrato resultante: ninguna fila pasa a resumen sin identificador comprobado; lo no comprobable queda `pending`.
9. Anota el límite: una cita real que no sostiene la frase atraviesa ese control. Para ella hace falta otro criterio, con localizador y lectura.

## Qué sostiene la evidencia y qué no

**Sostiene**, como resultado de probabilidad elemental, que agregar revisores con fallos correlacionados reduce el error mucho menos que agregar revisores independientes. **Sostiene** que existe análisis formal de los riesgos de que muchos decisores compartan un mismo algoritmo (Kleinberg y Raghavan, 2021).

**No sostiene** ningún valor concreto de `c` para los agentes que tú uses: los parámetros del ejemplo son inventados y habría que estimarlos con errores conocidos. **No sostiene** que usar modelos de proveedores distintos garantice independencia; pueden compartir datos de entrenamiento y, sobre todo, reciben el mismo material.

**Queda abierto** cuándo la orquestación multiagente mejora la calidad de una investigación frente a un solo asistente bien supervisado. Depende de la tarea, y la comparación honesta incluye el tiempo humano de revisión.

## Ejercicio guiado

Ejecuta workflow y completa los perfiles existentes; utiliza los nuevos perfiles de publicación para contrastar requerimientos.

## Laboratorio aplicado

Simula una salida con fuente inexistente, exige verificación, marca pendiente y prohíbe publicación hasta resolver.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Seis agentes con el mismo modelo son seis revisores independientes?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B28C01.md).

## Producto de evaluación

Flujo con entradas, salidas y aprobaciones.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Convierte esta instrucción en un contrato de seis campos: «Agente estadístico, revisa que los números del artículo estén bien».

<details><summary>Solución</summary>

Entrada: manuscrito, datos y comando de análisis. Salida: tabla con cifra, ubicación en el manuscrito, valor recalculado y estado. Permisos: leer el expediente y ejecutar el comando en una copia; sin escritura sobre manuscrito ni datos. Aceptación: toda cifra de tablas y resumen aparece en la tabla y coincide dentro de la tolerancia de redondeo declarada. Parada: si faltan datos o el comando falla, devuelve `pending` con el error, sin estimar. Responsable: una persona con nombre. Lo esencial es que «estén bien» se volvió una comparación que puede fallar.

</details>

### Ejercicio 2 (intermedio)

Con la función del ejemplo, `p = 0,30` y `compartido = 0,5`, explica por qué ni siquiera cien revisores bajarían el escape por debajo del 15 %. ¿Qué tendría que cambiar?

<details><summary>Solución</summary>

El componente común es 0,30 × 0,5 = 0,15: en el 15 % de los casos el error es invisible para todos a la vez. La fórmula es `0,15 + 0,85 · propio^n`, y el segundo término tiende a cero al crecer `n`, pero el primero no depende de `n`. Para bajar de 15 % hay que reducir el fallo compartido: otro tipo de evidencia, otro insumo u otro método de comprobación. Añadir copias no actúa sobre ese término.

</details>

### Ejercicio 3 (avanzado)

Diseña la orquestación mínima para responder «¿qué dice la normativa de mi universidad sobre uso de IA en tesis?». Decide cuántos agentes usar, dónde está la parada y quién firma. Justifica qué pasos eliminaste.

<details><summary>Solución</summary>

Una respuesta defendible usa un solo asistente o ninguno. Pasos: una persona localiza el documento oficial vigente y guarda enlace y fecha; el asistente extrae los apartados pertinentes con localizador; la persona coteja cada extracto contra el original; si hay ambigüedad, se consulta por escrito a la unidad competente. Parada: si no se encuentra documento oficial, la salida es «no localizado», sin inferir la norma a partir de otras universidades. Firma quien va a actuar sobre la respuesta. Se eliminan crítico, estadístico y editor porque no hay ningún error que detecten en esta tarea.

</details>

## Errores frecuentes

1. **Contar agentes como revisores independientes.** Comparten modelo o material, y por tanto parte de sus errores.
2. **Poner la verificación al final.** Para entonces el error ya fue resumido, criticado y redactado, y es más difícil de reconocer.
3. **Escribir contratos sin condición de parada.** El sistema rellena los huecos en lugar de declararlos.
4. **Pasar texto sin su estado.** Si el paso siguiente no sabe qué estaba `pending`, lo tratará como comprobado.
5. **Llamar supervisión a aprobar en lote.** Sin tiempo y sin evidencia a la vista, la persona no puede decir que no con fundamento.
6. **Atribuir la decisión al agente.** «El comité lo aprobó» es falso cuando `committee` es un archivo de prompt.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Contratos | Roles con nombre y sin criterio | Entrada, salida, permisos y aceptación | Condición de parada probada con un caso que falla |
| Orden | Verificación al final | Comprobación externa temprana | El estado de verificación viaja con cada salida |
| Independencia | Se asume por número | Identifica causas comunes | Introduce evidencia de otro tipo para cada causa |
| Supervisión | Aprobación nominal | Puntos humanos definidos | Carga de revisión estimada y factible |
| Economía | Más agentes es mejor | Cada paso justificado | Compara con la alternativa de un solo asistente |

## Fuentes de apoyo

- Kleinberg, J. y Raghavan, M. (2021). *Algorithmic monoculture and social welfare*. PNAS. [doi:10.1073/pnas.2018340118](https://doi.org/10.1073/pnas.2018340118) — Sostiene la preocupación por decisores que comparten algoritmo; leer el planteamiento del modelo.
- Wang, L. et al. (2024). *A survey on large language model based autonomous agents*. Frontiers of Computer Science. [doi:10.1007/s11704-024-40231-1](https://doi.org/10.1007/s11704-024-40231-1) — Panorama de arquitecturas de agentes; leer construcción de agentes y evaluación.

## Para seguir

- [B28C02 — Agentes revisores y adversariales](B28C02-agentes-revisores-y-adversariales.md): qué se le pide al paso de crítica y cómo se prioriza lo que encuentra.
- [B28C03 — Seguridad y publicación supervisada](B28C03-seguridad-y-publicacion-supervisada.md): la columna de permisos, desarrollada.
- [B27C02 — Laboratorio de citas y fuentes verificables](../27-laboratorio-autonomo-de-produccion-cientifica/B27C02-laboratorio-de-citas-y-fuentes-verificables.md): el registro que materializa el estado `pending`.

## Lecturas y fuentes de partida

- [UNESCO, Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research). Consulta la sección aplicable y registra su vigencia.
- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B27C05 · Replicar un paper ajeno](../27-laboratorio-autonomo-de-produccion-cientifica/B27C05-replicar-un-paper-ajeno.md) | [Bloque 28](README.md) · [Índice](../INDEX.md) | [B28C02 · Agentes revisores y adversariales →](B28C02-agentes-revisores-y-adversariales.md) |
<!-- /nav -->
