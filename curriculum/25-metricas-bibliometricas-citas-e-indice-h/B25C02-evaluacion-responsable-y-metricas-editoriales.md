<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B25C01 · Citas, índice h y métricas básicas](B25C01-citas-indice-h-y-metricas-basicas.md) | [Bloque 25](README.md) · [Índice](../INDEX.md) | [B25C03 · Bibliometría, redes y sesgos →](B25C03-bibliometria-redes-y-sesgos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B25C02 — Evaluación responsable y métricas editoriales

Bloque: Métricas bibliométricas, citas e índice h. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Entender impacto, citación, altmetrics y límites. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Factor de impacto y métricas afines describen revistas según metodologías específicas; altmetrics observan atención en distintas plataformas; ninguna mide automáticamente rigor de un artículo.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un trabajo innovador en un campo pequeño puede recibir menos citas que uno rutinario en un campo amplio; atención puede incluir críticas.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Distribución de citas de diez artículos sintéticos, con la media de 20 muy por encima de la mediana de 2](../../assets/diagramas/clases/B25C02.svg)

## Caso de apertura

El comité de un instituto ficticio cierra una convocatoria para una plaza en ecología. El borrador de acta ya tiene ganador: la persona con dos artículos en revistas de factor de impacto superior a 15. En cuarto lugar aparece alguien que mantuvo durante seis años una serie de monitoreo de anfibios, publicó los datos abiertos con documentación ejemplar, tiene tres artículos en una revista regional y un informe que la autoridad ambiental usó para modificar un plan de manejo.

Una integrante pregunta algo incómodo: ¿alguien leyó los dos artículos? Nadie. El comité infirió la calidad de los trabajos a partir de un atributo de las revistas. Ahora debe decidir si mantiene el acta, que es rápida y fácil de defender ante terceros, o rehace la evaluación leyendo, que toma dos semanas y obliga a explicitar qué valora el instituto. Esta clase da las herramientas para la segunda opción, incluido cómo hacerla sin caer en la pura discrecionalidad.

## Conceptos clave en detalle

**Factor de impacto de revista.** Indicador calculado sobre una revista; en su versión clásica de dos años, divide las citas recibidas en un año a lo publicado en los dos años anteriores por el número de ítems considerados citables en esos dos años. *Definición operacional:* se reporta con proveedor, edición y ventana. *Contraejemplo:* «mi artículo tiene factor de impacto 12»; los artículos no tienen ese atributo.

**Métrica a nivel de artículo.** Indicador que se calcula sobre un documento concreto, como sus citas en una fuente y fecha. *Definición operacional:* su unidad es el documento. *Contraejemplo:* asignar a cada artículo la media de citas de su revista.

**Altmetría.** Conteo de huellas de atención en fuentes distintas de la citación académica tradicional, como prensa, documentos de políticas, redes o gestores de referencias. *Definición operacional:* se desagrega por fuente y se lee una muestra de menciones. *Contraejemplo:* presentar un puntaje agregado alto como aprobación cuando la mayoría de las menciones critica el trabajo.

**Falacia ecológica.** Atribuir a un individuo una propiedad del grupo al que pertenece. *Definición operacional:* la conclusión es sobre una unidad y la medición sobre otra que la contiene. *Contraejemplo:* comparar dos revistas por su distribución de citas para decidir dónde suscribirse es una inferencia al nivel correcto.

**Evaluación responsable.** Uso de indicadores subordinado a un propósito declarado, con transparencia, contexto y juicio experto. *Definición operacional:* antes de ver a los candidatos están escritos el propósito, los criterios, el papel de cada indicador y la vía de revisión. *Contraejemplo:* añadir la frase «se valorará cualitativamente» a un proceso que en la práctica ordena por impacto.

**Ley de Goodhart.** Idea de que una medida deja de ser buena medida cuando se convierte en objetivo. *Definición operacional:* se puede describir una conducta que mejora el indicador sin mejorar aquello que se quería medir. *Contraejemplo:* usar citas para estudiar históricamente un campo, sin consecuencias para quienes lo integran, genera mucho menos incentivo a alterarlas.

## Desarrollo

### Por qué la revista no informa sobre el artículo

El argumento central es distributivo. Las citas dentro de una revista se reparten de forma muy desigual: unos pocos artículos concentran una fracción grande y la mayoría queda por debajo de la media. Por eso la media de la revista predice mal las citas de un artículo cualquiera de ella, y menos aún su calidad. Seglen (1997) desarrolló esta crítica con detalle, y la Declaración DORA hace de ella su recomendación general: no usar métricas de revista como sustituto de la calidad de artículos individuales en decisiones de contratación, promoción o financiación.

### Qué puede responder cada fuente de evidencia

