<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B02C01 · Niveles y prerrequisitos](B02C01-niveles-y-prerrequisitos.md) | [Bloque 02](README.md) · [Índice](../INDEX.md) | [B02C03 · Evidencia y niveles avanzados →](B02C03-evidencia-y-niveles-avanzados.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B02C02 — Reconocimiento de experiencia previa

Bloque: Marco de competencias · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Evitar repetición sin omitir brechas.

## Concepto y glosario
El diagnóstico de desempeño permite adaptar una ruta; experiencia declarada no sustituye evidencia actual.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura
Ingresan dos personas (ficticias) a la misma ruta de investigación aplicada. La primera trae doce años como desarrolladora y pide saltarse todo lo relativo a datos y programación. La segunda es enfermera, nunca ha programado y pide empezar «desde cero».

El diagnóstico de cinco tareas desordena ambas peticiones. La desarrolladora construye en veinte minutos un proceso de carga de datos impecable y luego interpreta como mejora una diferencia entre dos grupos autoseleccionados de 9 personas. La enfermera no sabe escribir un bucle, pero detecta de inmediato que un indicador de reingresos hospitalarios es engañoso porque excluye a quienes fallecieron.

Quien coordina tiene que decidir qué eximir. Si reconoce por currículum, ahorra tiempo a la primera y la envía a diseñar un estudio con una brecha que no sabe que tiene. Si no reconoce nada, obliga a ambas a repetir cosas que dominan y es probable que abandonen. La salida es eximir por componente, con evidencia actual, y dejar abierta la posibilidad de revocar la exención si aparece un fallo después.

> 💡 **Ejemplo breve.** Un desarrollador sénior puede omitir sintaxis básica si resuelve un caso nuevo, pero necesita demostrar estadística para investigar.

![Diagnóstico de cinco componentes y horas de formación asignadas a cada uno](../../assets/diagramas/clases/B02C02.svg)

## Conceptos clave en detalle

**Experiencia declarada.** Lo que una persona informa haber hecho o saber. *Definición operacional:* proviene de un currículum, una entrevista o un autoinforme, sin tarea presenciada. *Contraejemplo:* un repositorio propio que la persona modifica en vivo ante un requisito nuevo ya es desempeño.

**Evidencia actual de desempeño.** Resultado de una tarea realizada ahora, en condiciones conocidas. *Definición operacional:* material no visto, ayuda declarada, fecha y criterio de acierto previo. *Contraejemplo:* un certificado de hace ocho años acredita que algo ocurrió entonces; no informa de lo que la persona puede hacer hoy.

**Tarea auténtica.** Tarea que conserva las decisiones difíciles del trabajo real. *Definición operacional:* exige elegir método o detectar un problema no anunciado. *Contraejemplo:* «calcula la mediana de esta columna» comprueba una operación; no comprueba si la persona advertiría que la mediana es el estadístico equivocado.

**Exención por componente.** Dispensa de una parte de la ruta basada en evidencia sobre esa parte. *Definición operacional:* cada exención cita la tarea que la respalda. *Contraejemplo:* «es sénior, pasa al módulo avanzado» es una exención global por etiqueta.

**Brecha encubierta.** Carencia que la persona no percibe y que su desempeño en otras áreas tapa. *Definición operacional:* confianza alta y fallo en una tarea de ese componente. *Contraejemplo:* una carencia que la persona misma señala no está encubierta, y es mucho más barata de atender.

**Exención provisional.** Dispensa que puede revocarse ante evidencia posterior. *Definición operacional:* tiene escrita la condición de revisión. *Contraejemplo:* un reconocimiento definitivo otorgado con una sola tarea de diez minutos.

## Desarrollo

### Por qué la experiencia engaña en ambos sentidos
El conocimiento experto está organizado alrededor de los problemas del propio dominio. En un estudio clásico, Chi, Feltovich y Glaser (1981) observaron que personas expertas en física agrupaban problemas según principios, mientras que principiantes los agrupaban por rasgos superficiales. Esa organización es valiosa dentro del dominio y no viene con garantía fuera de él: la desarrolladora reconoce al instante una condición de carrera y puede no reconocer un sesgo de selección.

En la dirección opuesta, la instrucción que ayuda a principiantes puede estorbar a quien ya domina el tema, fenómeno descrito como efecto de inversión por pericia (Kalyuga et al., 2003). Repetir no es solo perder tiempo.

### Cómo se construye el diagnóstico
Cinco tareas bastan para empezar si cubren componentes distintos y cada una discrimina algo.

| Componente | Tarea | Qué trampa contiene | Tiempo |
|---|---|---|---|
| Manejo de datos | Unir dos tablas | Claves duplicadas | 15 min |
| Descripción | Resumir ingresos | Un valor extremo | 10 min |
| Inferencia | Valorar «el programa funcionó» | Grupos autoseleccionados | 15 min |
| Fuentes | Verificar tres referencias | Una no existe | 10 min |
| Comunicación | Informe de media página | El dato principal tiene una limitación grave | 15 min |

Son 65 minutos. Cada tarea se califica en tres niveles: no detecta el problema, lo detecta, lo detecta y lo resuelve.

### De la puntuación a la ruta

```mermaid
flowchart TD
    A[Tarea por componente] --> B{¿Detectó el problema?}
    B -->|No| C[Cursar el componente completo]
    B -->|Sí| D{¿Lo resolvió sin ayuda?}
    D -->|No| E[Cursar solo práctica guiada]
    D -->|Sí| F[Exención provisional]
    F --> G{¿Fallo atribuible en una clase posterior?}
    G -->|Sí| E
    G -->|No| H[Mantener la exención]
```

### Equidad y límites
Un diagnóstico puede medir familiaridad con su propio formato, con el idioma o con la prisa. Conviene separar el tiempo registrado (dato informativo) del criterio de acierto, ofrecer adaptaciones de acceso cuando correspondan y permitir un segundo intento con material equivalente. También conviene decir qué no es esto: los sistemas formales de reconocimiento de aprendizajes previos para créditos o títulos dependen de cada institución y país, con normas que cambian y deben consultarse en su fuente vigente. Este programa no otorga grados ni acredita.

## Ejemplo trabajado paso a paso
Diagnóstico de la desarrolladora. Datos **ficticios**; escala 0 = no detecta, 1 = detecta, 2 = detecta y resuelve.

1. **Fija la regla antes de medir.** 2 = exención provisional; 1 = solo práctica; 0 = componente completo.
2. **Asigna el costo de cada componente en la ruta.** Componente completo: 12 horas. Solo práctica: 5 horas. Exención: 0 horas. Con cinco componentes, la ruta sin diagnóstico cuesta 60 horas.
3. **Aplica y califica.** Datos: 2. Descripción: 2. Inferencia: 0. Fuentes: 1. Comunicación: 1.
4. **Traduce a horas.** 0 + 0 + 12 + 5 + 5 = 22 horas.
5. **Suma el costo del diagnóstico.** 65 minutos de tareas más 55 de corrección y conversación: 2 horas. Total: 24 horas.
6. **Calcula el ahorro.** 60 − 24 = 36 horas, un 60 % menos.
7. **Compara con la petición original.** Ella pidió eximirse de datos, descripción e inferencia, porque «trabaja con métricas». Se le conceden dos y se le niega la que era una brecha encubierta.
8. **Escribe la condición de revisión.** Si en el primer proyecto produce un resumen con un estadístico inadecuado, la exención de descripción pasa a práctica guiada.
9. **Registra el portafolio.** Cinco productos, su calificación, fecha, tiempo y ayuda usada. En seis meses, ese registro permite discutir la decisión sin depender de la memoria de nadie.

## Laboratorio guiado
Diseña una evaluación de cinco tareas auténticas con niveles y criterios.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Resuelve una tarea nueva en tiempo registrado, sin IA.

## Producto evaluable
Portafolio diagnóstico y ruta adaptada.

## Verificación
- ¿El producto cumple el objetivo «evitar repetición sin omitir brechas»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Qué sostiene la evidencia y qué no
**Se sostiene** que la pericia es en buena medida específica de dominio y que el nivel previo modifica qué tipo de instrucción resulta útil.

**Es incierto** cuántas tareas hacen falta para decidir una exención con error aceptable. Una tarea por componente es poco para una decisión irreversible; por eso aquí las exenciones son provisionales.

**No se sostiene** que un diagnóstico breve mida «la capacidad» de una persona ni que sirva para selección laboral o admisión. Tampoco que el ahorro de horas del ejemplo sea generalizable: está construido con supuestos ficticios.

## Ejercicios graduados

**1. Básico.** ¿Qué es evidencia actual y qué experiencia declarada? (a) Un título de máster. (b) Depurar en vivo una consulta ajena. (c) Una carta de recomendación. (d) Revisar hoy un manuscrito y detectar un denominador erróneo.

<details><summary>Solución</summary>

(b) y (d) son evidencia actual: tarea presenciada ahora. (a) acredita un logro pasado y (c) es el testimonio de un tercero sobre desempeño pasado. Ambas pueden orientar qué diagnosticar primero; ninguna basta para eximir un componente.
</details>

**2. Intermedio.** Convierte «¿sabes hacer gráficos?» en una tarea auténtica de 15 minutos con criterio de tres niveles.

<details><summary>Solución</summary>

Entrega un gráfico de barras con el eje vertical iniciado en 95 que hace parecer enorme una subida de 96 a 98, y pide: «Este gráfico va a una presentación mañana. Déjalo listo». Nivel 0: cambia colores o etiquetas. Nivel 1: señala que el eje exagera. Nivel 2: lo rehace de forma que la magnitud se lea bien y explica la elección. La petición no anuncia el problema; eso es lo que la hace auténtica.
</details>

**3. Avanzado.** Una persona obtiene 2 en inferencia con una tarea de ensayo clínico, su área. Debe cursar un proyecto sobre series temporales de ventas. ¿Eximes inferencia?

<details><summary>Solución</summary>

No por completo. La evidencia respalda inferencia en un tipo de diseño que conoce; el proyecto introduce autocorrelación, tendencia y estacionalidad, donde fallan hábitos válidos con pacientes independientes. Decisión razonable: exención provisional de fundamentos y una segunda tarea de 15 minutos con dos series con tendencia que correlacionan sin relación causal. Si la resuelve, exención; si no, práctica guiada acotada a series. El principio: la exención llega hasta donde llega la tarea que la respalda.
</details>

## Errores frecuentes
- **Eximir por cargo o años.** La etiqueta resume exposición, no desempeño en el componente concreto.
- **Anunciar la trampa.** Si la consigna dice «busca el sesgo», ya no mides si la persona lo habría buscado.
- **Calificar el estilo.** Una respuesta elocuente puede no haber detectado nada.
- **Confundir rapidez con dominio.** El tiempo informa, pero quien verifica tarda más.
- **Hacer irreversible la exención.** Sin condición de revisión, un error de diagnóstico se arrastra hasta el proyecto final.
- **Reutilizar las mismas tareas.** Una vez conocidas, miden memoria de la tarea.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Tareas | Preguntas de recuerdo | Cinco tareas auténticas | Cada una con trampa no anunciada y versión equivalente |
| Criterios | Impresión general | Tres niveles definidos antes | Probados con dos calificadores |
| Decisiones | Exención global | Por componente, con evidencia citada | Provisionales, con condición de revisión |
| Ruta adaptada | Igual para todos | Refleja las brechas | Estima horas y costo del propio diagnóstico |

## Fuentes de apoyo
- Chi, M. T. H., Feltovich, P. J. y Glaser, R. (1981). *Categorization and representation of physics problems by experts and novices*. Cognitive Science, 5(2), 121–152. [DOI](https://doi.org/10.1207/s15516709cog0502_2) — Sostiene que expertos y principiantes representan distinto los problemas; lee los experimentos de clasificación.
- Kalyuga, S., Ayres, P., Chandler, P. y Sweller, J. (2003). *The expertise reversal effect*. Educational Psychologist, 38(1), 23–31. [DOI](https://doi.org/10.1207/S15326985EP3801_4) — Sostiene por qué repetir instrucción ya dominada puede perjudicar.

## Para seguir
- [B02C01 — Niveles y prerrequisitos](B02C01-niveles-y-prerrequisitos.md): el grafo sobre el que se ubica este diagnóstico.
- [B01C02 — Metacognición y objetivos](../01-fundamentos-y-cognicion/B01C02-metacognicion-y-objetivos.md): la versión autoadministrada.
- [B08C03 — Validez y confiabilidad](../08-evaluacion/B08C03-validez-y-confiabilidad.md): cuánto puedes creerle a una puntuación.
- [Solución orientativa de la prueba de autonomía](../../solutions/B02C02.md). Ábrela solo después de resolver tu tarea sin IA.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B02C01 · Niveles y prerrequisitos](B02C01-niveles-y-prerrequisitos.md) | [Bloque 02](README.md) · [Índice](../INDEX.md) | [B02C03 · Evidencia y niveles avanzados →](B02C03-evidencia-y-niveles-avanzados.md) |
<!-- /nav -->
