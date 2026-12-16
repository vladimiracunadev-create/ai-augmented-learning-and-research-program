<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B26C01 · Estudio de la ciencia y reproducibilidad](B26C01-estudio-de-la-ciencia-y-reproducibilidad.md) | [Bloque 26](README.md) · [Índice](../INDEX.md) | [B26C03 · Escenarios de evolución del doctorado →](B26C03-escenarios-de-evolucion-del-doctorado.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B26C02 — Disrupción, acceso y nuevas barreras

Bloque: Metaciencia y transformación del sistema académico. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Analizar qué tiempos reduce la IA y cuáles permanecen. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Costo de información: recurso para obtener y procesar datos; barrera de confianza: verificación de evidencia y autoría; costo de cómputo no equivale a calidad.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Los modelos aceleran traducción y código. Los experimentos prolongados, permisos, revisión externa y aprendizaje autónomo pueden seguir requiriendo tiempo.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Horas de un proyecto ficticio antes y después de usar IA, por etapa: de 400 a 260 horas, con auditoría como trabajo nuevo](../../assets/diagramas/clases/B26C02.svg)

## Caso de apertura

Una estudiante sin afiliación universitaria quiere estudiar si las actas de su municipio registran menos participación ciudadana desde que las sesiones son híbridas (caso ficticio). Calcula que, con un asistente de IA, puede tener el código de extracción en una tarde en lugar de tres semanas, y concluye que el proyecto entero pasará de seis meses a uno. Su tutor le pide que antes de prometer esa fecha haga una lista de todo lo que tiene que ocurrir para que exista una conclusión defendible.

La lista resulta incómoda: solicitar las actas que no están en línea, esperar la respuesta administrativa, comprobar si puede tratar los nombres de vecinos que aparecen en ellas, codificar a mano una muestra para saber si el extractor acierta, conseguir que alguien ajeno revise el diseño. Ahora tiene que decidir qué recortar. Puede suprimir la validación manual y llegar antes con un resultado que no sabrá defender, reducir el alcance a los años ya digitalizados y aceptar un sesgo de disponibilidad, o mantener el diseño y decir que tardará cinco meses. Esta clase trata de tomar esa decisión con un mapa explícito de qué se acorta y qué no.

## Conceptos clave en detalle

**Ruta crítica.** *Definición:* secuencia de tareas dependientes que fija la duración mínima del proyecto. *Definición operacional:* se dibujan tareas, duraciones y dependencias; la ruta crítica es la cadena más larga hasta el producto final. *Contraejemplo:* acelerar diez veces una tarea que se hace mientras se espera un permiso de dos meses no adelanta la entrega.

**Costo de información.** *Definición:* recursos necesarios para localizar, obtener y procesar lo que hace falta saber. *Definición operacional:* horas, dinero y esperas imputables a conseguir cada insumo, registradas por separado. *Contraejemplo:* que un resumen automático cueste segundos no significa que la información costara segundos, si después hay que abrir cada fuente para comprobarlo.

**Barrera de verificación.** *Definición:* esfuerzo requerido para que una afirmación merezca confianza de un tercero. *Definición operacional:* tiempo y competencia necesarios para detectar, con probabilidad aceptable, los errores que invalidarían la conclusión. *Contraejemplo:* un corrector ortográfico reduce errores de superficie y deja intacta esta barrera.

**Barrera institucional.** *Definición:* condición que depende de la decisión de otra persona u organización. *Definición operacional:* existe un actor identificable que puede decir que no, con un procedimiento y un plazo. *Contraejemplo:* no saber programar es una barrera de conocimiento; no tener acceso a un archivo restringido es institucional, y ningún modelo la levanta.

**Desplazamiento del cuello de botella.** *Definición:* al abaratar una etapa, otra pasa a limitar el conjunto. *Definición operacional:* comparar la participación de cada etapa en el tiempo total antes y después de la intervención. *Contraejemplo:* si todas las etapas se abaratan en la misma proporción, el cuello de botella no se desplaza.

