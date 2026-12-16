<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B26C04 · Prácticas cuestionables de investigación](../26-metaciencia-y-transformacion-del-sistema-academico/B26C04-practicas-cuestionables-de-investigacion.md) | [Bloque 27](README.md) · [Índice](../INDEX.md) | [B27C02 · Laboratorio de citas y fuentes verificables →](B27C02-laboratorio-de-citas-y-fuentes-verificables.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B27C01 — Protocolo, datos y análisis reproducible

Bloque: Laboratorio autónomo de producción científica. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Ejecutar una investigación computacional trazable. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Preregistro: plan fechado previo a observar resultados; semilla: parámetro de aleatoriedad; manifiesto: registro de archivos y hashes que identifica una versión.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

El laboratorio incluye un experimento demostrativo con datos sintéticos y un análisis descriptivo determinista; los resultados no se generalizan a estudiantes reales.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Cadena de trazabilidad desde el protocolo hasta la afirmación del manuscrito, con la pérdida típica en cada paso](../../assets/diagramas/clases/B27C01.svg)

## Caso de apertura

Es viernes y debes enviarle a una coautora el análisis de un piloto sobre tres modalidades de estudio (los datos son sintéticos: son los de `datasets/synthetic_learning.csv`). Tienes una tabla en la que la modalidad socrática muestra la mayor ganancia autónoma. Ella te responde: «Antes de escribir nada, quiero poder obtener esa tabla yo». Revisas y descubres que la calculaste en una sesión interactiva, que no recuerdas si excluiste a alguien y que «ganancia» podría ser la diferencia contra el pretest o contra el grupo sin IA.

La decisión difícil es qué haces con la tabla. Puedes enviarla con una explicación de memoria, que será plausible y quizá falsa; o puedes descartarla, escribir primero qué significa cada columna, rehacer el cálculo con un comando y aceptar que la cifra nueva pueda no coincidir. La segunda opción cuesta una tarde y es la única que produce algo que otra persona puede auditar. Esta clase la convierte en procedimiento.

## Conceptos clave en detalle

**Protocolo.** *Definición:* descripción previa de pregunta, datos, variables, análisis y regla de interpretación. *Definición operacional:* otra persona puede decidir, leyéndolo, si un análisis dado lo cumple o se desvía. *Contraejemplo:* «se compararán los grupos con métodos adecuados» no excluye ningún análisis, así que no protege de nada.

**Diccionario de datos.** *Definición:* documento que fija el significado de cada columna. *Definición operacional:* por variable constan nombre, tipo, unidad, rango válido, codificación de faltantes y forma de obtención. *Contraejemplo:* una columna `hours` sin decir si incluye el tiempo de la prueba es interpretable de dos maneras, y ambas dan cifras distintas.

**Semilla.** *Definición:* valor que inicializa un generador pseudoaleatorio. *Definición operacional:* con la misma semilla, el mismo código y el mismo entorno, los pasos aleatorios producen la misma secuencia. *Contraejemplo:* fijar la semilla no hace correcto un muestreo sesgado, y no garantiza igualdad entre versiones distintas de una biblioteca.

**Manifiesto.** *Definición:* inventario de archivos con la huella criptográfica de su contenido. *Definición operacional:* en este repositorio, `manifest.json` asocia cada ruta relativa con su SHA-256, y `paper-verify` informa de archivos añadidos, eliminados o cambiados. *Contraejemplo:* unos datos inventados tienen un SHA-256 tan válido como unos reales.

**Desviación del protocolo.** *Definición:* diferencia entre lo planificado y lo ejecutado. *Definición operacional:* entrada fechada con qué cambió, por qué, si se conocían ya los resultados y qué conclusiones afecta. *Contraejemplo:* editar el protocolo para que coincida con lo hecho no registra una desviación: la borra.

## Desarrollo

### La cadena que debe poder recorrerse

Una cifra en un manuscrito es trazable cuando puedes caminar hacia atrás desde ella hasta su origen sin preguntar a nadie.

