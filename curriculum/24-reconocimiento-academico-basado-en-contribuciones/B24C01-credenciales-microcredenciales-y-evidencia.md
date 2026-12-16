<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B23C05 · Preparar un envío editorial](../23-ingenieria-de-papers-asistida-por-ia/B23C05-preparar-un-envio-editorial.md) | [Bloque 24](README.md) · [Índice](../INDEX.md) | [B24C02 · Evaluación por resultados y defensas →](B24C02-evaluacion-por-resultados-y-defensas.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B24C01 — Credenciales, microcredenciales y evidencia

Bloque: Reconocimiento académico basado en contribuciones. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Comparar reconocimiento formal y evaluación de capacidades. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Credencial: constancia emitida por una entidad; microcredencial: reconocimiento acotado según marco aplicable; evidencia: artefacto evaluable. La suma de credenciales no confiere automáticamente grado.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un certificado de Python demuestra haber cumplido condiciones de un curso; una investigación con resultados nuevos exige otro tipo de evaluación.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Matriz de cinco capacidades del caso trabajado según quién verificó cada evidencia](../../assets/diagramas/clases/B24C01.svg)

## Caso de apertura

Una fundación ficticia necesita contratar a alguien que audite los modelos con los que asigna becas. Llegan dos expedientes finalistas. El primero trae un máster en estadística, emitido por una universidad reconocida hace once años, y ningún trabajo público posterior. La segunda persona no terminó la licenciatura, acumula siete microcredenciales en ciencia de datos y mantiene un repositorio con tres auditorías de equidad, una de ellas corregida tras un error que señaló un tercero.

El comité se divide. Un miembro propone un sistema de puntos: diez por máster, dos por microcredencial, gana quien sume más. Otra responde que los puntos comparan cosas incomparables y propone ignorar las credenciales y mirar solo el trabajo. Un tercero recuerda que las bases del cargo, aprobadas por el directorio, exigen grado de magíster para firmar informes externos. Los tres tienen parte de razón, porque están contestando preguntas diferentes: qué está autorizado, qué está demostrado y qué se puede inferir. La clase trata de no mezclarlas.

## Conceptos clave en detalle

**Grado académico.** Reconocimiento conferido por una institución facultada para ello dentro de un marco normativo. *Definición operacional:* puede nombrarse la institución, la norma que la faculta y el registro donde se comprueba. *Contraejemplo:* un diploma de «doctorado» descargado al terminar un curso en una plataforma sin esa facultad.

**Credencial.** Constancia de que una entidad afirma algo sobre una persona: asistió, aprobó, fue evaluada. *Definición operacional:* se identifican emisor, titular, fecha, condiciones de obtención y forma de verificación. *Contraejemplo:* una línea en un currículum que dice «formación avanzada en IA» sin emisor ni fecha.

**Microcredencial.** Credencial sobre un volumen acotado de aprendizaje. Su definición y su efecto varían por país, institución y marco; conviene comprobar el vigente. *Definición operacional:* declara resultados de aprendizaje, carga de trabajo y método de evaluación. *Contraejemplo:* una insignia por ver todos los videos de un curso documenta exposición al material, con evaluación nula.

**Evidencia de capacidad.** Artefacto o desempeño que un evaluador puede examinar. *Definición operacional:* existe algo que un tercero puede abrir, ejecutar o interrogar, y se conoce qué parte hizo la persona. *Contraejemplo:* un repositorio brillante de un equipo de doce personas sin indicación de autoría individual.

**Validez de la inferencia.** Grado en que el paso desde la evidencia hasta la conclusión está justificado. *Definición operacional:* se formula como «esta evidencia permite creer C en el contexto K hasta la fecha F». *Contraejemplo:* inferir competencia actual en inferencia causal a partir de un examen de estadística descriptiva rendido hace una década.

**Vigencia.** Intervalo en que una evidencia sigue siendo informativa para la decisión. *Definición operacional:* lleva fecha y un criterio de caducidad o de reevaluación. *Contraejemplo:* una certificación sobre la versión de una herramienta que ya no se usa; la credencial sigue siendo auténtica y ha dejado de informar.

## Desarrollo