**No inferioridad.** *Definición:* afirmación de que una alternativa no es peor que la referencia por más de un margen fijado de antemano. *Definición operacional:* se declara antes la variable (por ejemplo, desempeño sin ayuda a los 30 días) y la pérdida máxima tolerable, y se comprueba que el intervalo de la diferencia no cruce ese margen. *Contraejemplo:* «no encontramos diferencias significativas» con ocho participantes no demuestra no inferioridad; puede que no hubiera capacidad de verlas.

## Desarrollo

### Por qué acelerar una parte acelera poco el todo

Si una fracción `p` del trabajo se acelera por un factor `k`, el tiempo nuevo es `(1 - p) + p/k` veces el original. Es el razonamiento que en computación se conoce como ley de Amdahl, y sirve aquí como aritmética elemental. Con `p = 0,40` y `k = 10`, el tiempo queda en 0,64: un ahorro del 36 %. Incluso con `k` infinito queda 0,60. La consecuencia es que la pregunta productiva no es «cuánto más rápido es el modelo», sino «qué fracción del proyecto toca». Y en investigación hay además esperas, que no son trabajo y no se dividen por `k`.

### Cuatro familias de barreras

| Barrera | Ejemplo | Reducción plausible con IA | Qué evidencia pedir | Riesgo nuevo |
|---|---|---|---|---|
| Conocimiento | No saber escribir un parser | Alta en tareas bien documentadas | Que la persona explique y corrija el código | Depender de lo que no se entiende |
| Acceso y permisos | Archivo restringido, datos personales | Baja | Autorización escrita | Subir material protegido a un servicio externo |
| Dinero | Cuotas, licencias, cómputo | Mixta | Presupuesto con precios comprobados en la fecha | Costo recurrente de suscripciones |
| Verificación y revisión | Validar, conseguir revisor | Baja o negativa | Tasa de error sobre muestra auditada | Más producto por revisar que capacidad de revisarlo |

Los precios y las condiciones de acceso cambian; cualquier cifra debe llevar fecha y fuente comprobada.

### Barreras que aparecen por la propia herramienta

Abaratar la producción de texto plausible aumenta el valor relativo de distinguir lo plausible de lo verdadero. Aparecen tres costos. El primero es de auditoría: cada salida usada como evidencia tiene que comprobarse. El segundo es de congestión: si muchas personas producen más manuscritos, la capacidad de revisión se vuelve escasa. El tercero es de aprendizaje: obtener el producto sin atravesar la dificultad puede dejar a la persona sin la competencia que necesitará para verificar el siguiente. Bastani et al. (2025) estudiaron este último mecanismo en matemáticas de enseñanza media, con diferencias según cómo estaba diseñada la herramienta; es evidencia sobre ese contexto, y motiva la comparación entre IA convencional y tutoría estructurada del laboratorio.

### Acceso desigual

Una barrera puede bajar en promedio y subir para alguien. Un asistente que funciona mejor en inglés reduce más el costo de quien ya lee en inglés. Una herramienta de pago reduce más el de quien puede pagarla. Por eso el mapa de barreras debe hacerse por perfil de persona (idioma, conexión, discapacidad, afiliación, ingresos) y no solo por tarea. Si no tienes datos por perfil, decláralo como límite en lugar de suponer un efecto uniforme.

### Cómo diseñar la comparación

Para comparar modelo tradicional, IA convencional y tutoría estructurada, fija antes cuatro cosas: la tarea de evaluación (igual para todos y sin asistencia), el momento de medición (inmediato y diferido), el margen de no inferioridad y qué se cuenta como tiempo (incluyendo verificación y correcciones). Asigna por sorteo cuando sea ético y posible; si cada persona elige su modalidad, la diferencia observada mezcla el efecto con quién eligió qué.

## Ejemplo trabajado paso a paso

Proyecto **ficticio** de la estudiante, con horas estimadas por ella.

