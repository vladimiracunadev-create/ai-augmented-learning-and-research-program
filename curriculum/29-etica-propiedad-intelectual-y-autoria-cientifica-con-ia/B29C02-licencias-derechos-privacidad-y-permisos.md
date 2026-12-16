<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B29C01 · Autoría y roles de contribución](B29C01-autoria-y-roles-de-contribucion.md) | [Bloque 29](README.md) · [Índice](../INDEX.md) | [B29C03 · Fraude científico, conflicto y corrección →](B29C03-fraude-cientifico-conflicto-y-correccion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B29C02 — Licencias, derechos, privacidad y permisos

Bloque: Ética, propiedad intelectual y autoría científica con IA. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Compartir contenido respetando derechos y restricciones. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Licencia: autorización de usos definidos; propiedad intelectual: derechos regulados según jurisdicción; datos personales requieren tratamiento adecuado. Acceso abierto no equivale a dominio público.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Una licencia MIT para código no obliga a aplicar MIT a datos ajenos ni autoriza incorporar textos protegidos de artículos. Puede haber licencias distintas por componente.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Cálculo de k-anonimato sobre 12 tickets sintéticos antes y después de generalizar o suprimir](../../assets/diagramas/clases/B29C02.svg)

## Caso de apertura

Quieres depositar «todo en abierto» el lunes (caso ficticio). Tu carpeta tiene scripts propios, una librería GPL copiada como fuente, 18.000 tickets cedidos por una universidad para uso interno, una figura ajena retocada y una tabla de festivos sin licencia. Los tickets no tienen nombres, pero conservan facultad, cargo, fecha y texto libre. Un colega te dice: «está anonimizado, súbelo».

No hay una respuesta única para la carpeta: algunas piezas pueden salir hoy, otras con condiciones y una puede causar un daño que no se revierte borrando el depósito.

## Conceptos clave en detalle

**Licencia.** Permiso otorgado por quien puede otorgarlo, con condiciones. *Definición operacional:* existe un texto identificable, aplicable a esa pieza y a esa versión, emitido por el titular, que autoriza el uso concreto que planeas. *Contraejemplo:* un repositorio público sin archivo de licencia es visible, pero la visibilidad no te concede permiso general de redistribución.

**Acceso abierto frente a dominio público.** El primero describe que se puede leer sin pagar y, según su licencia, reutilizar; el segundo, que no subsisten derechos patrimoniales exclusivos. *Definición operacional:* para acceso abierto registras la licencia; para dominio público registras la razón jurídica. *Contraejemplo:* un artículo CC BY-NC-ND se lee gratis y no permite publicar una versión modificada ni explotarla comercialmente.

**Dato personal.** Información sobre una persona identificada o identificable. *Definición operacional:* la pregunta no es si hay nombre, sino si alguien con información razonablemente disponible puede volver a señalar a la persona. *Contraejemplo:* «jefa de laboratorio de la facultad X, martes 3 a las 23:40» puede identificar a una sola persona sin contener ningún nombre.

**Seudonimización frente a anonimización.** Seudonimizar reemplaza identificadores y mantiene una vía de reidentificación; anonimizar pretende eliminarla. *Definición operacional:* si existe una tabla, una clave o una combinación de columnas que permite volver, los datos no están anonimizados. *Contraejemplo:* aplicar un hash sin secreto a un RUT no anonimiza, porque el espacio de valores posibles se puede recorrer.

## Desarrollo

### Cuatro capas que se evalúan por separado

Sobre cada archivo pueden superponerse cuatro capas independientes: derechos de autor, obligaciones contractuales, protección de datos personales y compromisos éticos (lo que se dijo a los participantes o lo que aprobó un comité). Una pieza debe pasar **todas** las capas que le apliquen. Una licencia abierta impecable no cura un problema de privacidad, y un consentimiento perfecto no te da derechos sobre la figura de otra persona.

### Familias de licencias y sus obligaciones

| Pieza | Opciones habituales | Qué te obliga a mirar |
|---|---|---|
| Código propio | Permisivas (MIT, BSD, Apache 2.0) o copyleft (GPL) | Compatibilidad con lo que incorporas y avisos que debes conservar |
| Texto y figuras propias | CC BY, CC BY-SA, variantes NC o ND | Lo que ya cediste a una editorial y lo que exige el financiador |
| Datos propios sin personas | CC0, CC BY, ODbL | Si la atribución encadenada es practicable para quien combine fuentes |
| Material ajeno | La que fije su titular | Versión exacta, atribución requerida, si se permiten derivados |
| Datos personales | Ninguna licencia resuelve la privacidad | Base de uso, minimización, acceso controlado |

