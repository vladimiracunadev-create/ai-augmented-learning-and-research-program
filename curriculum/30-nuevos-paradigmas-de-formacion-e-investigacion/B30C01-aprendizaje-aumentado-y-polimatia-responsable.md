<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B29C04 · Retractaciones y corrección del registro](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C04-retractaciones-y-correccion-del-registro.md) | [Bloque 30](README.md) · [Índice](../INDEX.md) | [B30C02 · Investigación continua y capital intelectual →](B30C02-investigacion-continua-y-capital-intelectual.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B30C01 — Aprendizaje aumentado y polimatía responsable

Bloque: Nuevos paradigmas de formación e investigación. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Combinar campos sin perder rigor ni autonomía. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Polimatía aumentada: integración de múltiples saberes asistida tecnológicamente; competencia transversal: habilidad aplicable a varios dominios; independencia cognitiva: capacidad de razonar sin asistencia.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un desarrollador puede estudiar educación, estadística y psicometría, pero para afirmar validez de un instrumento requiere métodos, datos y revisión especializada.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Matriz de 1.000 estudiantes ficticios: de 260 personas marcadas solo 80 abandonarían](../../assets/diagramas/clases/B30C01.svg)

## Caso de apertura

Eres desarrolladora y te piden, en ocho semanas, un tablero que señale qué estudiantes de primer año están «en riesgo de abandonar» para ofrecerles tutoría (caso ficticio). Con un asistente de IA aprendes en tres días regresión logística, nociones de psicometría y el vocabulario de la retención universitaria. El prototipo funciona, el área bajo la curva se ve bien y puedes explicar cada término en la reunión.

Entonces la coordinadora pregunta: «¿Podemos usarlo en marzo para decidir a quién llamamos?». Una de tus variables es la asistencia, que en dos carreras no se registra. El cuestionario de motivación que incorporaste fue validado, según su manual, en otra población. Y si te quitan el asistente no sabes calcular a mano cuántas de las personas marcadas estarían mal marcadas.

La decisión difícil es trazar la línea entre lo que puedes hacer sola, lo que puedes hacer con revisión y lo que no te corresponde firmar, sin caer en ninguno de los dos extremos: paralizarte por no ser experta en todo o confundir fluidez recién adquirida con pericia.

## Conceptos clave en detalle

**Polimatía aumentada.** Integración de saberes de varios campos, con asistencia tecnológica, para abordar un problema que ninguno cubre solo. *Definición operacional:* puedes escribir qué aporta cada campo a una decisión concreta del proyecto y qué se perdería sin él. *Contraejemplo:* haber leído resúmenes generados sobre cinco disciplinas no es integración si ninguna cambió ninguna decisión.

**Independencia cognitiva.** Capacidad de formular, resolver y criticar sin asistencia dentro de un alcance declarado. *Definición operacional:* una tarea, un tiempo, los materiales permitidos y un criterio de éxito fijados antes, ejecutada sin IA. *Contraejemplo:* poder explicar una respuesta después de leerla es reconocimiento; no demuestra que pudieras producirla.

**Profundidad de dominio.** Grado de compromiso que puedes sostener en un campo. *Definición operacional:* cuatro niveles verificables: orientarte (sabes qué preguntar), colaborar (entiendes y criticas el trabajo de un especialista), ejecutar con revisión (produces y otro comprueba) y responder (firmas y revisas a otros). *Contraejemplo:* un certificado de un curso breve no te sitúa en «responder».

**Umbral de derivación.** Condición, escrita de antemano, bajo la cual pides un especialista. *Definición operacional:* un disparador observable: «si la salida se usará para decidir sobre personas», «si hay que afirmar que un instrumento es válido». *Contraejemplo:* «consultaré si me siento insegura» falla justo cuando la fluidez te hace sentir segura.

## Desarrollo

### El desempeño asistido no mide aprendizaje

Con el asistente abierto, el producto mejora aunque la persona no aprenda nada. Bastani et al. (2025) estudiaron esto con estudiantes de matemáticas de secundaria y reportan que el acceso a IA generativa sin salvaguardas pedagógicas puede perjudicar el aprendizaje que se observa cuando se retira la herramienta. Antes, Sparrow, Liu y Wegner (2011) habían documentado que esperar tener acceso futuro a una información puede cambiar qué se recuerda de ella. La consecuencia metodológica para esta clase es simple: **toda afirmación «ya sé X» se comprueba con una medición sin asistencia**, idealmente diferida.

### Diseñar la ruta desde las decisiones

El método va al revés de un plan de estudios. Se parte de las decisiones que el proyecto obliga a tomar y se pregunta qué nivel de profundidad exige cada una.

