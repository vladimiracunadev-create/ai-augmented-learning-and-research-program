<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B16C02 · Preregistro y replicación](B16C02-preregistro-y-replicacion.md) | [Bloque 16](README.md) · [Índice](../INDEX.md) | [B16C04 · Medir si el programa enseña →](B16C04-medir-si-el-programa-ensena.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B16C03 — Auditoría final y evolución

Bloque: Validación del programa · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Evaluar el sistema como un todo.

## Concepto y glosario
La mejora continua exige observar resultados, detectar daños y versionar cambios; un sistema no se valida a sí mismo.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Faltan tres semanas para dar por terminada la construcción inicial de un programa de formación. Le pediste a un asistente de IA que lo auditara y devolvió un informe impecable: 94 sobre 100, «listo para su publicación», con elogios a la coherencia del material que el mismo asistente ayudó a redactar.

En paralelo, una estudiante de prueba intentó completar un bloque y te mandó cuatro líneas: un comando de una clase no corría tal como estaba escrito, dos ejercicios tenían la respuesta a la vista, no supo cuándo había terminado y le tomó siete horas lo que se anunciaba como tres.

Tienes tiempo para resolver quizá tres cosas. La decisión difícil es qué entra en esas tres semanas, qué va al backlog y qué se declara como incertidumbre sin resolver, sabiendo que la evidencia más halagadora proviene de la fuente menos independiente. El caso es ficticio.

> 💡 **Ejemplo breve.** Si una IA acelera producción pero disminuye autonomía, hay que rediseñar las pistas y repetir las pruebas.

![Priorización de seis hallazgos de auditoría por gravedad y esfuerzo](../../assets/diagramas/clases/B16C03.svg)

## Conceptos clave en detalle

**Auditoría.** Comparación sistemática de un sistema contra criterios declarados, con evidencia citada. *Definición operacional:* cada hallazgo indica criterio, qué se observó, dónde y cómo reproducirlo. *Contraejemplo:* «el material podría ser más claro».

**Independencia.** Grado en que quien evalúa no produjo lo evaluado ni se beneficia del veredicto. *Definición operacional:* se declara quién revisó cada área y qué relación tiene con ella. *Contraejemplo:* pedir al modelo que redactó una clase que certifique su calidad.

**Daño.** Consecuencia negativa del uso del sistema para personas, incluida la de aprender menos de lo que se cree. *Definición operacional:* se busca activamente con preguntas propias (abandono, dependencia, exposición de datos, falsa sensación de dominio). *Contraejemplo:* concluir que no hay daños porque nadie los reportó.

**Backlog priorizado.** Lista de trabajo pendiente ordenada por un criterio explícito. *Definición operacional:* cada ítem tiene gravedad, esfuerzo, responsable y condición de cierre comprobable. *Contraejemplo:* una lista de ideas en orden de aparición.

**Incertidumbre declarada.** Afirmación sobre lo que no se sabe y qué evidencia lo resolvería. *Definición operacional:* puede convertirse en una pregunta con un método. *Contraejemplo:* «como todo proyecto, tiene limitaciones».

## Desarrollo

### Cuatro áreas, cuatro tipos de evidencia

El laboratorio pide auditar currículo, herramientas, fuentes y ética. Conviene no usar el mismo método para las cuatro:

| Área | Pregunta | Evidencia fuerte | Evidencia débil |
|---|---|---|---|
| Currículo | ¿Se puede lograr lo que se promete? | Personas completando tareas sin ayuda del equipo | Revisión de índices |
| Herramientas | ¿Hace lo que se documenta? | Comandos ejecutados en un entorno limpio | Leer el código |
| Fuentes | ¿Sostienen lo que se les atribuye? | Muestra de citas abiertas y contrastadas | Enlaces que responden |
| Ética | ¿Puede dañar a alguien? | Recorrido de casos adversos y revisión externa | Existencia de una política |

La columna derecha es la que se obtiene por defecto cuando hay prisa, y la que tiende a dar verde.

### Por qué un sistema no se valida a sí mismo

Hay dos mecanismos. El primero es de **circularidad**: si el material, los ejercicios, la rúbrica y la evaluación salen del mismo proceso, comparten supuestos y errores, y su acuerdo mutuo no informa. El segundo es de **optimización del indicador**: en cuanto «puntaje de auditoría» o «clases completadas» se vuelve la meta, hay formas de subirlo sin mejorar lo que representaba, el problema que Campbell (1979) discutió para indicadores sociales. La respuesta práctica es incluir en toda auditoría al menos una evidencia que el sistema no pueda fabricar: el desempeño de una persona en una tarea nueva, un comando corriendo en otra máquina, una revisión de alguien ajeno.

### Del hallazgo a la versión siguiente

Cada hallazgo recorre el mismo ciclo, y el último paso es el que se salta:

```mermaid
flowchart TD
    A[Observación] --> B[Hallazgo reproducible]
    B --> C[Gravedad y esfuerzo]
    C --> D{¿Bloquea uso seguro o correcto?}
    D -->|Sí| E[Arreglar antes de cerrar]
    D -->|No| F[Backlog con condición de cierre]
    E --> G[Verificar con la misma prueba que lo detectó]
    F --> G
    G --> H[Registrar en el historial de cambios]
    H --> I[Comprobar que no empeoró otra cosa]
```

Sobre versiones: en este repositorio la construcción inicial completa corresponde a 0.1.0 y cambiar ese número requiere autorización expresa, según [AGENTS.md](../../AGENTS.md). Auditar y mejorar no autoriza por sí mismo a declarar una versión nueva ni a publicar.

## Ejemplo trabajado paso a paso

Seis hallazgos **ficticios** y capacidad de 30 horas.

1. **Escribe los hallazgos de forma reproducible**, con gravedad G (1 a 3) y esfuerzo E en horas:

| ID | Hallazgo | G | E |
|---|---|---:|---:|
| H1 | Un laboratorio sube datos de ejemplo a un servicio externo sin avisar | 3 | 6 |
| H2 | Un comando documentado falla en entorno limpio | 3 | 2 |
| H3 | Dos ejercicios muestran la respuesta antes del intento | 2 | 4 |
| H4 | Duración anunciada de 3 h; medida de 7 h en una persona | 2 | 16 |
| H5 | Cinco enlaces internos rotos | 1 | 1 |
| H6 | Estilo desigual de tablas | 1 | 20 |

2. **Suma el esfuerzo total.** 6 + 2 + 4 + 16 + 1 + 20 = 49 horas. No cabe: faltan 19.
3. **Fija la regla antes de elegir.** Todo G = 3 entra. Después, por G descendente y, a igual G, por menor esfuerzo, mientras haya horas.
4. **Aplica.** H2 (2), H1 (6): 8 h. Luego H3 (4): 12 h. Luego H4 (16): 28 h. Luego H5 (1): 29 h. H6 no cabe. **Entran cinco, con 29 de 30 horas.**
5. **Cuestiona H4.** Se basa en una persona. Antes de gastar 16 horas rehaciendo un bloque, 3 horas permiten observar a tres personas más y 1 hora permite corregir ya el texto a «entre 3 y 7 horas en observaciones preliminares». Se divide el ítem: 4 horas ahora y el rediseño al backlog. Total: 29 − 16 + 4 = 17 horas, con 13 de margen para verificar.
6. **Define cierres.** H1 se cierra cuando el laboratorio corre sin red; H2, cuando otra persona ejecuta el comando en un clon nuevo; H5, cuando el verificador de enlaces devuelve cero.
7. **Declara incertidumbres.** «No sabemos si quien completa el programa retiene la competencia a 30 días. No hemos probado la ruta con lector de pantalla. La duración por bloque es una estimación con cuatro observaciones».

## Qué sostiene la evidencia y qué no

**Sostiene** que la transparencia, la evaluación por terceros y la corrección documentada forman parte de las prácticas propuestas para una ciencia más fiable (Munafò et al., 2017), y que los indicadores usados para decidir tienden a deformarse.

**No sostiene** que la regla de priorización del ejemplo sea óptima, ni que una auditoría sin hallazgos graves signifique que no existan. Sobre todo, ninguna auditoría interna de materiales permite afirmar que el programa enseña: esa es una pregunta empírica distinta, que aborda [B16C04](B16C04-medir-si-el-programa-ensena.md).

## Laboratorio guiado
Realiza auditoría de currículo, herramientas, fuentes y ética; prioriza las mejoras necesarias para completar la versión 0.1.0.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Presenta una defensa final y una lista honesta de incertidumbres.

## Producto evaluable
Informe de validación y backlog.

## Verificación
- ¿El producto cumple el objetivo «evaluar el sistema como un todo»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Convierte en hallazgo reproducible: «la parte de estadística está floja».

<details><summary>Solución</summary>

Por ejemplo: «B13C01, laboratorio guiado: el objetivo incluye medir transferencia y ninguna actividad ni columna del dataset sintético la mide. Para reproducir: leer el laboratorio y revisar los encabezados de `datasets/synthetic_learning.csv`». Tiene criterio, observación, ubicación y forma de comprobar; además sugiere una condición de cierre.

</details>

**Ejercicio 2 (intermedio).** Un tablero muestra: clases completadas sube 40 %, puntaje en prueba sin ayuda baja 6 puntos, satisfacción sube. Propón dos explicaciones y la siguiente evidencia que buscarías.

<details><summary>Solución</summary>

Primera: la asistencia se volvió más directa; completar cuesta menos y se aprende menos. Segunda: cambió la población, entraron personas con menos preparación que completan material introductorio. Siguiente evidencia: desglosar por pretest y por cohorte, revisar qué cambió en las pistas y repetir la prueba autónoma con formas equivalentes. La satisfacción no arbitra entre ambas.

</details>

**Ejercicio 3 (avanzado).** Diseña la sección «independencia de esta auditoría» para un informe en que auditaste tu propio bloque con ayuda del asistente que usaste para escribirlo.

<details><summary>Solución</summary>

Debe decir: quién escribió y quién auditó (la misma persona); qué asistente se usó en ambos momentos; qué comprobaciones no dependen de ellos (ejecución de comandos en entorno limpio, verificación de DOI contra un registro externo, enlaces comprobados por script); qué juicios sí dependen (claridad, adecuación del nivel, calidad de ejercicios) y por tanto quedan sin validar; y qué revisión externa se solicita, a quién y con qué pregunta. Conclusión proporcional: «verificado en lo mecánico, pendiente de revisión independiente en lo pedagógico».

</details>

## Errores frecuentes

1. **Aceptar el veredicto de quien produjo el material.** Coincide consigo mismo.
2. **Priorizar por facilidad.** Se cierran diez ítems triviales y sigue abierto el que puede dañar a alguien.
3. **Cerrar sin verificar.** Un arreglo que nadie volvió a probar es una hipótesis.
4. **Borrar las incertidumbres en la defensa final.** Quien defiende un trabajo gana credibilidad mostrando dónde termina lo que sabe.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Hallazgos | Opiniones | Reproducibles y localizados | Con evidencia externa al sistema |
| Cobertura | Solo currículo | Cuatro áreas | Búsqueda activa de daños |
| Priorización | Orden de aparición | Regla explícita | Regla aplicada y cuestionada |
| Defensa | Autoelogio | Incertidumbres listadas | Cada incertidumbre con método para resolverla |

## Fuentes de apoyo

- Campbell, D. T. (1979). *Assessing the impact of planned social change*. Evaluation and Program Planning. [DOI 10.1016/0149-7189(79)90048-X](https://doi.org/10.1016/0149-7189(79)90048-X) — Sostiene la cautela ante un sistema que se evalúa con los indicadores que optimiza. Lee la discusión sobre corrupción de indicadores.
- Munafò, M. R. et al. (2017). *A manifesto for reproducible science*. Nature Human Behaviour. [DOI 10.1038/s41562-016-0021](https://doi.org/10.1038/s41562-016-0021) — Sostiene transparencia y evaluación independiente como parte del sistema. Lee las secciones de reporte y evaluación.

## Para seguir

- [B16C04 — Medir si el programa enseña](B16C04-medir-si-el-programa-ensena.md): la pregunta empírica que la auditoría deja abierta.
- [B15C01 — Auditoría curricular no destructiva](../15-integraciones/B15C01-auditoria-curricular-no-destructiva.md): el método de mapeo para el área de currículo.
- [B14C01 — Integridad, autoría y datos](../14-etica-seguridad-y-gobernanza/B14C01-integridad-autoria-y-datos.md): el método de auditoría de citas para el área de fuentes.
- [Solución orientativa de B16C03](../../solutions/B16C03.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B16C02 · Preregistro y replicación](B16C02-preregistro-y-replicacion.md) | [Bloque 16](README.md) · [Índice](../INDEX.md) | [B16C04 · Medir si el programa enseña →](B16C04-medir-si-el-programa-ensena.md) |
<!-- /nav -->
