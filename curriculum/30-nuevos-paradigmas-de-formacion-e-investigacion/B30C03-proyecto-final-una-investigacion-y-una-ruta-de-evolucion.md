<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B30C02 · Investigación continua y capital intelectual](B30C02-investigacion-continua-y-capital-intelectual.md) | [Bloque 30](README.md) · [Índice](../INDEX.md) | Fin del programa |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B30C03 — Proyecto final: una investigación y una ruta de evolución

Bloque: Nuevos paradigmas de formación e investigación. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Integrar todos los bloques en un expediente verificable. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Capstone: proyecto integrador que demuestra aplicación y reflexión. Contribución original: aporte contrastado con antecedentes, cuya novedad requiere evaluación independiente.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Desarrolla una pregunta en IA educativa, ingeniería o datos; ejecuta un piloto sintético, documenta limitaciones, produce manuscrito y plan de validación real.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Intervalos estimados en el piloto sintético con efecto programado de 8 puntos y con efecto cero](../../assets/diagramas/clases/B30C03.svg)

## Caso de apertura

Tu proyecto final pregunta si la retroalimentación por criterios mejora informes técnicos de estudiantes (caso ficticio). El piloto corre y la figura principal muestra una mejora preciosa. A tres días de la defensa relees el generador de datos: la mejora está ahí porque tú la programaste, sumando ocho puntos a un grupo.

Puedes esconder la palabra «sintético» en métodos, descartar el trabajo o reescribirlo como lo que es: un protocolo con canalización verificada y un plan de validación real. Debes decidir qué expediente presentas.

## Conceptos clave en detalle

**Capstone.** Proyecto integrador que demuestra aplicación y reflexión sobre un problema completo. *Definición operacional:* un expediente en el que se puede recorrer el camino desde la pregunta hasta cada conclusión sin depender de que el autor lo explique de palabra. *Contraejemplo:* una carpeta con treinta ejercicios resueltos, uno por bloque, demuestra actividad y no integración.

**Trazabilidad afirmación-evidencia.** Vínculo explícito entre cada afirmación del manuscrito y lo que la sostiene. *Definición operacional:* una matriz con afirmación, tipo (literatura, resultado propio, supuesto, propuesta), ubicación de la evidencia y estado de verificación. *Contraejemplo:* una bibliografía extensa al final no establece qué fuente sostiene qué frase.

**Piloto sintético.** Ejecución sobre datos generados para probar un método o una canalización. *Definición operacional:* se conoce el proceso generador, está versionado y las conclusiones se limitan a si el procedimiento recupera lo que se le puso. *Contraejemplo:* inferir un efecto educativo desde datos en los que el efecto fue programado.

**Ruta de evolución.** Plan de lo que debe ocurrir para que el trabajo sostenga afirmaciones más fuertes. *Definición operacional:* lista ordenada de pendientes, cada uno con la evidencia que produciría, quién debe participar y qué se hará si sale mal. *Contraejemplo:* «trabajo futuro: ampliar la muestra» no dice para qué, con quién ni con qué criterio.

## Desarrollo

### El expediente como cadena

El proyecto final no añade una técnica nueva. Su dificultad está en que las piezas tienen que ser coherentes entre sí: la pregunta determina el diseño, el diseño limita el análisis, el análisis limita el lenguaje de las conclusiones y todo ello limita lo que se puede publicar.

La revisión externa y la defensa pueden devolver el trabajo al protocolo, y eso es parte del proyecto. Un expediente que llega a la defensa sin ningún cambio provocado por la revisión probablemente no fue revisado en serio.

### Graduar el lenguaje

La herramienta más barata para mantener la honestidad del expediente es una escala de verbos atada a la evidencia disponible:

- Con datos sintéticos: «la canalización recupera», «el diseño permitiría estimar».
- Con datos observacionales reales y sin control de confusión suficiente: «se asocia con», «en esta muestra».
- Con un experimento preregistrado y bien ejecutado: «en este estudio, la intervención produjo».
- Con replicaciones independientes: recién entonces se discute una afirmación general.

Kerr (1998) describió el riesgo de presentar una hipótesis formulada después de ver los resultados como si hubiera sido anterior. El protocolo fechado y la distinción entre análisis confirmatorio y exploratorio existen para eso (Nosek et al., 2018).

### Qué no es este proyecto

Completar el capstone no es obtener un magíster ni un doctorado, no acredita competencia profesional y no convierte un manuscrito en publicación revisada por pares. Los grados los otorgan instituciones habilitadas conforme a normas que dependen del país y cambian; cualquier plan que incluya postular a uno exige comprobar la normativa y los reglamentos vigentes. Decirlo en el expediente protege al lector y a ti.

