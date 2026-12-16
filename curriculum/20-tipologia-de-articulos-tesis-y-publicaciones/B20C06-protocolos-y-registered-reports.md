<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B20C05 · Metaanálisis](B20C05-metanalisis.md) | [Bloque 20](README.md) · [Índice](../INDEX.md) | [B21C01 · Preprint servers y requisitos →](../21-ecosistema-mundial-de-publicacion-cientifica/B21C01-preprint-servers-y-requisitos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B20C06 — Protocolos y registered reports

Bloque: Tipología de artículos, tesis y publicaciones. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Comprometer el método antes de conocer el resultado. Antes de empezar, recuerda un análisis tuyo en el que probaste varias formas de mirar los datos y escribe cuántas fueron y cuántas contaste.

## Conceptos y definiciones

Un protocolo describe qué se hará; un prerregistro lo fecha en un lugar que el autor no puede reescribir en silencio; un *registered report* añade que una revista evalúe ese plan antes de que existan los resultados. Las tres cosas atacan el mismo problema: cuando el método puede cambiar después de ver los datos, casi cualquier conjunto de datos acaba diciendo algo interesante.

![Comparación entre el flujo convencional de publicación y el de un registered report, con la revisión por pares antes de recolectar datos](../../assets/diagramas/clases/B20C06.svg)

## Caso de apertura

Matías probó durante un semestre un asistente de IA que da pistas en ejercicios de física (caso ficticio). Terminó el piloto y tiene la base de datos abierta. El resultado principal, la nota del examen final, no muestra diferencia. Pero en las mujeres del turno vespertino la diferencia es grande, y también lo es si se excluye a quienes usaron el asistente menos de tres veces.

Su coautora propone titular con ese hallazgo: «no estamos inventando nada, está en los datos». Tiene razón en que está en los datos. Lo que no puede saberse es si estaría en los próximos, porque lo encontraron después de mirar muchas combinaciones. Matías debe decidir qué escribir sobre este semestre y cómo diseñar el siguiente para que, salga lo que salga, el resultado signifique algo.

## Conceptos clave en detalle

**1. Análisis confirmatorio.** Contraste de una predicción fijada antes de ver los datos pertinentes. *Definición operacional:* hipótesis, variable, población de análisis y prueba constan en un documento fechado anterior. *Contraejemplo:* una hipótesis redactada en la introducción después de obtener el resultado.

**2. Análisis exploratorio.** Búsqueda de patrones sin predicción comprometida. *Definición operacional:* se rotula como tal y sus hallazgos se presentan como hipótesis para otro estudio. *Contraejemplo:* llamar exploratorio solo a lo que no salió significativo.

**3. Prerregistro.** Plan de investigación depositado con fecha antes de la recolección o antes del acceso a los datos. *Definición operacional:* un tercero puede comparar el plan con el artículo. *Contraejemplo:* un documento en tu computador con la fecha de modificación que dice el sistema operativo.

**4. Registered report.** Formato de artículo con revisión por pares en dos etapas. *Definición operacional:* la primera etapa evalúa pregunta y método y puede conceder una aceptación en principio; la segunda comprueba que se cumplió lo acordado y que las conclusiones se siguen. *Contraejemplo:* prerregistrar por tu cuenta y enviar después a una revista no lo convierte en registered report.

**5. Desviación declarada.** Cambio respecto del plan, informado con su motivo. *Definición operacional:* consta qué cambió, cuándo, por qué y qué habría dado el análisis original. *Contraejemplo:* actualizar el plan sin dejar la versión anterior.

## Desarrollo

### El mecanismo

Si se contrasta una hipótesis verdaderamente nula con umbral de 5 %, se espera un falso positivo una de cada veinte veces. Con varias miradas, la probabilidad de encontrar al menos uno crece. Si las pruebas fueran independientes, sería 1 − 0,95^k: 22,6 % con 5 pruebas, 40,1 % con 10 y 64,2 % con 20. En la práctica las pruebas están correlacionadas y la cifra exacta es otra, pero la dirección es la misma. El prerregistro no prohíbe mirar veinte cosas: obliga a decir cuál era la primera.

### Qué debe contener un plan que sirva

| Apartado | Versión débil | Versión que compromete |
|---|---|---|
| Hipótesis | «El asistente mejora el aprendizaje» | «Aumenta la nota del examen final sin ayuda» |
| Resultado principal | «Rendimiento» | Instrumento, momento y regla de puntuación |
| Exclusiones | «Datos anómalos» | Lista cerrada de condiciones |
| Muestra | «La que se consiga» | Tamaño, justificación y regla de parada |
| Análisis | «Pruebas apropiadas» | Modelo, covariables y umbral |
| Interpretación | Ausente | Qué resultado contaría contra la hipótesis |

Una prueba útil: entrega el plan y los datos a otra persona. Si puede obtener tu resultado principal sin preguntarte nada, el plan compromete.

### El formato registered report

Chambers (2013) describió su introducción en la revista *Cortex*. La idea central es desplazar la decisión editorial al momento en que nadie conoce el resultado, de modo que un hallazgo nulo bien obtenido sea tan publicable como uno positivo. Scheel, Schijen y Lakens (2021) compararon la literatura estándar en psicología con registered reports y encontraron una proporción de resultados positivos mucho menor en estos últimos. Es una comparación observacional: los trabajos que eligen ese formato pueden diferir de los demás.

Tiene costos. Añade una ronda de revisión antes de poder empezar, encaja mal con calendarios cortos, no todas las revistas lo ofrecen y es poco natural para investigación genuinamente exploratoria. Comprueba la política vigente de cada revista antes de planificar.

### Desviarse bien

Los planes fallan: un instrumento no carga, un colegio se retira. La respuesta no es obedecer un plan roto ni abandonarlo en silencio. Se registra la desviación, se informa el análisis original cuando sea posible y se deja que el lector juzgue. Un apartado de tres líneas, «Desviaciones respecto del protocolo», resuelve la mayoría de los casos. Nosek et al. (2018) discuten estas situaciones, incluidas las de datos ya existentes.

## Ejemplo trabajado paso a paso

Matías convierte su situación en dos documentos. Cifras **sintéticas**.

1. **Contar las miradas.** Reconstruye lo que probaron: 2 variables de resultado, 3 criterios de exclusión y 2 cortes de subgrupo, cruzados: 2·3·2 = 12 análisis.
2. **Calcular el contexto.** Si fueran 12 pruebas independientes sin efecto real, la probabilidad de al menos un resultado con p < 0,05 sería 1 − 0,95¹² = 46,0 %. El hallazgo llamativo es casi tan esperable como una moneda.
3. **Escribir el informe del semestre.** «Resultado principal: sin diferencia detectada. En análisis exploratorios (12 especificaciones, todas en el anexo), se observó una diferencia en un subgrupo, que proponemos contrastar».
4. **Elegir la predicción.** Una sola: efecto en la nota del examen final, en todos los matriculados, por intención de tratar.
5. **Dimensionar.** Deciden que el menor efecto que justificaría adoptar la herramienta es d = 0,40. Con la aproximación n por grupo ≈ 16/d², para 80 % de potencia y α = 0,05 bilateral, necesitan 16/0,16 = 100 estudiantes por grupo, 200 en total. Disponen de 240 matriculados, lo que tolera hasta 40 pérdidas (16,7 %).
6. **Fijar exclusiones y parada.** Solo se excluye a quien no rinda el examen, y se informa cuántos por grupo. La recolección termina con el semestre, sin análisis intermedios.
7. **Fijar la regla de interpretación.** Si el intervalo de 95 % queda entero por debajo de 0,40, no recomiendan comprar, incluso si el efecto es distinto de cero.
8. **Depositar.** Suben el plan con fecha a un registro público antes de la primera clase y guardan el enlace real cuando exista. Si una revista pertinente ofrece registered reports y el calendario lo permite, envían la primera etapa.

## Qué sostiene la evidencia y qué no

**Se sostiene:** que la flexibilidad de análisis no declarada infla la tasa de falsos positivos; es una consecuencia del cálculo de probabilidades. Y que los registered reports publicados en psicología muestran menos resultados positivos que la literatura estándar comparada por Scheel et al.

**Se sostiene con matices:** que prerregistrar mejore la credibilidad. Depende de que el plan sea específico y de que alguien lo coteje con el artículo.

**No se sostiene:** que un estudio prerregistrado sea por ello correcto, que uno no prerregistrado sea inválido ni que la exploración sea una mala práctica.

**Queda abierto:** cómo adaptar el compromiso previo a investigación con sistemas de IA cuyo modelo subyacente puede cambiar entre la aprobación del plan y el final de la recolección. Registrar versión y fecha del sistema ayuda, pero no lo resuelve.

## Práctica y laboratorio

Escribe un protocolo de dos páginas para un estudio pequeño y factible con datos sintéticos o permitidos, usando los seis apartados de la tabla. Entrégalo a otra persona junto con una base simulada y pídele que ejecute el análisis principal sin hablar contigo. Anota cada pregunta que tuvo que hacerte: son los grados de libertad que dejaste abiertos. Corrige, fecha la versión 2 y conserva la 1.

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica como confirmatorio o exploratorio: (a) contrastar la hipótesis única depositada en marzo con datos recogidos en junio; (b) revisar después qué carrera mostró mayor efecto; (c) añadir una covariable porque con ella p baja de 0,05.

<details><summary>Solución</summary>

(a) Confirmatorio. (b) Exploratorio: legítimo si se rotula. (c) Exploratorio, y además es una desviación motivada por el resultado: debe informarse junto al análisis original sin esa covariable.

</details>

**Ejercicio 2 (intermedio).** Un equipo analiza 6 variables de resultado independientes sin efecto real, con umbral 0,05. Calcula la probabilidad de al menos un falso positivo y el umbral por prueba que daría una corrección de Bonferroni.

<details><summary>Solución</summary>

1 − 0,95⁶ = 1 − 0,7351 = 26,5 %. Bonferroni: 0,05/6 ≈ 0,0083 por prueba. La corrección controla el error global a costa de potencia; otra salida es declarar una sola variable principal y tratar las otras cinco como secundarias.

</details>

**Ejercicio 3 (avanzado).** A mitad de un estudio prerregistrado, el proveedor retira la versión del modelo de IA que evaluabas y la reemplaza. Llevas 110 de 200 participantes. Redacta la desviación y el plan de análisis.

<details><summary>Solución</summary>

Registrar fecha del cambio, versiones y que la decisión fue externa y anterior a ver resultados por grupo (si es cierto). Plan: no tratar los 200 como una intervención homogénea; informar el análisis por separado para los 110 y los 90, declarar que cada parte tiene menos potencia que la planificada, mostrar el análisis conjunto solo como secundario con la versión como factor y reducir la conclusión a las versiones evaluadas. Si el estudio es un registered report, consultar a la edición antes de continuar; si hay comité de ética, comprobar si el cambio requiere enmienda.

</details>

## Autonomía y transferencia

Sin IA, responde: una investigadora prerregistró su estudio, encontró un resultado inesperado y muy interesante que no estaba en el plan. ¿Debe dejarlo fuera del artículo?

Redacta además el párrafo que escribirías tú en su lugar. Consulta la solución solo después del intento.

## Producto de evaluación

Protocolo fechado en dos versiones, registro de preguntas de la prueba por un tercero y plantilla de desviaciones.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. El resultado no constituye acreditación oficial.

## Errores frecuentes

- **Prerregistrar vaguedades.** Un plan que admite cualquier análisis da sello sin dar compromiso.
- **Convertir lo exploratorio en hipótesis previa.** La introducción se reescribe para que el hallazgo parezca predicho; el lector pierde la información que necesitaba.
- **Ocultar desviaciones por vergüenza.** Desviarse es normal; ocultarlo es lo que daña.
- **Confundir prerregistro con aprobación ética.** Uno fija el método; la otra protege a las personas.
- **Pedirle a la IA el plan completo.** Genera apartados plausibles sin conocer tu contexto, tu instrumento ni tu muestra. Úsala para atacar tu borrador buscando decisiones abiertas.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Hipótesis | Vaga | Única y refutable | Con efecto mínimo de interés |
| Análisis | «Apropiado» | Modelo y exclusiones cerrados | Ejecutado por un tercero sin preguntas |
| Muestra | Sin justificar | Cálculo explícito | Incluye pérdidas y regla de parada |
| Separación | Mezcla | Confirmatorio y exploratorio rotulados | Cuenta todas las especificaciones |
| Desviaciones | No previstas | Plantilla de registro | Informa también el análisis original |

## Fuentes de apoyo

- Nosek, Ebersole, DeHaven y Mellor (2018). *The preregistration revolution*. PNAS. [doi:10.1073/pnas.1708274114](https://doi.org/10.1073/pnas.1708274114) — Argumento general y casos difíciles; lee la discusión sobre desviaciones y datos existentes.
- Chambers (2013). *Registered Reports: A new publishing initiative at Cortex*. Cortex. [doi:10.1016/j.cortex.2012.12.016](https://doi.org/10.1016/j.cortex.2012.12.016) — Descripción del formato en dos etapas.
- Scheel, Schijen y Lakens (2021). *An Excess of Positive Results: Comparing the Standard Psychology Literature With Registered Reports*. Advances in Methods and Practices in Psychological Science. [doi:10.1177/25152459211007467](https://doi.org/10.1177/25152459211007467) — Evidencia comparada; lee también sus limitaciones.
- Shamseer et al. (2015). *Preferred reporting items for systematic review and meta-analysis protocols (PRISMA-P) 2015: elaboration and explanation*. BMJ. [doi:10.1136/bmj.g7647](https://doi.org/10.1136/bmj.g7647) — Qué contiene un protocolo de revisión.
- Center for Open Science. *Registered Reports*. [Página oficial](https://www.cos.io/initiatives/registered-reports) — Orientación y revistas participantes; comprueba la vigencia.

## Para seguir

- [B20C05 — Metaanálisis](B20C05-metanalisis.md): qué le ocurre a una síntesis cuando los estudios se seleccionan por su resultado.
- [B20C04 — Revisión sistemática paso a paso](B20C04-revision-sistematica-paso-a-paso.md): el protocolo aplicado a la búsqueda.
- [B04C01 — Preguntas, hipótesis y operacionalización](../04-metodologia-cientifica/B04C01-preguntas-hipotesis-y-operacionalizacion.md): la materia prima de un buen plan.
- [B29C03 — Fraude científico, conflicto y corrección](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C03-fraude-cientifico-conflicto-y-correccion.md): dónde termina la flexibilidad y empieza la mala conducta.
- [Solución orientativa de B20C06](../../solutions/B20C06.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B20C05 · Metaanálisis](B20C05-metanalisis.md) | [Bloque 20](README.md) · [Índice](../INDEX.md) | [B21C01 · Preprint servers y requisitos →](../21-ecosistema-mundial-de-publicacion-cientifica/B21C01-preprint-servers-y-requisitos.md) |
<!-- /nav -->