### Cuatro preguntas distintas

El error central en esta materia es responder una pregunta con la evidencia de otra. Separarlas resuelve la mayoría de los debates del comité.

| Pregunta | Quién puede responder | Evidencia pertinente | Qué no responde |
|---|---|---|---|
| ¿Está autorizada para ejercer o firmar? | Norma e institución competente | Grado, licencia, registro | Si lo hará bien |
| ¿Cumplió un proceso formativo? | El emisor | Credencial verificable | Si conserva la capacidad |
| ¿Puede hacer esta tarea hoy? | Un evaluador competente | Desempeño observado | Si está autorizada |
| ¿Ha aportado algo nuevo? | La comunidad del campo | Trabajo público, crítica, uso | Si sabe enseñar o gestionar |

Cuando una norma exige un grado, ningún portafolio la satisface, por bueno que sea. Cuando la pregunta es de capacidad actual, ningún diploma la contesta por sí solo. Los marcos de cualificaciones, como los del Espacio Europeo de Educación Superior, describen niveles en términos de resultados de aprendizaje, pero la concesión sigue correspondiendo a las instituciones de cada sistema; revisa el [bloque 17](../17-sistemas-y-grados-academicos-internacionales/) para las diferencias entre países.

### Cómo se degrada la señal

Una credencial funciona como señal: ahorra al receptor el costo de evaluar directamente. Esa utilidad depende de que obtenerla sin la capacidad sea difícil. Tres mecanismos la erosionan: emisores que cobran sin evaluar, evaluaciones que se pueden superar delegando en IA y el paso del tiempo en áreas que cambian rápido. La evidencia por artefactos sufre su propia versión: un proyecto puede haber sido generado, copiado o hecho por otra persona. Por eso el par robusto es artefacto más interrogación: se examina el trabajo y luego se le pide a la persona que lo explique y lo modifique en vivo.

### Construir una matriz reconocimiento-evidencia

```mermaid
flowchart TD
    A[Decision a tomar] --> B{Hay requisito normativo?}
    B -->|Si| C[Verificar grado o licencia en la fuente oficial]
    B -->|No| D[Listar capacidades necesarias]
    C --> D
    D --> E[Asignar evidencia a cada capacidad]
    E --> F{Verificada por quien?}
    F --> G[Emisor]
    F --> H[Revision interna]
    F --> I[Evaluacion externa]
    F --> J[Nadie: aspiracion declarada]
    G --> K[Conclusion acotada con fecha]
    H --> K
    I --> K
    J --> L[Tarea pendiente]
```

La matriz tiene una fila por capacidad requerida y, por columna, la evidencia disponible, quién la verificó, cuándo y qué falta. Las celdas vacías son el producto más útil: indican qué prueba hay que diseñar.

### Variantes y límites

Los sistemas de insignias digitales, como la especificación Open Badges de 1EdTech, permiten empaquetar emisor, criterios y evidencia en un formato verificable por máquina. Eso resuelve parte del problema de autenticidad y deja intacto el de validez: una insignia criptográficamente impecable puede certificar una evaluación trivial. Existe además un problema de equidad en ambas direcciones. Exigir grados excluye a personas capaces sin acceso a ellos; exigir portafolios públicos excluye a quien trabaja bajo confidencialidad o no tiene tiempo no remunerado. Ningún diseño es neutro, y conviene declarar a quién favorece el propio.

## Ejemplo trabajado paso a paso

Aplicamos la matriz a la segunda persona del caso. Todos los datos son ficticios.