## Ejemplo trabajado paso a paso

Se convierte el caso de apertura en un expediente presentable. **Todos los datos son sintéticos.**

1. **Declarar qué se hizo.** El generador crea 200 informes simulados, 100 por condición, y suma 8 puntos a la condición de criterios. Semilla fija y código versionado.
2. **Formular lo que puede comprobarse.** Pregunta del piloto: ¿la canalización recupera un efecto de 8 puntos conocido?
3. **Ejecutar y anotar.** En esta corrida ficticia la diferencia estimada es 7,4 puntos con error estándar 1,5. Intervalo aproximado al 95 %: 7,4 ± 1,96 × 1,5, es decir, de **4,46 a 10,34**. Contiene el valor programado, 8.
4. **Correr el control negativo.** Se repite con efecto programado igual a 0. Estimación ficticia: 0,6, con intervalo 0,6 ± 2,94, es decir, de **−2,34 a 3,54**. Contiene el 0.
5. **Llenar la matriz afirmación-evidencia.**

| Afirmación | Tipo | Evidencia | Estado |
|---|---|---|---|
| La canalización recupera un efecto programado | Resultado propio | Corridas con 8 y con 0, en el manifest | Verificada en dos corridas |
| La retroalimentación por criterios mejora la escritura | Hipótesis | Ninguna propia | Pendiente de estudio real |
| La rúbrica mide calidad de escritura técnica | Supuesto | Ninguna | Requiere evaluación de validez |

6. **Reescribir título y resumen.** «Protocolo y canalización verificada para estudiar retroalimentación por criterios en informes técnicos». La palabra «sintéticos» aparece en la primera mitad del resumen.
7. **Preparar la defensa sin IA.** Tres preguntas que debes poder contestar: por qué dos corridas no bastan para caracterizar la cobertura del intervalo; qué pasaría si los correctores conocieran la condición; qué resultado te haría abandonar la hipótesis.
8. **Escribir la ruta de evolución.** Primero, evidencia de validez y acuerdo entre correctores para la rúbrica; si el acuerdo es bajo, se rediseña antes de seguir. Segundo, revisión ética y consentimiento. Tercero, piloto real pequeño para estimar varianza y pérdidas. Cuarto, estudio preregistrado con tamaño justificado por el paso tercero.
9. **Cerrar con una prueba externa.** Se entrega el expediente a alguien que no participó, con una sola instrucción: reproducir el paso 3. Cada pregunta que tenga que hacerte es un defecto de documentación.

## Qué sostiene la evidencia y qué no

**Sostiene** que fijar hipótesis antes de ver resultados protege la distinción entre predecir y explicar a posteriori (Kerr, 1998; Nosek et al., 2018) y que hay prácticas conocidas que facilitan la reejecución (Sandve et al., 2013).

**No sostiene** que la reproducibilidad computacional implique validez, que un piloto sintético diga algo más allá de su proceso generador ni que este capstone equivalga a una tesis evaluada por una institución.

## Ejercicio guiado

Aplica paper-init, protocolo, revisión bibliográfica, análisis, draft, checklist, manifest, revisión externa y defensa. Usa las plantillas del tipo apropiado.

## Laboratorio aplicado

Sin IA, explica fundamentos, resultados, límites, aporte propio y experimentos necesarios; registra lo pendiente y no reclames acreditación.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Cuándo puede afirmarse que se completó una investigación doctoral reconocida?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B30C03.md).

## Producto de evaluación

Portafolio, manuscrito, código y defensa con pendientes.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Reescribe cada afirmación para que su verbo corresponda a la evidencia: (a) con datos sintéticos, «el método reduce el tiempo de corrección»; (b) con una encuesta real a 60 voluntarios de un curso, «usar IA mejora las notas»; (c) con una sola corrida de un script, «el resultado es reproducible».

<details><summary>Solución</summary>

(a) «Sobre datos sintéticos con una reducción programada, la canalización recupera esa reducción». (b) «Entre 60 voluntarios de un curso, el uso autorreportado de IA se asoció con las notas; la autoselección impide atribuir la diferencia al uso». Si no se calculó la asociación, ni siquiera eso puede afirmarse. (c) «El script terminó en este entorno; la reejecución en un entorno limpio está pendiente».

</details>

**Ejercicio 2 (intermedio).** Un análisis ficticio estima una diferencia de 3,0 puntos con error estándar 2,0. Calcula el intervalo aproximado al 95 % con 1,96 y redacta la frase de resultados. Después indica qué no deberías escribir.

<details><summary>Solución</summary>

