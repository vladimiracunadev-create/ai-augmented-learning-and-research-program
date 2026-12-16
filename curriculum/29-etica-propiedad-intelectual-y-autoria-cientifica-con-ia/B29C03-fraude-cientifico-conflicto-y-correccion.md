<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B29C02 · Licencias, derechos, privacidad y permisos](B29C02-licencias-derechos-privacidad-y-permisos.md) | [Bloque 29](README.md) · [Índice](../INDEX.md) | [B29C04 · Retractaciones y corrección del registro →](B29C04-retractaciones-y-correccion-del-registro.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B29C03 — Fraude científico, conflicto y corrección

Bloque: Ética, propiedad intelectual y autoría científica con IA. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Reconocer fabricación, falsificación, plagio y sesgos. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Fabricación: inventar datos; falsificación: manipular registros de manera engañosa; plagio: atribuirse obra ajena; conflicto: interés que pueda influir en juicio.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Una IA inventa valores de p y citas; deben retirarse, volver al análisis real y documentar la rectificación. Un caso simulado debe identificarse siempre.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Diferencia entre grupos con todos los controles (6 puntos) y tras excluir a nueve (14 puntos)](../../assets/diagramas/clases/B29C03.svg)

## Caso de apertura

Faltan seis días para enviar un artículo (caso ficticio). Reejecutas el análisis y la mejora del resumen, 14 puntos, se vuelve 6: tu compañera excluyó a nueve controles de puntaje alto «porque no parecían haberse esforzado», sin que conste en el protocolo ni en el manuscrito. Ella dice que no inventó nada. El investigador principal propone enviar y «arreglarlo en revisiones». Tu beca depende de esta publicación.

No sabes si hubo intención. Sí sabes que el texto induce a creer algo que los datos completos no sostienen, y debes decidir qué preservar, a quién informar y qué no afirmar sobre ella.

## Conceptos clave en detalle

**Fabricación.** Crear datos, resultados o registros que no existieron y presentarlos como obtenidos. *Definición operacional:* no hay fuente primaria, ejecución ni observación que respalde el valor reportado. *Contraejemplo:* un conjunto sintético rotulado como sintético en cada lugar donde aparece no es fabricación: no se presenta como observado.

**Falsificación.** Alterar, omitir o manipular materiales, procesos o registros de modo que la investigación quede representada de forma engañosa. *Definición operacional:* existe un registro real, existe una transformación y la combinación de transformación y silencio cambia lo que el lector concluiría. *Contraejemplo:* excluir a participantes según una regla escrita antes de ver los resultados, reportando cuántos y con qué efecto, no lo es.

**Plagio.** Presentar como propios texto, ideas, código o resultados ajenos. *Definición operacional:* un lector atribuiría a los autores algo cuyo origen es otro y que no está reconocido. *Contraejemplo:* reutilizar una definición estándar citando la fuente y marcando lo textual no es plagio. Un detector de similitud no decide: un porcentaje alto puede deberse a la bibliografía y uno bajo puede esconder una idea robada.

**Sesgo.** Desviación sistemática del diseño, la medición, el análisis o el reporte respecto de lo que se quería estimar. *Definición operacional:* puedes nombrar el mecanismo y la dirección probable del error. *Contraejemplo:* un resultado impreciso por muestra pequeña, sin dirección sistemática, es incertidumbre; llamarlo sesgo confunde dos problemas con remedios distintos.

**Conflicto de interés.** Situación en la que un interés secundario podría influir, o parecer razonablemente que influye, en un juicio profesional. *Definición operacional:* un lector informado querría conocer la relación antes de ponderar la conclusión. *Contraejemplo:* tener un conflicto declarado no prueba conducta indebida; no tenerlo tampoco prueba su ausencia.

## Desarrollo

### Tres preguntas que no deben mezclarse

Ante una anomalía hay tres preguntas, con responsables y estándares de prueba distintos:

| Pregunta | Quién puede contestarla | Qué se necesita |
|---|---|---|
| ¿El resultado es correcto? | El equipo y cualquier revisor competente | Datos, código, protocolo, reejecución |
| ¿El registro publicado debe cambiar? | Autores y editores | El tamaño del efecto sobre las conclusiones |
| ¿Alguien actuó de mala fe? | La instancia institucional competente | Debido proceso, testimonios, evidencia de intención y contexto |

Mezclarlas produce dos daños opuestos. Si se exige probar intención antes de corregir, un resultado falso sigue circulando durante años. Si se infiere intención desde la sola anomalía, se acusa a alguien por lo que pudo ser un error de unión de tablas. La regla práctica: **corrige el registro con la evidencia disponible y deja la atribución de culpa a quien tiene mandato para establecerla.**

