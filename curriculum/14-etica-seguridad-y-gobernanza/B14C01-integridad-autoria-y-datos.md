<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B13C04 · Datos faltantes y abandono](../13-analitica-de-aprendizaje/B13C04-datos-faltantes-y-abandono.md) | [Bloque 14](README.md) · [Índice](../INDEX.md) | [B14C02 · Privacidad, permisos y seguridad →](B14C02-privacidad-permisos-y-seguridad.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B14C01 — Integridad, autoría y datos

Bloque: Ética, seguridad y gobernanza · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Prevenir fabricación y plagio.

## Concepto y glosario
Integridad científica exige trazabilidad, atribución y transparencia sobre métodos; la asistencia no elimina responsabilidad humana.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Faltan dos días para entregar un capítulo de revisión sobre práctica espaciada. Con ayuda de un asistente de IA lograste un borrador fluido de doce páginas y 31 referencias. Revisas cinco al azar: tres están bien, una existe pero dice lo contrario de lo que le atribuye tu párrafo y la quinta no aparece en ninguna base de datos, aunque tiene autores plausibles, una revista real y un número de páginas.

Nadie te pidió cometer fraude y no tenías intención de hacerlo. Pero si entregas, tu nombre firma una fuente fabricada y una atribución falsa. Si revisas solo las cinco que miraste, sabes que quedan 26 sin mirar. Si revisas todas, probablemente no llegas al plazo. Y hay una tercera salida tentadora: borrar la referencia fantasma y dejar la afirmación que sostenía, ahora sin fuente.

La decisión difícil es qué se entrega, con qué declaración y qué se le dice a quien fijó el plazo. El caso es ficticio; el problema no.

> 💡 **Ejemplo breve.** Una cita inventada debe sustituirse por una fuente comprobada o eliminarse.

![Cadena de auditoría de una cita: existe, corresponde, sostiene la afirmación](../../assets/diagramas/clases/B14C01.svg)

## Conceptos clave en detalle

**Fabricación.** Presentar como existente algo que se inventó: datos, observaciones, fuentes o citas. *Definición operacional:* no es posible localizar el objeto ni reconstruir su origen. *Contraejemplo:* un dataset sintético rotulado como sintético no es fabricación; el mismo dataset presentado como encuesta real sí lo es.

**Falsificación.** Alterar u omitir de forma que el registro represente mal lo ocurrido. *Definición operacional:* el objeto existe, pero la diferencia entre fuente y reporte cambia la conclusión. *Contraejemplo:* excluir un registro por un criterio escrito de antemano e informarlo no es falsificar.

**Plagio.** Uso de palabras, estructura o ideas ajenas presentándolas como propias. *Definición operacional:* un lector informado atribuiría a ti un aporte que procede de otra persona. *Contraejemplo:* citar textualmente entre comillas, con fuente y en extensión justificada. Cambiar sinónimos conservando la arquitectura de la frase no lo evita.

**Procedencia.** Cadena documentada que une cada afirmación o dato con su origen y sus transformaciones. *Definición operacional:* para una frase cualquiera puedes mostrar fuente, ubicación dentro de ella, fecha de consulta y quién la comprobó. *Contraejemplo:* una lista de bibliografía al final, sin vínculo con las afirmaciones.

**Permiso sobre datos.** Base que autoriza un uso concreto de un conjunto de datos. *Definición operacional:* puedes nombrar licencia, consentimiento o norma aplicable y comprobar que cubre este uso y esta forma de compartir. *Contraejemplo:* «estaba en internet» describe accesibilidad, no permiso.

## Desarrollo

### Por qué la asistencia cambia el riesgo

Un modelo de lenguaje produce texto probable dado un contexto, y una referencia bibliográfica es un género muy regular: apellido, año, título verosímil, revista conocida. Por eso puede generar con la misma soltura una cita real y una inexistente; la forma correcta no informa sobre la existencia. Walters y Wilder (2023) documentaron citas fabricadas y errores bibliográficos en salidas de ChatGPT. Las tasas dependen del modelo, la fecha y la tarea, así que no deben trasladarse como constantes. Lo que sí se traslada es el procedimiento: ninguna cita entra por su aspecto.

El mismo mecanismo afecta a la paráfrasis. Si pides «reescribe este párrafo para que sea original», puedes obtener una sustitución léxica que conserva la secuencia de ideas, los ejemplos y el remate del original. Es el patrón de plagio por paráfrasis cercana, producido a mayor velocidad.

### Auditoría en tres preguntas

Cada cita pasa por tres puertas, en orden. **¿Existe?** Se resuelve con el DOI, el catálogo de la editorial o la biblioteca. **¿Corresponde?** Autores, título, año y versión coinciden con lo escrito. **¿Sostiene?** Se abre el texto y se localiza la página o sección que respalda la afirmación concreta. La tercera es la más cara y la que más se salta.

| Resultado | Acción |
|---|---|
| No existe | Eliminar la cita y retirar o volver a fundar la afirmación |
| Existe, metadatos errados | Corregir metadatos y repetir la tercera pregunta |
| Existe, no sostiene | Reescribir la afirmación según la fuente o buscar otra |
| No pude acceder | Marcar como no verificada; no presentarla como leída |

### Declarar el aporte

Una declaración útil permite a otra persona saber qué revisar. «Se usó IA» no sirve. Sirve: herramienta y versión, fechas, tareas (búsqueda inicial, reestructuración, corrección de estilo), qué verificó quien firma y qué no se delegó. La responsabilidad no se reparte con la herramienta: quien figura como autor responde por el contenido. Las revistas e instituciones tienen políticas distintas sobre esto y las cambian; comprueba la vigente donde vayas a entregar. El programa ofrece una [plantilla de declaración](../../templates/AI-DISCLOSURE.md) como punto de partida.

```mermaid
flowchart TD
    A[Afirmación en el borrador] --> B{¿Tiene fuente?}
    B -->|No| C[Buscar, rotular como opinión o retirar]
    B -->|Sí| D{¿Existe?}
    D -->|No| C
    D -->|Sí| E{¿Corresponde?}
    E -->|No| F[Corregir metadatos]
    F --> G{¿Sostiene la frase?}
    E -->|Sí| G
    G -->|No| C
    G -->|Sí| H[Registrar página, fecha y verificador]
```

## Ejemplo trabajado paso a paso

Auditoría de un borrador **ficticio** con 31 citas y 2 días de plazo.

1. **Inventaria.** Cada cita recibe un número y la frase que sostiene. 31 filas.
2. **Clasifica por carga.** 9 sostienen conclusiones del capítulo (carga alta), 14 apoyan pasos intermedios y 8 son ilustrativas. 9 + 14 + 8 = 31.
3. **Estima el trabajo.** Puertas uno y dos: 4 minutos por cita, 31 × 4 = 124 minutos. Puerta tres: 15 minutos por cita de carga alta o media, 23 × 15 = 345 minutos. Total: 469 minutos, unas 7 h 49 min. Cabe en dos días.
4. **Decide sobre las ilustrativas.** Las 8 que no recibirán lectura se eliminan junto con la frase o se leen. No quedan citadas sin leer.
5. **Ejecuta y registra.** Resultado ficticio: 24 correctas, 4 con metadatos errados, 2 que no sostienen la frase y 1 inexistente. Problemas: 7 de 31, es decir 22,6 %.
6. **Corrige.** Se enmiendan 4, se reescriben 2 afirmaciones y se retira 1 cita con su afirmación, porque no apareció otra fuente que la respaldara.
7. **Redacta la declaración.** «Se usó un asistente de IA (herramienta, versión y fechas) para un primer borrador y propuestas bibliográficas. La persona firmante comprobó existencia y metadatos de todas las referencias incluidas y leyó los pasajes que sostienen las afirmaciones principales e intermedias. Se corrigieron o retiraron siete».
8. **Comunica.** Si el paso 3 hubiese dado 20 horas, la salida correcta era avisar el mismo día: pedir más plazo o entregar un alcance menor verificado.

## Qué sostiene la evidencia y qué no

**Sostiene** que los modelos generativos pueden producir referencias inexistentes o erróneas, y que la mala conducta investigadora existía antes de ellos: la revisión de encuestas de Fanelli (2009) lo documenta, con las limitaciones propias del autorreporte.

**No sostiene** que un detector automático de texto generado permita concluir que alguien hizo trampa, ni que un porcentaje de similitud equivalga a plagio: ambos son indicios que exigen lectura humana. Tampoco sostiene que declarar el uso de IA vuelva correcto un contenido; la declaración da transparencia y la verificación da respaldo, y son trabajos distintos.

## Laboratorio guiado
Audita un texto asistido, marca citas, aportes humanos y permisos de datos.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Identifica una paráfrasis demasiado cercana y corrígela con referencia.

## Producto evaluable
Declaración de IA y auditoría de citas.

## Verificación
- ¿El producto cumple el objetivo «prevenir fabricación y plagio»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica: (a) inventar tres testimonios de estudiantes para ilustrar un informe; (b) recortar el eje de tiempo de un gráfico para ocultar una caída posterior; (c) presentar como propio el esquema argumental de un blog, redactado con otras palabras.

<details><summary>Solución</summary>

(a) Fabricación: los testimonios no existen. Si se rotulan como ficticios y el género lo admite, deja de serlo. (b) Falsificación: los datos existen y la omisión cambia la conclusión. (c) Plagio de estructura e ideas: la ausencia de coincidencia literal no lo elimina; corresponde atribuir.

</details>

**Ejercicio 2 (intermedio).** Un asistente te entrega esta afirmación con DOI: «un estudio demostró que la técnica X duplica la retención en cualquier población». El DOI resuelve a un artículo real sobre X con 40 universitarios y dos semanas de seguimiento. Di qué puertas pasó y reescribe la frase.

<details><summary>Solución</summary>

Pasó la primera y quizá la segunda. La tercera falla por alcance: 40 universitarios y dos semanas no pueden sostener «cualquier población», y «duplica» debe localizarse en los resultados. Reescritura condicional a lo que diga el texto: «En un estudio con 40 estudiantes universitarios, el grupo que usó X mostró mayor retención a las dos semanas; no se evaluaron otras poblaciones ni plazos». Si el factor dos no aparece, no se escribe.

</details>

**Ejercicio 3 (avanzado).** Quieres publicar un repositorio con 200 respuestas de examen de un curso que dictaste, sin nombres, para entrenar un corrector. Lista qué debes establecer antes en materia de integridad y permisos.

<details><summary>Solución</summary>

Como mínimo: quién es responsable de esos datos (puede ser la institución); si la finalidad original, evaluar, cubre publicar y entrenar; si hubo consentimiento y si fue libre dada la relación docente; si el texto libre permite reidentificar aunque falten nombres; qué licencia tendría el conjunto; si interviene una instancia ética o de protección de datos; y cómo se atendería un retiro, sabiendo que lo publicado es difícil de recuperar. Mientras alguna respuesta falte, la opción defendible es no publicar y trabajar con respuestas sintéticas rotuladas.

</details>

## Errores frecuentes

1. **Verificar que el DOI resuelve y detenerse.** Un DOI válido puede pertenecer a un artículo que dice otra cosa.
2. **Borrar la cita falsa y conservar la frase.** La afirmación queda sin respaldo y ahora también sin señal de alarma.
3. **Pedir a la misma IA que confirme sus referencias.** La confirmación sale del mismo proceso que produjo el error; la comprobación debe ser externa.
4. **Confiar en un porcentaje de similitud.** No detecta apropiación de ideas y puede marcar citas legítimas.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Existencia y metadatos | Muestra parcial sin avisar | Todas comprobadas | Registro reproducible por un tercero |
| Respaldo | No se abren las fuentes | Pasaje localizado para afirmaciones centrales | Alcance de cada frase ajustado a la fuente |
| Paráfrasis | Sustitución de sinónimos | Reformulación propia con atribución | Explica qué es aporte propio |
| Declaración de IA | Genérica | Herramienta, tareas y verificación | Indica también lo no verificado |
| Permisos | No se consideran | Base de uso identificada | Evalúa reidentificación y retiro |

## Fuentes de apoyo

- Walters, W. H. y Wilder, E. I. (2023). *Fabrication and errors in the bibliographic citations generated by ChatGPT*. Scientific Reports. [DOI 10.1038/s41598-023-41032-5](https://doi.org/10.1038/s41598-023-41032-5) — Documenta citas fabricadas y con errores en salidas de modelos concretos de su época. Lee métodos para ver cómo se verifica una cita.
- Fanelli, D. (2009). *How Many Scientists Fabricate and Falsify Research? A Systematic Review and Meta-Analysis of Survey Data*. PLoS ONE. [DOI 10.1371/journal.pone.0005738](https://doi.org/10.1371/journal.pone.0005738) — Muestra que la mala conducta no es hipotética y que su medición depende de autorreportes. Lee resultados y limitaciones.
- International Committee of Medical Journal Editors (consultado en 2026). *Recommendations*. ICMJE. [Página oficial](https://www.icmje.org/recommendations/) — Referencia de criterios de autoría y de declaración de uso de IA en revistas médicas. Lee la sección de autoría y comprueba la versión vigente.

## Para seguir

- [B14C02 — Privacidad, permisos y seguridad](B14C02-privacidad-permisos-y-seguridad.md): qué puede salir de tu equipo hacia una herramienta.
- [B14C04 — Investigación con participantes](B14C04-investigacion-con-participantes.md): consentimiento cuando los datos vienen de personas.
- [B16C02 — Preregistro y replicación](../16-validacion-del-programa/B16C02-preregistro-y-replicacion.md): integridad aplicada al análisis.
- [Solución orientativa de B14C01](../../solutions/B14C01.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B13C04 · Datos faltantes y abandono](../13-analitica-de-aprendizaje/B13C04-datos-faltantes-y-abandono.md) | [Bloque 14](README.md) · [Índice](../INDEX.md) | [B14C02 · Privacidad, permisos y seguridad →](B14C02-privacidad-permisos-y-seguridad.md) |
<!-- /nav -->