El intervalo es 3,0 ± 3,92, de −0,92 a 6,92. Frase: «La diferencia estimada fue de 3,0 puntos (IC aproximado al 95 %: −0,92 a 6,92); los datos son compatibles tanto con ausencia de diferencia como con una mejora de casi 7 puntos». No debe escribirse «no hay efecto», porque el intervalo incluye efectos apreciables, ni «hay una mejora de 3 puntos» a secas, porque incluye el cero, ni «tendencia prometedora», que añade entusiasmo sin añadir evidencia.

</details>

**Ejercicio 3 (avanzado).** Recibes un expediente sin semilla, con un paso que dice «limpiar atípicos en la planilla», citas sin DOI y una sección de IA que solo dice «se usaron herramientas». Ordena cuatro solicitudes de revisión por gravedad y justifica.

<details><summary>Solución</summary>

(1) Regla de exclusión escrita y resultados con y sin ella: puede cambiar la conclusión sin dejar rastro. (2) Reemplazar el paso manual por código con semilla: sin eso nadie comprueba lo anterior. (3) Verificar que cada cita exista y sostenga su frase. (4) Detallar tareas asistidas y verificación humana. Otro orden es válido si argumenta por el daño posible a la conclusión y no por la facilidad del arreglo.

</details>

## Errores frecuentes

- **Presentar el piloto como hallazgo.** Ocurre porque la figura se ve igual con datos sintéticos que con reales. La etiqueta debe estar en título, resumen, tablas y figuras.
- **Ampliar el alcance hasta no terminar.** Integrar todos los bloques no significa usar todas las técnicas. Una pregunta pequeña cerrada vale más que una grande a medias.
- **Dejar la reejecución para el último día.** Es cuando aparecen rutas absolutas, dependencias ausentes y pasos manuales. Se prueba desde la primera semana.
- **Insinuar acreditación.** Llamar «tesis doctoral» al expediente atribuye una evaluación institucional que no ocurrió.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Coherencia | Piezas sueltas | Pregunta, diseño y conclusiones alineados | Documenta una revisión que obligó a cambiar el diseño |
| Trazabilidad | Bibliografía al final | Matriz afirmación-evidencia completa | Un tercero audita cinco afirmaciones sin ayuda |
| Reejecución | «Funciona en mi equipo» | Corre en entorno limpio con manifest | La reproduce otra persona e informa el resultado |
| Lenguaje | Causal sin respaldo | Verbos acordes a la evidencia | Incluye controles negativos y los interpreta bien |

## Fuentes de apoyo

- Kerr, N. L. (1998). *HARKing: Hypothesizing After the Results are Known*. Personality and Social Psychology Review. [DOI](https://doi.org/10.1207/s15327957pspr0203_4) — Sostiene la escala de lenguaje y la separación entre predecir y explicar después.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C. y Mellor, D. T. (2018). *The preregistration revolution*. PNAS. [DOI](https://doi.org/10.1073/pnas.1708274114) — Apoya el protocolo fechado; lee la distinción entre predicción y posdicción.
- Sandve, G. K., Nekrutenko, A., Taylor, J. y Hovig, E. (2013). *Ten Simple Rules for Reproducible Computational Research*. PLoS Computational Biology. [DOI](https://doi.org/10.1371/journal.pcbi.1003285) — Apoya la reejecución y el manifest; úsalo como lista de control del paquete.

## Para seguir

- [B16C03 — Auditoría final y evolución](../16-validacion-del-programa/B16C03-auditoria-final-y-evolucion.md): auditoría complementaria del recorrido.
- [B23C03 — Revisión editorial, defensa y respuesta a pares](../23-ingenieria-de-papers-asistida-por-ia/B23C03-revision-editorial-defensa-y-respuesta-a-pares.md): preparación de la defensa.
- [B27C03 — Empaquetado y depósito preparado](../27-laboratorio-autonomo-de-produccion-cientifica/B27C03-empaquetado-y-deposito-preparado.md): manifest y paquete final.
- Plantillas: [protocolo](../../templates/PROTOCOL.md), [evidencia](../../templates/EVIDENCE.md) y [defensa](../../templates/DEFENSE.md).

## Lecturas y fuentes de partida

- [Biblioteca del Congreso Nacional de Chile, DFL 2 de Educación, art. 54](https://www.bcn.cl/leychile/navegar?idNorma=1014974). Consulta la sección aplicable y registra su vigencia.
- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.
- [University of Cambridge, PhD under Special Regulations](https://www.cambridgestudents.cam.ac.uk/your-course/higher-degrees/phd-under-special-regulations). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B30C02 · Investigación continua y capital intelectual](B30C02-investigacion-continua-y-capital-intelectual.md) | [Bloque 30](README.md) · [Índice](../INDEX.md) | Fin del programa |
<!-- /nav -->