### La zona gris: grados de libertad del analista

Entre inventar datos y trabajar impecablemente hay un territorio amplio: probar varias variables de resultado, detener la recolección cuando aparece significación, añadir covariables después de mirar, excluir atípicos con un criterio elegido a posteriori. Simmons, Nelson y Simonsohn (2011) mostraron que combinar decisiones flexibles de ese tipo, sin reportarlas, puede elevar mucho la probabilidad de obtener un falso positivo. El remedio es de proceso: reglas fijadas antes, desviaciones reportadas y análisis con y sin cada decisión discutible.

### Protocolo ante una sospecha

La secuencia es: preservar, describir hechos, pedir explicación, corregir o reportar la desviación y, si no hay explicación verificable, acudir a la instancia de integridad. Si quien debería recibir el reporte es parte del problema, se acude directamente a una instancia independiente.

## Ejemplo trabajado paso a paso

Se reconstruye la diferencia del caso de apertura con **datos ficticios**.

1. **Congelar.** Se etiqueta el estado actual del repositorio y se calcula el hash del archivo crudo antes de tocar nada.
2. **Establecer el análisis de protocolo.** Grupo de intervención: 40 personas, media 74. Grupo de control completo: 40 personas, media 68. Diferencia: 74 − 68 = **6 puntos**.
3. **Reproducir la cifra reportada.** El manuscrito usa 31 controles con media 60. Diferencia: 74 − 60 = **14 puntos**. La cifra se reproduce exactamente tras excluir a nueve personas.
4. **Comprobar la coherencia.** El total de puntos del control completo es 40 × 68 = 2.720; el de los 31 retenidos, 31 × 60 = 1.860. Los nueve excluidos suman 860, con media 860 / 9 ≈ **95,6**. Se excluyó, precisamente, a quienes más contradecían la hipótesis.
5. **Cuantificar la dependencia.** De los 14 puntos reportados, 8 aparecen solo por la exclusión: 8 / 14 ≈ **57 %** del efecto anunciado depende de una decisión no reportada.
6. **Clasificar lo que se sabe.** Hecho: exclusión posterior, unilateral, no declarada y favorable a la hipótesis. No establecido: la intención. Posible calificación: falsificación por omisión selectiva, a determinar por la instancia competente.
7. **Actuar sobre el registro.** No se envía. Se informa por escrito a todos los autores; si la respuesta es enviar igual, se consulta a la oficina de integridad.
8. **Redactar el resultado sostenible.** «Con todos los participantes asignados (n = 80), la diferencia media fue de 6 puntos [intervalo por calcular]. Un análisis posterior que excluye a nueve controles eleva la diferencia a 14 puntos; esa exclusión no estaba prevista y no se usa para las conclusiones».

## Qué sostiene la evidencia y qué no

**Sostiene** que la conducta indebida no es anecdótica: hay científicos que la admiten en encuestas (Fanelli, 2009) y en el corpus biomédico de Fang, Steen y Casadevall (2012) la mayoría de las retractaciones se atribuía a ella.

**No sostiene** ninguna tasa real de prevalencia, que una anomalía estadística pruebe fraude ni que una retractación implique mala fe.

## Ejercicio guiado

Audita un manuscrito ficticio con datos faltantes, referencias pendientes y declaración incompleta. Propón registro de corrección y revisión externa.

## Laboratorio aplicado

Redacta una corrección transparente de una conclusión no sostenida; registra versión y no borres historial para ocultar el error.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Un error honesto y corregido es equivalente a fabricar datos deliberadamente?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B29C03.md).

## Producto de evaluación

Auditoría de integridad y plan de corrección.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica con la información dada, y marca «indeterminado» cuando falte algo: (a) un autor escribe en una tabla la respuesta de 30 encuestas que nunca aplicó; (b) un párrafo de la introducción coincide literalmente con un artículo ajeno, sin comillas ni cita; (c) una figura tiene el eje Y rotulado en miligramos cuando los datos están en gramos.

<details><summary>Solución</summary>

(a) Fabricación: no existió la observación. (b) Compatible con plagio de texto; se preservan ambas versiones y se pide explicación, porque la calificación formal corresponde a la instancia competente. (c) Indeterminado en cuanto a conducta y, con lo descrito, compatible con un error de rotulado. Se corrige sin importar la causa.

</details>

**Ejercicio 2 (intermedio).** En un estudio ficticio, el grupo de intervención tiene media 52. El control tiene 25 personas con media 50. Tras excluir a 5 controles, la diferencia reportada sube a 7 puntos. Calcula la media de los 20 retenidos y la de los 5 excluidos, y di qué pedirías a los autores.

