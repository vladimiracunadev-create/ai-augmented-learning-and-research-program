<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B21C01 · Preprint servers y requisitos](B21C01-preprint-servers-y-requisitos.md) | [Bloque 21](README.md) · [Índice](../INDEX.md) | [B21C03 · Archivos, buscadores e infraestructura →](B21C03-archivos-buscadores-e-infraestructura.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B21C02 — Revistas, editoriales, congresos e índices

Bloque: Ecosistema mundial de publicación científica. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Evaluar un canal de publicación y detectar prácticas engañosas. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Revista: publicación periódica con políticas propias; congreso: evento académico que puede publicar actas; APC: cargo por publicar cuando corresponde. Índice bibliográfico no es editorial.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Una revista de acceso abierto puede cobrar o no APC; una revista por suscripción puede ofrecer acceso abierto opcional. El cobro o ausencia de cobro no prueba calidad.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Comparación del costo posible de dos canales frente a un presupuesto de 1.500 USD](../../assets/diagramas/clases/B21C02.svg)

## Caso de apertura

Un lunes llegan a Pablo tres correos sobre el mismo manuscrito (todos ficticios). El primero invita a enviar a una revista de acceso abierto con un cargo de 1.900 USD publicado en su web y exenciones descritas. El segundo promete aceptación en 72 horas por 450 USD «si confirma antes del viernes» y usa el nombre de una revista conocida con un dominio ligeramente distinto. El tercero es de un taller de un congreso regional, sin cargo por actas, que exige que un autor se inscriba y asista: inscripción, pasajes y alojamiento suman unos 1.350 USD.

Su jefa le dice: «manda al más barato». Pero el más barato es el que más señales de fraude tiene, el que «no cobra» cuesta más de mil dólares y el caro podría ser perfectamente legítimo. Pablo debe recomendar un canal antes del viernes sin dejar que sea el viernes quien decida.

## Conceptos clave en detalle

**1. Revista.** Publicación seriada con alcance, equipo editorial y políticas propias. *Definición operacional:* puedes identificar quién decide, cómo se revisa, qué se cobra y cómo se corrige. *Contraejemplo:* una web que acumula PDF con un ISSN en el pie, sin personas responsables localizables.

**2. Editorial.** Organización que publica y opera revistas o actas. *Definición operacional:* figura como responsable en contratos, políticas y facturación. *Contraejemplo:* una base bibliográfica que indexa la revista no la publica.

**3. Congreso con actas.** Evento que selecciona contribuciones y puede publicarlas. *Definición operacional:* hay convocatoria, comité de programa, proceso de selección y un destino concreto para las actas, verificable en ediciones anteriores. *Contraejemplo:* un seminario por invitación cuyas diapositivas se suben a una web.

**4. APC.** Cargo asociado a publicar un artículo, habitual en parte del acceso abierto. *Definición operacional:* importe, moneda, momento de cobro, impuestos y exenciones declarados antes del envío. *Contraejemplo:* una inscripción a un congreso es un costo del canal, pero no es un APC.

**5. Índice bibliográfico.** Servicio que selecciona y registra publicaciones según criterios propios. *Definición operacional:* la cobertura se comprueba buscando en el propio índice, por ISSN y por fechas. *Contraejemplo:* un logotipo de «indexada en» en la web de la revista.

## Desarrollo

### Cuatro ejes independientes

La confusión habitual es colapsar en un solo eje (bueno/malo) cosas que varían por separado: **modelo económico** (quién paga), **modelo de acceso** (quién puede leer), **proceso de evaluación** (quién juzga el contenido y cómo) y **visibilidad** (dónde se encuentra). Existen revistas abiertas sin APC sostenidas por universidades o sociedades, revistas de suscripción con opción abierta de pago y canales indexados con procesos débiles. Para decidir, puntúa cada eje por separado.

### Verificar en dirección contraria

Todo dato que el canal afirma sobre sí mismo se comprueba desde fuera.

```mermaid
flowchart LR
    A[La web dice: indexada en X] --> B[Buscar el ISSN en X]
    C[Dice: editora es la Dra. Y] --> D[Buscar la página institucional de Y]
    E[Correo dice: somos la revista Z] --> F[Entrar a Z por una vía independiente]
    G[Dice: miembro de la asociación W] --> H[Consultar el listado de W]
```