La tabla orienta, no decide. La compatibilidad entre licencias de software, por ejemplo, depende de cómo se combinan y distribuyen los componentes; incluir código GPL dentro de tu distribución puede imponer condiciones sobre el conjunto. Ante una decisión con consecuencias, se consulta a la oficina jurídica o de transferencia.

### Privacidad por combinación

Atributos inocuos pueden identificar al combinarse. Sweeney (2002) formalizó el k-anonimato: cada combinación de cuasi identificadores que aparece debe ser compartida por al menos k registros. Sirve como alarma y no como certificado: no ve el texto libre ni protege un atributo sensible que todo el grupo comparte.

## Ejemplo trabajado paso a paso

Se revisa el riesgo de combinación en una muestra **sintética** de 12 tickets, antes de discutir un depósito.

1. **Elegir cuasi identificadores.** Facultad y cargo, porque un tercero podría conocerlos.
2. **Contar combinaciones.** La muestra sintética contiene: (Ingeniería, estudiante) 5; (Ingeniería, académico) 3; (Medicina, estudiante) 3; (Medicina, jefatura) 1. Suma: 12.
3. **Calcular k.** El grupo más pequeño tiene 1 registro, de modo que k = 1. Hay 1 de 12 registros únicos, un 8,3 %.
4. **Generalizar.** Se agrupan «académico» y «jefatura» como «personal». Quedan: (Ingeniería, estudiante) 5; (Ingeniería, personal) 3; (Medicina, estudiante) 3; (Medicina, personal) 1. Todavía k = 1: la generalización no tocó el problema.
5. **Generalizar de nuevo o suprimir.** Opción A: eliminar facultad. Quedan estudiante 8 y personal 4, k = 4, pero se pierde la comparación entre facultades. Opción B: suprimir el registro único. Quedan 11 registros en grupos de 5, 3 y 3, k = 3, con sesgo en Medicina.
6. **Elegir según la pregunta.** Si el estudio compara facultades, la opción A lo destruye; si compara estudiantes con personal, la opción A sirve.
7. **Mirar lo que k no ve.** El texto libre sigue ahí y puede decir «soy la única oncóloga del piso 4». Se excluye la columna completa.
8. **Volver a las otras capas.** Aunque la tabla quedara en k = 4, el acuerdo con la universidad era de uso interno. **Decisión:** no se depositan los datos; se publican el código propio, un generador de datos sintéticos, el diccionario de variables y una declaración de acceso, y se consulta a la universidad por un régimen de acceso controlado.
9. **Cerrar la carpeta.** Festivos sin licencia: se sustituyen por una fuente con licencia explícita. Figura ajena retocada: se reemplaza por una propia. Citas textuales: se revisa extensión, necesidad y atribución. Librería GPL: se consulta antes de distribuirla o se declara como dependencia a instalar, verificando qué implica esa forma de uso.

## Qué sostiene la evidencia y qué no

**Sostiene** que eliminar nombres no basta para impedir la reidentificación (Sweeney, 2002) y que la falta de licencia clara obstaculiza reutilizar código y datos científicos (Stodden, 2009; Morin, Urban y Sliz, 2012).

**No sostiene** que exista un k seguro en general ni que cumplir el formulario de un repositorio equivalga a cumplir la ley. Nada en esta clase es asesoría legal.

## Ejercicio guiado

Crea inventario de código, datos, gráficos y citas, con titular, licencia y permiso. Consulta normas oficiales si dudas; solicita asesoría para decisiones legales concretas.

## Laboratorio aplicado

Detecta un archivo con licencia desconocida y exclúyelo del paquete hasta resolver. No publiques información sensible ni datos sin autorización.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Si un artículo está accesible por internet puedo copiarlo íntegramente?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B29C02.md).

## Producto de evaluación

Matriz de licencias y decisión de publicación.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Para cada situación indica si puedes incluir la pieza hoy en un paquete público y qué falta: (a) una fotografía tomada por ti de un montaje de laboratorio vacío, sin acuerdos que la restrinjan; (b) una función copiada de un repositorio público sin archivo de licencia; (c) una figura de un artículo publicado con CC BY 4.0, sin modificar.

<details><summary>Solución</summary>

(a) Sí, asignándole una licencia explícita. (b) No: que sea visible no concede permiso de redistribución; se pide permiso, se busca una alternativa licenciada o se escribe la función de forma independiente. (c) Por regla general sí, con atribución, enlace a la licencia e indicación de origen; antes se comprueba que esa figura concreta no esté exceptuada porque el artículo la tomó de un tercero.

</details>