```mermaid
flowchart LR
    A[Protocolo fechado] --> B[Datos crudos + diccionario]
    B --> C[Comando de análisis]
    C --> D[Salida guardada]
    D --> E[Tabla del manuscrito]
    E --> F[Afirmación en el texto]
    F -. auditoría .-> A
```

Cada flecha es un lugar donde se pierde información. Entre B y C se pierden exclusiones no escritas; entre D y E se cuelan errores de copia; entre E y F una diferencia descriptiva se convierte en efecto causal por obra de un verbo. El expediente que crea `paper-init` te da los contenedores (protocolo, manuscrito, declaración de IA, registro de afirmaciones, lista de comprobación), pero no rellena ninguno.

### Qué calcula exactamente `report`

Antes de citar la salida de una herramienta, lee qué hace. El comando `report` agrupa por `mode` y calcula medias de las columnas y de tres diferencias por participante, definidas en `src/advanced_learning/cli.py`:

| Campo | Definición en el código | Unidad | Lectura |
|---|---|---|---|
| `gap` | `assisted - autonomous` | puntos | Cuánto mejor se rinde con ayuda que sin ella |
| `gain` | `autonomous - pre` | puntos | Cambio entre pretest y prueba autónoma |
| `loss` | `autonomous - retention30` | puntos | Caída entre prueba autónoma y medición a 30 días |
| `sd_autonomous` | desviación típica muestral | puntos | Dispersión; vacía si hay un solo caso |

El signo de `loss` merece atención: un valor positivo es una caída. Un lector que suponga `retention30 - autonomous` escribirá la conclusión al revés. Para eso sirve el diccionario.

### Faltantes, unidades y diseño

Tres revisiones manuales cazan buena parte de los problemas. **Faltantes:** ¿cómo están codificados y qué hace el código con ellos? En `report`, un campo numérico vacío no se imputa: la conversión falla y el comando termina con error, lo cual es preferible a un promedio silencioso. **Unidades:** las puntuaciones se validan en el intervalo 0 a 100 y las horas deben ser positivas; que un valor esté en rango no prueba que esté en la unidad correcta. **Diseño:** ¿cómo llegó cada participante a su modalidad? Ningún comando puede responder esto, y es lo que decide si la palabra «efecto» está permitida.

### Congelar y versionar

El orden importa: terminar, ejecutar, revisar y solo entonces generar el manifiesto. `paper-manifest` se niega a sobrescribir un `manifest.json` existente. Es una decisión de diseño: si el expediente cambia legítimamente, se crea una versión nueva y se conserva la anterior. Un manifiesto regenerado en silencio después de editar los datos certificaría la versión editada y borraría la pista del cambio. Sandve et al. (2013) reúnen reglas complementarias para trabajo computacional, entre ellas evitar pasos manuales y registrar cómo se produjo cada resultado.

## Ejemplo trabajado paso a paso

Todo lo que sigue usa el dataset **sintético** del repositorio y se ejecuta desde su raíz.