La regla operativa es no usar nunca el enlace que viene en el mensaje sospechoso. Iniciativas como Think. Check. Submit. ofrecen listas de preguntas para revistas, y DOAJ mantiene un directorio de revistas de acceso abierto. Estar o no en una lista es un dato, no un veredicto.

### Congresos y actas

En varias áreas, sobre todo en computación, ciertos congresos son canales principales; en otras, un resumen en un congreso apenas cuenta como publicación. Revisa cuatro cosas: comité de programa real, actas anteriores localizables, política sobre presentar versiones extendidas en revista y costo total incluyendo viaje, visado y asistencia obligatoria.

### Plazos, licencias y lo que no se promete

Ningún canal serio puede garantizar aceptación antes de evaluar. Los tiempos publicados suelen ser medianas o aspiraciones: pregunta a qué etapa se refieren. Lee además el acuerdo de publicación: cesión o licencia, derecho a depositar el manuscrito aceptado, embargos y condiciones de reutilización. Lo que no se negocia antes de firmar rara vez se negocia después.

## Ejemplo trabajado paso a paso

Pablo compara los tres mensajes. Cifras **ficticias**.

1. **Verifica identidad.** El correo 2 viene de un dominio que no coincide con el de la revista localizada por vía independiente. Se descarta y se avisa a la revista real; no entra en la comparación.
2. **Calcula costo total del canal 1.** APC 1.900 USD; la web ofrece 50 % de exención para su categoría, sujeta a aprobación. Escenario sin exención: 1.900. Con exención: 950.
3. **Calcula costo total del canal 3.** Inscripción 400, pasajes 600, alojamiento 350: 1.350 USD.
4. **Calcula el valor esperado del cargo 1** si estima, sin más base que su juicio, 60 % de probabilidad de obtener la exención: 0,6·950 + 0,4·1.900 = 1.330 USD.
5. **Contrasta con el presupuesto.** Tiene 1.500. El valor esperado cabe, pero el peor caso (1.900) lo excede en 400. Decidir por el promedio lo expondría a no poder pagar tras ser aceptado.
6. **Puntúa los otros ejes.** Canal 1: proceso descrito e indexación confirmada por ISSN. Canal 3: comité identificable y actas de tres ediciones localizadas.
7. **Formula la recomendación.** Enviar al canal 3, cuyo peor caso (1.350) cabe en el presupuesto, o al canal 1 solo si la exención se confirma por escrito antes del envío.
8. **Deja registro.** Fecha, capturas de políticas, consultas realizadas y condición que cambiaría la recomendación.

## Qué sostiene la evidencia y qué no

**Se sostiene:** que existe un mercado de revistas que cobran sin prestar los servicios editoriales que anuncian, documentado por Shen y Björk (2015), y que su definición es disputada, como muestran Grudniewicz et al. (2019).

**Se sostiene con matices:** que la indexación en servicios selectivos reduce el riesgo. Lo reduce, pero la cobertura tiene sesgos de idioma, región y disciplina, y hay revistas legítimas fuera.

**No se sostiene:** que el precio, la velocidad, el país o la juventud de una revista permitan por sí solos inferir su calidad.

**Queda abierto:** cómo financiar la publicación abierta sin trasladar la barrera de los lectores a los autores sin recursos.

## Ejercicio guiado

Investiga tres revistas o congresos pertinentes, contrastando comité, revisión, tiempos no garantizados, cargos, licencias, alcances e indexación.

## Laboratorio aplicado

Audita mensajes de invitación ficticios: urgencia, aceptación garantizada, tarifas ocultas y suplantación; verifica mediante portal oficial.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Toda revista con APC es depredadora?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B21C02.md).

## Producto de evaluación

Ficha de elección y señales de riesgo.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Ubica cada dato en su eje (economía, acceso, evaluación o visibilidad): (a) «dos informes a doble ciego»; (b) «sin cargo para autores»; (c) «aparece al buscar su ISSN en un índice»; (d) «artículos legibles sin suscripción».

<details><summary>Solución</summary>

(a) Evaluación; (b) economía; (c) visibilidad; (d) acceso. Observa que (b) y (d) pueden darse juntos o por separado: es la razón para no fusionar ambos ejes.

</details>