**Ejercicio 2 (intermedio).** Una tabla sintética tiene 20 personas con (comuna, tramo de edad): (A, 18-29) 7; (A, 30-49) 6; (B, 18-29) 5; (B, 30-49) 2. Calcula k. Propón una transformación que logre k de al menos 5 sin suprimir registros y di qué pregunta de investigación se vuelve imposible.

<details><summary>Solución</summary>

El grupo más pequeño tiene 2 registros: k = 2. Si se elimina el tramo de edad, quedan A con 13 y B con 7, de modo que k = 7; se vuelve imposible estudiar diferencias por edad. Si en cambio se elimina la comuna, quedan 18-29 con 12 y 30-49 con 8, k = 8; se vuelve imposible comparar comunas. No hay transformación neutral: se elige la que conserva la variable de la pregunta, y aun así se revisan atributos sensibles, otras columnas y la base de uso.

</details>

**Ejercicio 3 (avanzado).** Redacta una declaración de disponibilidad de datos y código, en menos de 120 palabras, para un estudio cuyos datos clínicos no pueden salir de un hospital ficticio, cuyo código es propio y que quiere que un revisor pueda comprobar algo real.

<details><summary>Solución</summary>

Ejemplo: «El código de análisis está disponible bajo licencia MIT en [depósito, versión]. Los datos individuales no se publican por restricciones de privacidad y por el acuerdo con [institución]. Se incluyen el diccionario de variables y un conjunto sintético, rotulado como tal, que permite ejecutar la canalización pero no reproduce los resultados del artículo. Personas investigadoras pueden solicitar la reejecución en entorno controlado a [contacto institucional], sujeta a aprobación ética. No garantizamos que la solicitud sea concedida». Lo esencial: separa piezas, da la razón, dice qué sí se puede comprobar, qué no, por qué vía y sin prometer lo que decide un tercero.

</details>

## Errores frecuentes

- **Confundir «encontrado en internet» con «disponible para reutilizar».** La accesibilidad técnica y el permiso jurídico son propiedades distintas.
- **Poner una sola licencia a todo el depósito.** Se termina declarando como propio y abierto material de terceros; la licencia se asigna por componente.
- **Llamar anónimo a lo seudonimizado.** Si queda una clave o una combinación única, el daño posible sigue ahí y la etiqueta solo baja la guardia.
- **Publicar primero y revisar después.** Un depósito público puede ser copiado en minutos; retirarlo no recupera las copias. La revisión de privacidad es previa.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Inventario | Carpeta tratada como un todo | Cada pieza con titular, origen y versión | Incluye dependencias y contenido del historial |
| Base de uso | «Es público» | Licencia o permiso documentado por pieza | Explica incompatibilidades y su resolución |
| Privacidad | Solo se quitan nombres | Revisa cuasi identificadores y texto libre | Cuantifica el riesgo y discute qué no mide k |
| Decisión de publicación | Todo o nada | Incluye, condiciona o excluye por pieza | Diseña una vía intermedia verificable |

## Fuentes de apoyo

- Stodden, V. (2009). *The Legal Framework for Reproducible Scientific Research: Licensing and Copyright*. Computing in Science & Engineering. [DOI](https://doi.org/10.1109/MCSE.2009.19) — Sostiene por qué código, datos y texto necesitan tratamientos de licencia distintos.
- Morin, A., Urban, J. y Sliz, P. (2012). *A Quick Guide to Software Licensing for the Scientist-Programmer*. PLoS Computational Biology. [DOI](https://doi.org/10.1371/journal.pcbi.1002598) — Apoya la tabla de familias de licencias; lee la comparación entre permisivas y copyleft.
- Sweeney, L. (2002). *k-anonymity: a model for protecting privacy*. International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems. [DOI](https://doi.org/10.1142/S0218488502001648) — Base del cálculo de k en el ejemplo trabajado; empieza por el planteamiento de reidentificación.

## Para seguir

- [B14C02 — Privacidad, permisos y seguridad](../14-etica-seguridad-y-gobernanza/B14C02-privacidad-permisos-y-seguridad.md).
- [B27C03 — Empaquetado y depósito preparado](../27-laboratorio-autonomo-de-produccion-cientifica/B27C03-empaquetado-y-deposito-preparado.md).

## Lecturas y fuentes de partida

- [HAL, open archive and policies](https://about.hal.science/en/). Consulta la sección aplicable y registra su vigencia.
- [OSF preprints moderation policies](https://help.osf.io/article/691-preprint-moderation-policies). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B29C01 · Autoría y roles de contribución](B29C01-autoria-y-roles-de-contribucion.md) | [Bloque 29](README.md) · [Índice](../INDEX.md) | [B29C03 · Fraude científico, conflicto y corrección →](B29C03-fraude-cientifico-conflicto-y-correccion.md) |
<!-- /nav -->