| Decisión del tablero | Campo | Nivel necesario | Comprobación sin IA | Umbral de derivación |
|---|---|---|---|---|
| Qué métrica de error reportar | Estadística | Ejecutar con revisión | Calcular precisión y sensibilidad desde una matriz | Antes de publicar cifras |
| Si el cuestionario mide motivación aquí | Psicometría | Colaborar | Explicar qué evidencia de validez falta | Siempre, si se afirma validez |
| Qué se le dice a quien es marcado | Educación y ética | Colaborar | Nombrar dos daños de un falso positivo | Antes de contactar estudiantes |
| Cómo se despliega y monitorea | Ingeniería | Responder | Describir el plan de reversión | Si cambia el tratamiento de datos personales |

La tabla muestra por qué «aprender psicometría» es un objetivo mal formulado. El objetivo es «poder colaborar con una psicometrista y detectar cuándo llamarla».

### El ciclo de una disciplina nueva

## Ejemplo trabajado paso a paso

Se contesta la pregunta de la coordinadora con **datos ficticios**, sin asistencia, con lápiz y aritmética.

1. **Plantear la población.** 1.000 estudiantes; se supone que el 10 % abandonará: 100 abandonan y 900 no.
2. **Plantear el desempeño.** El prototipo detecta al 80 % de quienes abandonan (sensibilidad) y marca por error al 20 % de quienes no.
3. **Construir la matriz.** Verdaderos positivos: 0,80 × 100 = 80. Falsos negativos: 20. Falsos positivos: 0,20 × 900 = 180. Verdaderos negativos: 720.
4. **Calcular lo que le importa a la coordinadora.** Se llamará a 80 + 180 = 260 personas. De ellas abandonarían 80: precisión 80 / 260 ≈ **30,8 %**. Aproximadamente 7 de cada 10 llamadas irán a alguien que no iba a irse.
5. **Probar la sensibilidad al supuesto.** Si la tasa real de abandono fuera 5 %: verdaderos positivos 0,80 × 50 = 40; falsos positivos 0,20 × 950 = 190; precisión 40 / 230 ≈ **17,4 %**. El mismo modelo se ve muy distinto con otra tasa base.
6. **Traer el segundo campo.** Psicometría: si el cuestionario no tiene evidencia de validez en esta población, los errores pueden concentrarse en algún grupo, algo que la precisión global no muestra.
7. **Traer el tercero.** Educación y ética: una llamada que dice «te marcamos como riesgo» puede estigmatizar; una que ofrece tutoría a todos y prioriza el orden de contacto tiene otro perfil de daño.
8. **Decidir con niveles.** «En marzo, no como criterio de decisión. Sí como piloto para ordenar llamadas de una oferta abierta a todos, después de revisión psicométrica de la variable de motivación, con errores reportados por carrera y sin las dos carreras que no registran asistencia».
9. **Registrar lo que no se sabe.** No sé estimar la incertidumbre de la precisión ni evaluar invarianza de medición. Ambas van a la lista de derivación.

## Qué sostiene la evidencia y qué no

**Sostiene** que el desempeño con asistencia y el aprendizaje retenido sin ella pueden separarse, con evidencia experimental en contextos específicos (Bastani et al., 2025).

**No sostiene** que usar IA vuelva menos capaz a una persona en general, ni que habilite como experto en varios campos. Los cuatro niveles de esta clase son una herramienta didáctica, no un instrumento validado.

## Ejercicio guiado

Diseña ruta de tres disciplinas conectadas, con prerrequisitos, problema integrador, horas flexibles y evaluaciones sin IA.

## Laboratorio aplicado

Realiza una tarea interdisciplinaria sin asistencia y verifica qué conceptos verdaderamente dominas. Marca temas que requieren especialista.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Acceder a múltiples disciplinas equivale a ser experto certificado en ellas?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B30C01.md).

## Producto de evaluación

Ruta interdisciplinaria y diagnóstico.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Asigna el nivel de profundidad (orientarse, colaborar, ejecutar con revisión, responder) que describe cada evidencia: (a) una bióloga escribió un script de análisis que un estadístico revisó y corrigió en dos puntos; (b) un ingeniero puede listar tres preguntas pertinentes para una abogada de datos, pero no evalúa sus respuestas; (c) una profesora leyó el informe de un psicometrista y detectó que la muestra de validación no incluía a su población.

<details><summary>Solución</summary>

(a) Ejecutar con revisión: produce y otra persona comprueba. (b) Orientarse: sabe qué preguntar. (c) Colaborar: entiende y critica el trabajo de un especialista. Ninguna evidencia sostiene «responder», que exigiría firmar y revisar el trabajo de otros en ese campo.