1. **Formula la decisión.** «¿Puede conducir la auditoría técnica de un modelo de asignación de becas y firmar el informe externo?». Contiene dos preguntas: conducir y firmar.
2. **Separa el requisito normativo.** Firmar exige magíster según las bases. No lo tiene. Esa parte queda cerrada con independencia del portafolio.
3. **Lista las capacidades para conducir.** Cinco: programar el análisis, elegir métricas de equidad, tratar datos faltantes, comunicar a no especialistas, resguardar datos personales.
4. **Asigna evidencia.** Programar: tres repositorios. Métricas: dos auditorías. Datos faltantes: una microcredencial. Comunicación: un informe público. Resguardo: nada.
5. **Registra quién verificó.** Programar: revisión interna, ejecutando el código. Métricas: evaluación externa parcial, por la corrección de un tercero en una auditoría. Datos faltantes: solo el emisor. Comunicación: nadie. Resguardo: nadie.
6. **Cuenta.** De 5 capacidades, 2 tienen verificación más allá del emisor, 1 tiene solo verificación del emisor y 2 están sin verificar.
7. **Diseña las pruebas que faltan.** Una tarea de tres horas con un conjunto sintético con 20 % de valores faltantes; una exposición de diez minutos ante dos personas sin formación técnica; un caso escrito sobre manejo de datos personales.
8. **Escribe la conclusión acotada.** «Evidencia favorable para programar y elegir métricas; tres capacidades pendientes de prueba; no habilitada por las bases para firmar. Reevaluar tras las tres pruebas».

Nótese que en ningún paso se sumaron puntos entre credenciales y artefactos.

## Qué sostiene la evidencia y qué no

Es un hecho institucional que la concesión de grados depende de entidades facultadas y de normas que varían por jurisdicción. La investigación sobre evaluación auténtica ofrece un marco razonado para preferir tareas que se parezcan a la práctica cuando se quiere inferir capacidad profesional (Gulikers, Bastiaens y Kirschner, 2004), y la literatura sobre rúbricas muestra que su fiabilidad depende de cómo se diseñan y de la formación de quienes califican (Jonsson y Svingby, 2007).

No hay base general para afirmar que las microcredenciales mejoren los resultados laborales, ni que un portafolio prediga el desempeño mejor que un grado, fuera de estudios concretos en poblaciones concretas. Tampoco la matriz de esta clase es un instrumento validado: ordena una decisión y hace visibles sus huecos. Cualquier afirmación sobre qué reconoce hoy un país o una institución debe comprobarse en su fuente vigente. Este programa no otorga grados ni acredita.

## Ejercicio guiado

Diseña matriz de competencias para un profesional con proyectos, certificaciones, exámenes autónomos y publicaciones.

## Laboratorio aplicado

Separa credencial emitida, competencia verificada internamente, evaluación externa y aspiración; no emitas certificados oficiales ficticios.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Un portafolio avanzado equivale legalmente a doctorado?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B24C01.md).

## Producto de evaluación

Matriz reconocimiento-evidencia.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Clasifica cada ítem como grado, credencial no conducente a grado, evidencia de capacidad o aspiración: (a) insignia por aprobar un examen en línea de SQL; (b) notebook público con un análisis reproducible; (c) «me estoy preparando para investigar en bioinformática»; (d) licenciatura registrada por una universidad facultada.

<details><summary>Solución</summary>

(a) Credencial no conducente a grado. (b) Evidencia de capacidad, a la que todavía falta comprobar autoría. (c) Aspiración: no documenta nada ocurrido. (d) Grado. Observa que (a) y (b) pueden referirse a la misma habilidad y aun así pertenecer a categorías distintas.

</details>

**Intermedio.** Una persona presenta una certificación vigente de un proveedor de nube, obtenida hace cuatro meses, para un puesto de diseño de experimentos clínicos. Escribe qué infieres, qué no infieres y qué prueba pedirías.

<details><summary>Solución</summary>

Infieres que hace cuatro meses cumplió las condiciones del emisor sobre esa plataforma. No infieres nada sobre aleatorización, tamaño muestral, ética de investigación con personas ni regulación clínica: la credencial es auténtica y vigente, pero no es pertinente. Pedirías un protocolo breve para un ensayo hipotético y una conversación sobre sus debilidades, además de verificar los requisitos normativos del cargo en la fuente oficial.

</details>

**Avanzado.** Diseña la política de admisión a un grupo de lectura avanzado de econometría (sin efectos legales) que no excluya a autodidactas ni premie solo tener tiempo libre para construir portafolio. Incluye cómo detectarías que la política falla.

<details><summary>Solución</summary>