| Evidencia | Puede responder | No puede responder | Se corrompe por |
|---|---|---|---|
| Factor de impacto | Cuánto se cita en promedio a la revista | Calidad de un artículo o persona | Políticas editoriales orientadas al indicador |
| Citas del artículo | Cuánto se lo ha referido | Por qué, ni si es correcto | Autocita, intercambio de citas |
| Altmetría | Dónde generó atención | Valor de esa atención | Campañas, bots, polémica |
| Lectura experta | Calidad del argumento y del método | Influencia a largo plazo | Conflictos, prestigio, sesgos |
| Reproducción | Si el resultado se obtiene de nuevo | Si la pregunta importaba | Alcance limitado y costo |
| Uso documentado | Si sirvió a alguien para algo | Si debía usarse | Atribución exagerada |

### Diseñar la evaluación desde el propósito

```mermaid
flowchart TD
    A[Para que se evalua?] --> B[Criterios escritos antes de abrir expedientes]
    B --> C[Cada postulante elige 3 productos y explica su aporte]
    C --> D[Lectura por dos personas, por separado]
    D --> E[Indicadores solo como contexto, con fuente y fecha]
    E --> F[Discusion de discrepancias]
    F --> G[Acta con razones]
    G --> H[Apelacion y revision del propio proceso]
```

Limitar a tres o cinco productos resuelve a la vez la carga de lectura y el incentivo a multiplicar publicaciones. El formato de currículum narrativo va en la misma dirección, con el riesgo conocido de premiar a quien mejor escribe sobre sí mismo; por eso cada afirmación narrativa debe enlazar a algo verificable.

### Los límites del juicio experto

Criticar las métricas no convierte en bueno al comité. La lectura experta es cara, variable entre personas y permeable al prestigio de la institución, al género, al idioma y a las redes. Los contrapesos conocidos son criterios previos, lectura independiente antes de deliberar, declaración de conflictos, registro de razones y auditoría posterior de quién resulta seleccionado. El Manifiesto de Leiden (Hicks et al., 2015) formula diez principios que combinan ambas cautelas, entre ellos tener en cuenta la variación por campo y permitir a los evaluados verificar los datos. La coalición CoARA reúne a organizaciones que se han comprometido a reformar sus prácticas en esta línea.

## Ejemplo trabajado paso a paso

Revista sintética con diez artículos en la ventana de cálculo. Citas recibidas: 0, 0, 1, 1, 2, 2, 3, 4, 7, 180.

1. **Calcula la media.** Total: 200. Media: 200 / 10 = 20. En este mundo simplificado, la revista exhibiría un «impacto» de 20.
2. **Calcula la mediana.** Valores centrales, quinto y sexto: 2 y 2. Mediana: 2.
3. **Cuenta cuántos artículos alcanzan la media.** Uno de diez. Nueve están por debajo.
4. **Retira el artículo de 180.** Quedan 20 citas en nueve artículos: media 2,22. Un solo documento explicaba casi todo el indicador.
5. **Calcula su concentración.** 180 / 200 = 90 % de las citas.
6. **Simula la decisión.** Si un comité atribuye «20» al autor del artículo con 0 citas y al del artículo con 180, les asigna la misma calificación. La medición no distingue entre ellos.
7. **Construye la alternativa.** Para cada postulante se registra: el producto, qué pregunta responde, qué hizo la persona, qué se podría objetar, sus citas con fuente y fecha como contexto y el juicio razonado de dos lectores.
8. **Redacta el acta.** «Se valora el conjunto de datos de monitoreo por su documentación y su uso verificado en el plan de manejo. Los indicadores de revista no se consideraron».

## Qué sostiene la evidencia y qué no

Está bien sostenido que las distribuciones de citas dentro de revistas son asimétricas y que inferir la calidad de un artículo desde el factor de impacto es un error de nivel de análisis (Seglen, 1997). DORA y el Manifiesto de Leiden son documentos normativos influyentes; expresan recomendaciones razonadas y no son, por sí mismos, evidencia de que una reforma concreta mejore las decisiones.

No está demostrado que la evaluación cualitativa elimine sesgos, ni se conoce un procedimiento óptimo para todos los propósitos. Las políticas de agencias y universidades cambian, y firmar una declaración no garantiza aplicarla: cualquier afirmación sobre cómo evalúa hoy una institución requiere revisar su normativa vigente.

## Ejercicio guiado

Diseña evaluación equilibrada: revisión experta, transparencia, contribución, reproducibilidad, utilidad y métricas contextualizadas.

## Laboratorio aplicado

Analiza tres perfiles ficticios y rechaza rankings basados únicamente en citas o cantidad de papers.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Publicar en una revista de alto impacto prueba calidad individual?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B25C02.md).

## Producto de evaluación

Rúbrica responsable y comparación.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Indica la unidad de análisis de cada dato: (a) factor de impacto 6,1; (b) 34 citas en una base a 1 de marzo; (c) h = 12; (d) 5 menciones en documentos de políticas públicas.

<details><summary>Solución</summary>

(a) Una revista. (b) Un documento, en una fuente y fecha. (c) Un conjunto de trabajos, habitualmente de una persona. (d) Un documento o conjunto de documentos, según cómo se agregó; hay que preguntarlo. Identificar la unidad antes de concluir evita la mayoría de las falacias ecológicas.