<details><summary>Solución</summary>

Si la diferencia reportada es 7, la media de los retenidos es 52 − 7 = 45. Total del control completo: 25 × 50 = 1.250. Total retenido: 20 × 45 = 900. Los excluidos suman 350, con media 70. Con todos, la diferencia es 2 puntos; 5 de los 7 reportados dependen de la exclusión. Se pide: la regla de exclusión y su fecha, quién la aplicó y si conocía los resultados, si se aplicó igual al grupo de intervención y el análisis con todos los asignados. No se pide «confesar»: se pide evidencia.

</details>

**Ejercicio 3 (avanzado).** Descubres que un preprint tuyo, ya citado, contiene dos referencias inexistentes generadas por un asistente y aceptadas sin verificar. Ninguna sostiene el resultado principal, pero una era la única fuente de una afirmación de la discusión. Redacta la nota de versión en menos de 120 palabras.

<details><summary>Solución</summary>

Ejemplo: «Versión 2 (fecha). La versión 1 incluía las referencias 14 y 27, que no existen: fueron propuestas por un asistente de IA y no las verificamos antes de publicar. Lo detectamos al resolver los DOI. Eliminamos ambas. La referencia 14 tenía función contextual y se sustituye por [fuente comprobada]. La 27 era el único respaldo de la afirmación sobre uso en secundaria; retiramos esa afirmación. Los datos, el análisis y el resultado principal no cambian. Hemos revisado las referencias restantes; el registro de la revisión está en [ubicación]. La responsabilidad es de los autores». Contiene sujeto, causa, alcance, lo que no cambia y evidencia, y no traslada la culpa a la herramienta.

</details>

## Errores frecuentes

- **Alterar la evidencia al intentar arreglarla.** Sobrescribir el archivo problemático destruye la posibilidad de saber qué ocurrió. Primero se preserva.
- **Acusar antes de describir.** «Falsificaste» cierra la conversación y puede ser falso; «faltan nueve filas entre estas dos versiones» se puede verificar.
- **Suponer que números reales implican análisis honesto.** La selección no reportada de datos verdaderos puede producir una conclusión falsa.
- **Corregir en silencio.** Reemplazar un PDF sin nota deja a quienes citaron la versión anterior trabajando sobre un resultado retirado sin saberlo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Clasificación | Todo es «fraude» o todo es «error» | Distingue fabricación, falsificación, plagio y sesgo | Declara qué queda indeterminado y qué lo resolvería |
| Preservación | Modifica antes de documentar | Conserva originales y versiones | Cadena verificable con hashes y fechas |
| Análisis del impacto | Intuición | Recalcula con y sin la decisión discutida | Separa efecto sobre cada conclusión |
| Debido proceso | Acusa o encubre | Describe hechos y usa la vía prevista | Considera protección de quien reporta y de quien es señalado |

## Fuentes de apoyo

- Fanelli, D. (2009). *How Many Scientists Fabricate and Falsify Research? A Systematic Review and Meta-Analysis of Survey Data*. PLoS ONE. [DOI](https://doi.org/10.1371/journal.pone.0005738) — Sostiene la discusión de prevalencia; lee también sus limitaciones sobre autorreporte.
- Fang, F. C., Steen, R. G. y Casadevall, A. (2012). *Misconduct accounts for the majority of retracted scientific publications*. PNAS. [DOI](https://doi.org/10.1073/pnas.1212247109) — Relaciona retractaciones con sus causas; atiende a qué corpus se analizó.
- Simmons, J. P., Nelson, L. D. y Simonsohn, U. (2011). *False-Positive Psychology*. Psychological Science. [DOI](https://doi.org/10.1177/0956797611417632) — Sostiene la sección sobre grados de libertad del analista; lee las simulaciones.

## Para seguir

- [B26C01 — Estudio de la ciencia y reproducibilidad](../26-metaciencia-y-transformacion-del-sistema-academico/B26C01-estudio-de-la-ciencia-y-reproducibilidad.md).
- [B27C02 — Laboratorio de citas y fuentes verificables](../27-laboratorio-autonomo-de-produccion-cientifica/B27C02-laboratorio-de-citas-y-fuentes-verificables.md).

## Lecturas y fuentes de partida

- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.
- [UNESCO, Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B29C02 · Licencias, derechos, privacidad y permisos](B29C02-licencias-derechos-privacidad-y-permisos.md) | [Bloque 29](README.md) · [Índice](../INDEX.md) | [B29C04 · Retractaciones y corrección del registro →](B29C04-retractaciones-y-correccion-del-registro.md) |
<!-- /nav -->