1. Desglosa el trabajo sin IA: código de extracción 120 h, lectura y codificación 100 h, validación manual 60 h, redacción 80 h, gestión de revisión 40 h. Total: 400 h.
2. Asigna un factor supuesto con IA: código ×6, lectura y codificación ×2, redacción ×2, validación ×1, gestión ×1.
3. Calcula: 120/6 = 20 h; 100/2 = 50 h; 60 h; 80/2 = 40 h; 40 h. Total: 210 h.
4. Añade el trabajo nuevo: auditar salidas del modelo, 50 h. Total: 260 h.
5. Compara: el ahorro es 140 h, el 35 % de 400. La aceleración global es 400/260, aproximadamente 1,54, aunque la mejor tarea se aceleró por seis.
6. Mira el cuello de botella: antes la tarea mayor era el código (30 % del total); ahora validación y auditoría suman 110 h, el 42,3 % de 260.
7. Pasa de horas a calendario. A 15 h por semana, 260 h son unas 17,3 semanas. Si la solicitud de actas tarda 8 semanas y la codificación no puede empezar sin ellas, hay que dibujar qué trabajo cabe durante la espera. Lo que no quepa se suma.
8. Haz sensibilidad: si la auditoría resulta de 100 h, el total sube a 310 h y el ahorro baja al 22,5 %. La promesa de «seis meses a uno» no sobrevive a ningún escenario razonable de esta tabla.
9. Decide: comprometer un piloto de un año de actas ya disponibles, medir ahí el factor real y la tasa de error, y fijar la fecha final después.

## Qué sostiene la evidencia y qué no

**Sostiene** que los asistentes basados en modelos de lenguaje pueden reducir el tiempo de tareas acotadas de redacción y programación, con gran variación según tarea, persona y modo de uso. **Sostiene** que el desempeño con ayuda puede mejorar sin que mejore, e incluso empeorando, el desempeño posterior sin ella en ciertos diseños (Bastani et al., 2025).

**No sostiene** un factor general de aceleración de la investigación. Tampoco que medir artículos o tokens producidos equivalga a medir conocimiento: Park, Leahey y Funk (2023) argumentan, con un índice bibliométrico y para un periodo anterior a la IA generativa actual, que más producción puede convivir con menos trabajos disruptivos; esa medida ha sido objeto de discusión y no debe leerse como hecho cerrado.

**Sigue abierto** el efecto de largo plazo sobre quién logra investigar. Bajar la barrera técnica podría ampliar la participación, y la congestión de la revisión podría volver a favorecer a quien ya tiene reputación e instituciones detrás.

## Ejercicio guiado

Crea mapa de barreras de formación e investigación (acceso, dinero, tiempo, permisos, conocimiento, revisión) y evalúa potencial de reducción con evidencia.

## Laboratorio aplicado

Diseña comparación de tres escenarios: modelo tradicional, IA convencional y tutoría estructurada. Establece criterios de no inferioridad de aprendizaje.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Más tokens implican de modo lineal más conocimiento verdadero?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B26C02.md).

## Producto de evaluación

Mapa de barreras y protocolo comparativo.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Clasifica como barrera de conocimiento, de acceso o permisos, de dinero o de verificación: (a) no sabes leer un intervalo de confianza; (b) la base hospitalaria requiere aprobación de un comité; (c) el modelo te dio doce referencias y no sabes cuáles existen; (d) la conferencia cobra inscripción. Indica en cuál esperas menos ayuda directa de un modelo.

<details><summary>Solución</summary>

(a) Conocimiento. (b) Acceso y permisos. (c) Verificación. (d) Dinero. La ayuda directa menor está en (b): la decisión pertenece a otro actor. Un modelo puede ayudar a redactar la solicitud, lo que reduce un costo de conocimiento asociado, pero no cambia quién decide ni el plazo. (d) es parecida, salvo que existan exenciones que conviene comprobar.

</details>

### Ejercicio 2 (intermedio)

Un proyecto ficticio tiene 200 h: 50 h de programación y 150 h de trabajo de campo. Calcula el ahorro porcentual si la programación se acelera ×5 y el campo no cambia, y el ahorro máximo posible acelerando solo la programación.

<details><summary>Solución</summary>

Con ×5, la programación pasa a 10 h y el total a 160 h: ahorro de 40 h, el 20 %. Con aceleración infinita, el total sería 150 h: ahorro máximo del 25 %. La fracción afectada (0,25) pone el techo. Si el objetivo es acortar mucho el proyecto, hay que preguntar por el campo: muestra, número de sitios o instrumentos.

</details>

### Ejercicio 3 (avanzado)