</details>

**Intermedio.** Un artículo ficticio tiene 1.200 menciones en redes. Lees una muestra aleatoria de 60: 39 critican un error en su figura principal, 12 lo comparten sin comentario y 9 lo elogian. Redacta cómo lo reportarías en un informe de evaluación.

<details><summary>Solución</summary>

«El artículo generó atención considerable en redes (1.200 menciones, fuente y fecha). En una muestra aleatoria de 60 menciones, 39 (65 %) criticaban la figura principal, 12 (20 %) lo difundían sin valoración y 9 (15 %) lo elogiaban». Después viene lo importante: comprobar si la crítica es correcta, si hubo corrección y cómo respondió la autoría. La atención no entra como mérito; una respuesta diligente a un error sí puede entrar.

</details>

**Avanzado.** Escribe la regla de evaluación para un premio anual al mejor software de investigación de un departamento, de modo que no pueda ganarse maximizando descargas. Identifica cómo podría manipularse tu propia regla.

<details><summary>Solución</summary>

Regla posible: cada equipo presenta el software, un caso de uso por un grupo externo, instrucciones de instalación y una página sobre limitaciones. Dos personas de otros grupos lo instalan en una hora y reproducen un resultado. Se puntúan corrección, documentación, mantenibilidad y uso verificado; descargas y estrellas se informan sin puntuar. Manipulaciones previsibles: «grupos externos» amigos, documentación escrita para la prueba y abandonada después, limitaciones triviales. Contramedidas: declarar relaciones con el caso de uso, revisar actividad de mantenimiento de los doce meses previos y permitir que los evaluadores añadan limitaciones encontradas.

</details>

## Errores frecuentes

- **Trasladar el factor de impacto al artículo o a la persona.** Es la falacia ecológica en su forma más habitual.
- **Reemplazar una métrica por otra y llamarlo reforma.** Ordenar por altmetría reproduce el problema con un indicador más fácil de inflar.
- **Definir criterios después de conocer a los candidatos.** Permite elegir los criterios que ganan.
- **Deliberar antes de leer por separado.** La primera opinión expresada, sobre todo si es de quien tiene más poder, ancla al resto.
- **Ignorar productos que no son artículos.** Datos, software, protocolos e informes pueden ser la contribución principal.
- **Ocultar los datos a la persona evaluada.** Le impide detectar homónimos, trabajos faltantes o errores de la base.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Unidad de análisis | Mezcla revista y artículo | Las distingue | Detecta falacias ecológicas en documentos reales o ficticios |
| Propósito | Implícito | Escrito | Escrito antes y conectado con cada criterio |
| Uso de indicadores | Deciden solos | Contextualizan | Con fuente, fecha y modo de manipulación previsto |
| Juicio experto | Discrecional | Criterios y razones | Lectura independiente, conflictos y apelación |
| Diversidad de productos | Solo papers | Incluye datos o software | Define cómo verificar cada tipo |

## Fuentes de apoyo

- Seglen, P. O. (1997). *Why the impact factor of journals should not be used for evaluating research*. BMJ. [DOI](https://doi.org/10.1136/bmj.314.7079.497) — Sostiene la crítica distributiva al factor de impacto; lee la parte sobre asimetría de citas.
- Hicks, D., Wouters, P., Waltman, L., de Rijcke, S., y Rafols, I. (2015). *Bibliometrics: The Leiden Manifesto for research metrics*. Nature. [DOI](https://doi.org/10.1038/520429a) — Sostiene los principios de evaluación responsable; lee los diez principios.
- DORA. *San Francisco Declaration on Research Assessment*. [Sitio oficial](https://sfdora.org/read/) — Sostiene no usar métricas de revista para evaluar personas o artículos; lee la recomendación general.
- CoARA. *Coalition for Advancing Research Assessment*. [Sitio oficial](https://coara.eu/) — Iniciativa de reforma de la evaluación; lee sus compromisos y distingue adhesión de aplicación efectiva.

## Para seguir

- [B25C01 — Citas, índice h y métricas básicas](B25C01-citas-indice-h-y-metricas-basicas.md): el cálculo que conviene dominar antes.
- [B25C04 — Manipulación de métricas](B25C04-manipulacion-de-metricas.md): Goodhart en la práctica.
- [B24C02 — Evaluación por resultados y defensas](../24-reconocimiento-academico-basado-en-contribuciones/B24C02-evaluacion-por-resultados-y-defensas.md): umbrales, calibración y apelación.
- [Solución orientativa de esta clase](../../solutions/B25C02.md): ábrela solo después de tu intento.

## Lecturas y fuentes de partida

- [San Francisco Declaration on Research Assessment](https://sfdora.org/read/). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B25C01 · Citas, índice h y métricas básicas](B25C01-citas-indice-h-y-metricas-basicas.md) | [Bloque 25](README.md) · [Índice](../INDEX.md) | [B25C03 · Bibliometría, redes y sesgos →](B25C03-bibliometria-redes-y-sesgos.md) |
<!-- /nav -->