Una respuesta defendible ofrece tres vías equivalentes hacia la misma prueba: aportar un curso aprobado, aportar un trabajo propio o rendir un problema corto de dos horas provisto por el grupo. Las tres terminan en una conversación de veinte minutos con rúbrica publicada. La tercera vía evita exigir historial previo. Para detectar fallas se registran, por cohorte, tasa de postulación y admisión por vía, permanencia a tres meses y motivos de abandono; si una vía admite mucho y retiene poco, o casi nadie la usa, se revisa. También se publica un mecanismo de apelación y se limita el uso de los datos recogidos.

</details>

## Errores frecuentes

- **Sumar credenciales hasta que parezcan un grado.** Veinte microcredenciales no cambian de naturaleza jurídica por acumularse.
- **Tratar autenticidad como validez.** Comprobar que el certificado es real no dice nada sobre la exigencia de la evaluación.
- **Atribuir a una persona un producto colectivo.** Sin declaración de roles, el artefacto informa sobre el equipo.
- **Ignorar la fecha.** Una evidencia sin vigencia declarada se sigue usando mucho después de dejar de informar.
- **Describir reglas de un país como universales.** Lo que un título habilita cambia entre jurisdicciones y en el tiempo.
- **Emitir constancias con apariencia oficial.** Un documento de práctica que imita un diploma puede circular fuera de contexto y engañar.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Distinción de categorías | Mezcla grado, credencial y capacidad | Las separa correctamente | Explica qué pregunta responde cada una |
| Trazabilidad | Sin emisor ni fecha | Emisor, fecha y verificación | Fuente oficial consultada y fecha de consulta |
| Inferencia | Conclusiones generales | Acotada a tarea y contexto | Incluye caducidad y qué la revertiría |
| Huecos | No aparecen | Identificados | Con prueba diseñada para cada uno |
| Honestidad institucional | Sugiere equivalencias | No sugiere reconocimiento inexistente | Advierte límites y variación por jurisdicción |

## Fuentes de apoyo

- European Higher Education Area. *Qualification Frameworks*. [Sitio oficial](https://ehea.info/bologna-policy/qualification-frameworks/) — Sostiene la descripción de niveles por resultados de aprendizaje; lee la presentación del marco y sus ciclos.
- 1EdTech. *Open Badges*. [Sitio oficial](https://www.1edtech.org/standards/open-badges) — Especificación de insignias digitales verificables; lee qué información empaqueta una insignia.
- Gulikers, J. T. M., Bastiaens, T. J., y Kirschner, P. A. (2004). *A five-dimensional framework for authentic assessment*. Educational Technology Research and Development. [DOI](https://doi.org/10.1007/BF02504676) — Sostiene preferir tareas cercanas a la práctica para inferir capacidad; lee las cinco dimensiones.

## Para seguir

- [B24C02 — Evaluación por resultados y defensas](B24C02-evaluacion-por-resultados-y-defensas.md): cómo se diseñan las pruebas que faltan en la matriz.
- [B24C03 — Escala alternativa de aportes científicos](B24C03-escala-alternativa-de-aportes-cientificos.md): qué cambia cuando lo evaluado es un aporte y no una persona.
- [B22C02 — Portafolio, contribuciones y trayectoria](../22-identidad-reputacion-y-trayectoria-cientifica/B22C02-portafolio-contribuciones-y-trayectoria.md): cómo se arma la evidencia por artefactos.
- [Solución orientativa de esta clase](../../solutions/B24C01.md): ábrela solo después de tu intento.

## Lecturas y fuentes de partida

- [Biblioteca del Congreso Nacional de Chile, DFL 2 de Educación, art. 54](https://www.bcn.cl/leychile/navegar?idNorma=1014974). Consulta la sección aplicable y registra su vigencia.
- [European Higher Education Area, Qualification Frameworks](https://ehea.info/bologna-policy/qualification-frameworks/). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B23C05 · Preparar un envío editorial](../23-ingenieria-de-papers-asistida-por-ia/B23C05-preparar-un-envio-editorial.md) | [Bloque 24](README.md) · [Índice](../INDEX.md) | [B24C02 · Evaluación por resultados y defensas →](B24C02-evaluacion-por-resultados-y-defensas.md) |
<!-- /nav -->