1. Escribe la predicción de protocolo antes de ejecutar: «Calcularé por modalidad la media de `autonomous - pre`. Con tres filas por grupo, no haré ninguna afirmación inferencial».
2. Crea el expediente: `python run.py paper-init "Piloto sintético" --out work/piloto`.
3. Copia los datos: `cp datasets/synthetic_learning.csv work/piloto/`.
4. Ejecuta y guarda: `python run.py report work/piloto/synthetic_learning.csv > work/piloto/report.json`.
5. Lee la salida. Para `ia_socratica` informa `gain` 36.33; para `sin_ia`, 36.0; para `ia_directa`, 23.67.
6. Reproduce una métrica a mano. Las filas socráticas tienen `autonomous` 81, 86 y 79, y `pre` 44, 51 y 42. Las diferencias son 37, 35 y 37; suman 109; la media es 109/3 = 36,33.
7. Comprueba otra con signo: `loss` socrático. Autónomo menos retención: 81-78 = 3, 86-83 = 3, 79-75 = 4; media 10/3 = 3,33. Es una caída de 3,33 puntos.
8. Interpreta dentro de los límites: la diferencia de ganancia entre socrática y sin IA es de 0,33 puntos, con tres casos inventados por grupo. «La modalidad socrática produce mayor ganancia» sería una frase insostenible.
9. Fíjate en lo que la primera tabla del viernes ocultaba: `hours` medias de 9.33 frente a 12.0. Si la pregunta era sobre ganancia por hora, era otra pregunta, y debía estar en el protocolo.
10. Congela: `python run.py paper-manifest work/piloto` y después `python run.py paper-verify work/piloto`, que debe responder `"verified": true`.
11. Prueba el control: copia la carpeta, cambia un dígito del CSV en la copia y ejecuta `paper-verify` sobre la copia. Debe listar el archivo en `changed`.

## Qué sostiene la evidencia y qué no

**Sostiene** que el cálculo descrito es determinista sobre ese archivo y que cualquiera puede reobtener las medias. **Sostiene** que un manifiesto SHA-256 detecta, a efectos prácticos, modificaciones accidentales del contenido registrado.

**No sostiene** nada sobre estudiantes reales: los datos fueron inventados. **No sostiene** la fecha en que se escribió el protocolo ni quién lo escribió; un manifiesto local no es un sello de tiempo de un tercero, y quien controla la carpeta puede rehacerlo en otra copia. **No sostiene** que el análisis sea el adecuado: la reproducibilidad es compatible con un diseño pésimo.

**Queda a juicio** cuánto detalle de entorno registrar. Para medias con biblioteca estándar basta la versión de Python y el comando; para un modelo entrenado, probablemente no.

## Ejercicio guiado

Crea expediente con paper-init, completa protocolo, copia datos sintéticos autorizados y ejecuta report. Registra datos, comando, versión y resultado.

## Laboratorio aplicado

Reproduce una métrica a mano y revisa unidades, faltantes y condiciones del diseño. Genera el manifiesto con `paper-manifest` antes de editar; después de la edición, ejecuta `paper-verify` para ver qué cambió (`paper-manifest` se niega a sobrescribir un manifiesto existente).

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Un manifiesto prueba que datos son reales?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B27C01.md).

## Producto de evaluación

Expediente local con manifest y resultados.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Con `datasets/synthetic_learning.csv`, calcula a mano la media de `gap` para `ia_directa` y escribe una frase interpretativa que no use lenguaje causal. Comprueba después con `report`.

<details><summary>Solución</summary>

Las filas S04, S05 y S06 tienen `assisted` 95, 94 y 91, y `autonomous` 70, 73 y 66. Las diferencias son 25, 21 y 25; suman 71; la media es 23,67, igual que la salida. Frase aceptable: «En este archivo sintético, las tres filas etiquetadas `ia_directa` puntúan en promedio 23,67 puntos más con asistencia que en la prueba autónoma». Frase no aceptable: «La IA directa genera dependencia».

</details>

### Ejercicio 2 (intermedio)

Escribe tres entradas de diccionario de datos (`mode`, `hours`, `retention30`) y marca qué información no puedes completar leyendo solo el CSV y el código.

<details><summary>Solución</summary>

`mode`: categórica; valores admitidos por el código `sin_ia`, `ia_directa`, `ia_socratica`; desconocido cómo se asignó. `hours`: numérica, positiva y finita según la validación; desconocido qué actividades incluye y cómo se midió. `retention30`: numérica entre 0 y 100; el nombre sugiere una medición a 30 días, pero no constan el instrumento, si fue la misma prueba ni quién la corrigió. La parte valiosa del ejercicio son los tres «desconocido»: en un estudio real habría que resolverlos antes de analizar.

</details>

### Ejercicio 3 (avanzado)