Un informe concluye que la tutoría con IA es no inferior a la clase tradicional porque, con 14 estudiantes que eligieron modalidad, la diferencia en la nota de una tarea hecha con la herramienta disponible no fue significativa. Identifica tres fallos y reescribe el diseño en cinco líneas.

<details><summary>Solución</summary>

Fallos: la variable se midió con ayuda, así que no informa de aprendizaje autónomo; los participantes eligieron modalidad, lo que confunde efecto y selección; y una diferencia no significativa en una muestra pequeña no demuestra no inferioridad, porque no se fijó margen ni se miró el intervalo. Diseño: asignación por sorteo dentro de estratos de desempeño previo; prueba común sin asistencia a la semana y a los 30 días; margen de pérdida tolerable fijado antes por el equipo docente; tamaño muestral calculado para ese margen; informe de la diferencia con intervalo y de los abandonos por grupo.

</details>

## Errores frecuentes

1. **Extrapolar el factor de la mejor tarea al proyecto entero.** El total está dominado por la fracción que no se acelera.
2. **Confundir horas de trabajo con semanas de calendario.** Las esperas por permisos, respuestas o maduración de un experimento no se reducen trabajando más rápido.
3. **Olvidar el trabajo nuevo.** Auditar, documentar el uso de IA y corregir salidas son horas reales que suelen faltar en la estimación.
4. **Medir aprendizaje con la herramienta encendida.** Se mide el sistema persona más modelo, que es otra variable.
5. **Tratar el acceso como homogéneo.** El promedio oculta a quienes quedan fuera por idioma, conexión o precio.
6. **Leer «no significativo» como «equivalente».** La falta de evidencia de diferencia depende también de la falta de datos.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Mapa de barreras | Lista genérica de ventajas | Barreras clasificadas con actor y plazo | Desagregadas por perfil de persona |
| Estimación | Un factor global sin desglose | Horas por etapa con supuestos | Incluye trabajo nuevo, esperas y sensibilidad |
| Evidencia | Afirmaciones sin fuente | Distingue medición, estimación y opinión | Señala el contexto que limita cada fuente |
| Comparación | Sin grupo de referencia | Tres modalidades con evaluación común | Margen de no inferioridad fijado antes |
| Riesgos | No aparecen | Nombra verificación y dependencia | Propone una señal temprana para detener el piloto |

## Fuentes de apoyo

- Bastani, H. et al. (2025). *Generative AI without guardrails can harm learning: Evidence from high school mathematics*. PNAS. [doi:10.1073/pnas.2422633122](https://doi.org/10.1073/pnas.2422633122) — Sostiene la distinción entre desempeño con ayuda y aprendizaje; leer diseño y condiciones comparadas.
- Park, M., Leahey, E. y Funk, R. J. (2023). *Papers and patents are becoming less disruptive over time*. Nature. [doi:10.1038/s41586-022-05543-x](https://doi.org/10.1038/s41586-022-05543-x) — Argumento sobre producción y disrupción; leer cómo se construye el índice antes de citar la conclusión.

## Para seguir

- [B26C01 — Estudio de la ciencia y reproducibilidad](B26C01-estudio-de-la-ciencia-y-reproducibilidad.md): por qué la verificación es un problema anterior a la IA.
- [B26C03 — Escenarios de evolución del doctorado](B26C03-escenarios-de-evolucion-del-doctorado.md): qué pueden hacer las instituciones con estos cambios de costo.
- [B28C01 — Orquestación multiagente y contratos](../28-agentes-de-investigacion-revision-y-publicacion/B28C01-orquestacion-multiagente-y-contratos.md): cómo dividir el trabajo acelerado sin perder los puntos de control.

## Lecturas y fuentes de partida

- [UNESCO, Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research). Consulta la sección aplicable y registra su vigencia.
- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B26C01 · Estudio de la ciencia y reproducibilidad](B26C01-estudio-de-la-ciencia-y-reproducibilidad.md) | [Bloque 26](README.md) · [Índice](../INDEX.md) | [B26C03 · Escenarios de evolución del doctorado →](B26C03-escenarios-de-evolucion-del-doctorado.md) |
<!-- /nav -->