</details>

**Ejercicio 2 (intermedio).** Sin IA. Un detector ficticio de referencias defectuosas se aplica a 500 referencias, de las cuales 40 son defectuosas. Tiene sensibilidad del 90 % y marca por error al 5 % de las correctas. Calcula la precisión y decide si lo usarías para borrar automáticamente lo marcado.

<details><summary>Solución</summary>

Verdaderos positivos: 0,90 × 40 = 36. Falsos positivos: 0,05 × 460 = 23. Precisión: 36 / 59 ≈ 61,0 %. Además quedan 4 defectuosas sin detectar. No se usaría para borrar: cerca de cuatro de cada diez marcas serían referencias correctas. Sí sirve para ordenar una revisión humana de 59 casos, manteniendo algún muestreo de las no marcadas por los 4 que se escapan.

</details>

**Ejercicio 3 (avanzado).** Diseña una ruta de tres disciplinas para evaluar si un asistente de IA puede responder consultas de pacientes en una clínica ficticia. Da, por disciplina, nivel exigido, comprobación sin IA y umbral de derivación.

<details><summary>Solución</summary>

Medicina: orientarse; listar cinco consultas que deben ir a personal clínico; toda afirmación sobre corrección clínica la establece un profesional. Estadística: ejecutar con revisión; explicar por qué la tasa global de error no basta si los casos graves son raros; revisión antes de reportar tasas. Privacidad: colaborar; dibujar cuándo sale el dato de la clínica; ningún dato real antes de aprobación jurídica y ética. La ruta puede terminar, legítimamente, en «no se hace».

</details>

## Errores frecuentes

- **Confundir fluidez con competencia.** Poder hablar con el vocabulario de un campo llega mucho antes que poder detectar un error en él.
- **Evaluarse con el asistente abierto.** Mide el sistema persona más herramienta; sirve para otra pregunta, no para saber qué aprendiste.
- **Diseñar la ruta por temario.** Se acumulan cursos sin saber cuándo parar. Partir de las decisiones fija el nivel suficiente.
- **Reportar una métrica sin la tasa base.** El mismo clasificador puede ser útil o dañino según la prevalencia, como muestra el ejemplo trabajado.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Problema integrador | Lista de cursos | Decisiones que requieren tres campos | Muestra una decisión que cambia según el campo desde el que se mira |
| Nivel por campo | «Aprender X» | Nivel explícito por decisión | Justifica por qué no se necesita más |
| Evidencia sin IA | Ninguna | Una tarea por campo, con criterio previo | Incluye transferencia diferida |
| Umbrales de derivación | «Si tengo dudas» | Disparadores observables | Incluye quién revisa y qué se detiene mientras tanto |

## Fuentes de apoyo

- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö. y Mariman, R. (2025). *Generative AI without guardrails can harm learning: Evidence from high school mathematics*. PNAS. [DOI](https://doi.org/10.1073/pnas.2422633122) — Sostiene la distinción entre desempeño asistido y aprendizaje; lee el diseño y la población antes de generalizar.
- Sparrow, B., Liu, J. y Wegner, D. M. (2011). *Google Effects on Memory: Cognitive Consequences of Having Information at Our Fingertips*. Science. [DOI](https://doi.org/10.1126/science.1207745) — Antecedente sobre acceso esperado a información y memoria; trata de búsqueda en línea, no de IA generativa.

## Para seguir

- [B09C01 — Auditoría de dependencia](../09-independencia-cognitiva/B09C01-auditoria-de-dependencia.md): cómo medir qué haces sin asistencia.
- [B12C02 — Traducción entre disciplinas](../12-investigacion-interdisciplinaria/B12C02-traduccion-entre-disciplinas.md): técnica para no importar categorías a ciegas.
- [B30C02 — Investigación continua y capital intelectual](B30C02-investigacion-continua-y-capital-intelectual.md): cómo sostener esta ruta en el tiempo.

## Lecturas y fuentes de partida

- [UNESCO, Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research). Consulta la sección aplicable y registra su vigencia.
- [European Higher Education Area, Qualification Frameworks](https://ehea.info/bologna-policy/qualification-frameworks/). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B29C04 · Retractaciones y corrección del registro](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C04-retractaciones-y-correccion-del-registro.md) | [Bloque 30](README.md) · [Índice](../INDEX.md) | [B30C02 · Investigación continua y capital intelectual →](B30C02-investigacion-continua-y-capital-intelectual.md) |
<!-- /nav -->