Después de ver los resultados decides excluir a S06 por tener el pretest bajo. Calcula cómo cambia la media de `gain` en `ia_directa` y redacta la entrada de desviación.

<details><summary>Solución</summary>

Ganancias originales: 70-48 = 22, 73-49 = 24, 66-41 = 25; media 23,67. Sin S06 quedan 22 y 24; media 23,0. Entrada: «Desviación 1. Se excluye S06 por pretest de 41. Criterio no previsto en el protocolo y decidido después de conocer los resultados. La media de `gain` en `ia_directa` pasa de 23,67 (n=3) a 23,0 (n=2). Se mantiene como análisis principal el original y se informa este como sensibilidad». Nota además que S03 tiene un pretest de 40, menor aún: un criterio «por pretest bajo» aplicado solo a S06 sería selectivo.

</details>

## Errores frecuentes

1. **Generar el manifiesto antes de terminar.** Obliga a rehacerlo y normaliza la idea de que un manifiesto se regenera cuando molesta.
2. **Copiar cifras de la terminal al manuscrito a mano.** Es el punto donde aparecen dígitos transpuestos; guarda la salida y coteja contra ella.
3. **Citar un campo sin leer su definición.** Nombres como `loss` o `gap` admiten el signo contrario.
4. **Creer que la semilla resuelve la reproducibilidad.** Sin datos, código y entorno, la semilla no sirve de nada.
5. **Reescribir el protocolo tras ver los datos.** Convierte un análisis exploratorio en uno aparentemente confirmatorio.
6. **Omitir que los datos son sintéticos.** Fuera del expediente, una tabla sin ese rótulo parece un resultado empírico.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Protocolo | Posterior o genérico | Variables y análisis fijados antes | Incluye qué resultado impediría la conclusión |
| Datos | Columnas sin definir | Diccionario con unidades y rangos | Marca explícitamente lo desconocido |
| Ejecución | Cifras sin comando | Comando y salida guardados | Un tercero lo reejecuta siguiendo solo el README |
| Comprobación | Confía en la herramienta | Reproduce una métrica a mano | Verifica además signos y un caso límite |
| Versionado | Sin manifiesto | Manifiesto que verifica | Desviaciones fechadas y versiones anteriores conservadas |

## Fuentes de apoyo

- Sandve, G. K., Nekrutenko, A., Taylor, J. y Hovig, E. (2013). *Ten Simple Rules for Reproducible Computational Research*. PLoS Computational Biology. [doi:10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285) — Sostiene la cadena de trazabilidad; leer las reglas sobre pasos manuales y registro de resultados.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C. y Mellor, D. T. (2018). *The preregistration revolution*. PNAS. [doi:10.1073/pnas.1708274114](https://doi.org/10.1073/pnas.1708274114) — Sostiene el papel del protocolo previo; leer la distinción entre predicción y posdicción.

## Para seguir

- [B27C02 — Laboratorio de citas y fuentes verificables](B27C02-laboratorio-de-citas-y-fuentes-verificables.md): la misma trazabilidad, aplicada a las afirmaciones.
- [B27C03 — Empaquetado y depósito preparado](B27C03-empaquetado-y-deposito-preparado.md): qué acompaña a este expediente antes de salir de tu equipo.
- [B26C01 — Estudio de la ciencia y reproducibilidad](../26-metaciencia-y-transformacion-del-sistema-academico/B26C01-estudio-de-la-ciencia-y-reproducibilidad.md): el problema general que este procedimiento atiende en parte.

## Lecturas y fuentes de partida

- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.
- [Zenodo, Digital Object Identifier](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B26C04 · Prácticas cuestionables de investigación](../26-metaciencia-y-transformacion-del-sistema-academico/B26C04-practicas-cuestionables-de-investigacion.md) | [Bloque 27](README.md) · [Índice](../INDEX.md) | [B27C02 · Laboratorio de citas y fuentes verificables →](B27C02-laboratorio-de-citas-y-fuentes-verificables.md) |
<!-- /nav -->