**Ejercicio 2 (intermedio).** Un canal cobra 1.200 USD y ofrece exención total con probabilidad que estimas en 30 %. Otro cobra 900 sin exenciones. Tu presupuesto máximo es 1.000. Calcula el costo esperado de cada uno y decide.

<details><summary>Solución</summary>

Primero: 0,7·1.200 + 0,3·0 = 840 USD esperados. Segundo: 900 ciertos. El primero es menor en promedio, pero con probabilidad 70 % excede el presupuesto. Sin exención confirmada por escrito, se elige el segundo. Si la exención se resolviera antes de enviar, convendría solicitarla primero y decidir después.

</details>

**Ejercicio 3 (avanzado).** Escribe un protocolo de diez minutos para que cualquier integrante de tu equipo procese una invitación a publicar recibida por correo, con criterio de escalamiento.

<details><summary>Solución</summary>

Un protocolo válido: (1) no pulsar enlaces ni abrir adjuntos; (2) localizar el canal por vía independiente; (3) comparar dominio; (4) buscar ISSN en el índice que dice tener; (5) localizar política de revisión y de cargos; (6) comprobar una persona del comité en su página institucional; (7) leer dos artículos recientes dentro del alcance; (8) registrar hallazgos con fecha; (9) escalar a biblioteca o a una persona responsable si hay suplantación, pago previo, plazo coercitivo o datos que no se pueden verificar; (10) nadie paga ni firma dentro de esos diez minutos. El último paso separa verificación de compromiso.

</details>

## Errores frecuentes

- **Verificar con los enlaces del propio mensaje.** En una suplantación, confirman el engaño.
- **Comparar APC contra «gratis» sin costear el viaje o la inscripción.** Se compara costo total del canal.
- **Presupuestar con el costo esperado.** El cargo llega entero; comprueba el peor caso.
- **Tratar una lista como oráculo.** Toda lista tiene fecha, criterio y errores en ambos sentidos.
- **Elegir el canal después de escribir.** Alcance, extensión y política de datos condicionan el manuscrito; conviene decidirlos antes.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Pertinencia | Canales al azar | Tres canales dentro del alcance | Justifica con artículos recientes comparables |
| Verificación | Afirmaciones del canal | Contraste externo de identidad e indexación | Evidencia archivada con fecha |
| Costos | Solo APC | Costo total y exenciones | Peor caso y fuente de financiación |
| Evaluación editorial | «Tiene revisión» | Proceso descrito | Distingue lo declarado de lo comprobado |
| Recomendación | Sin condición | Argumentada | Incluye qué hecho la revertiría |

## Fuentes de apoyo

- Grudniewicz et al. (2019). *Predatory journals: no definition, no defence*. Nature. [doi:10.1038/d41586-019-03759-y](https://doi.org/10.1038/d41586-019-03759-y) — Sostiene qué se entiende por revista depredadora y por qué se disputa.
- Shen y Björk (2015). *'Predatory' open access: a longitudinal study of article volumes and market characteristics*. BMC Medicine. [doi:10.1186/s12916-015-0469-2](https://doi.org/10.1186/s12916-015-0469-2) — Evidencia sobre la existencia y escala de ese mercado.
- Think. Check. Submit. [Sitio oficial](https://thinkchecksubmit.org/) — Lista pública de preguntas para evaluar un canal antes de enviar.

## Para seguir

- [B21C04 — Revistas y congresos depredadores](B21C04-revistas-y-congresos-depredadores.md): el protocolo completo ante un canal engañoso.
- [B21C03 — Archivos, buscadores e infraestructura](B21C03-archivos-buscadores-e-infraestructura.md): cómo se comprueban identificadores e indexación.
- [B25C02 — Evaluación responsable y métricas editoriales](../25-metricas-bibliometricas-citas-e-indice-h/B25C02-evaluacion-responsable-y-metricas-editoriales.md): qué dicen y qué no las métricas de una revista.

## Lecturas y fuentes de partida

- [Directory of Open Access Journals](https://doaj.org/). Consulta la sección aplicable y registra su vigencia.
- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B21C01 · Preprint servers y requisitos](B21C01-preprint-servers-y-requisitos.md) | [Bloque 21](README.md) · [Índice](../INDEX.md) | [B21C03 · Archivos, buscadores e infraestructura →](B21C03-archivos-buscadores-e-infraestructura.md) |
<!-- /nav -->
