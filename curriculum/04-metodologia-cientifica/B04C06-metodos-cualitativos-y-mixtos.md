<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C05 · Inferencia causal](B04C05-inferencia-causal.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C07 · Muestreo y potencia →](B04C07-muestreo-y-potencia.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B04C06 — Métodos cualitativos y mixtos

Bloque: Metodología científica · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Producir y auditar evidencia cualitativa.

## Concepto y glosario
La investigación cualitativa estudia significados, prácticas y procesos a partir de material como entrevistas, observaciones o documentos, mediante un trabajo de interpretación que debe poder examinarse. Un diseño mixto combina componentes cualitativos y cuantitativos e integra sus resultados para responder algo que ninguno contesta solo.

**En palabras sencillas:** un porcentaje te dice cuánta gente dejó de usar una herramienta; una buena entrevista puede decirte qué le pasó el día que la dejó.

![Tabla que alinea resultados de encuesta, hallazgos de entrevistas y la inferencia conjunta del ejemplo ficticio](../../assets/diagramas/clases/B04C06.svg)

## Caso de apertura

Una facultad puso a disposición un asistente de escritura. La analítica muestra que el 60 % de quienes lo probaron no volvió después de la segunda semana. El decano tiene una explicación —falta de capacitación— y un presupuesto listo para talleres.

Le encargan a una investigadora confirmar la hipótesis con doce entrevistas. Ella transcribe, pasa las transcripciones por un modelo de lenguaje y obtiene en cuatro minutos cinco temas pulcros, el primero de los cuales es «necesidad de capacitación». Antes de enviarlos relee tres entrevistas completas. En dos, la persona dice que dejó de usar el asistente porque temía que la acusaran de plagio. El modelo había codificado esos pasajes como «falta de conocimiento sobre la herramienta».

Ahora debe decidir. Puede entregar los cinco temas, que agradan a quien encargó el estudio. Puede entregar su propia lectura, a riesgo de que se la tache de subjetiva. O puede construir un análisis en el que cualquiera pueda ir de cada conclusión a los pasajes que la sostienen y a los que la contradicen. Solo la tercera opción resiste la pregunta «¿y eso de dónde lo sacaste?».

## Conceptos clave en detalle

**Código.** Etiqueta asignada a un segmento de material porque instancia algo relevante para la pregunta. *Definición operacional:* tiene nombre, definición, regla de cuándo aplica, regla de cuándo no y un ejemplo. *Contraejemplo:* «opiniones» como código; cabe todo.

**Tema.** Patrón de significado construido a partir de varios códigos y que dice algo sobre la pregunta. *Definición operacional:* se enuncia como una afirmación discutible. *Contraejemplo:* «la capacitación» es un asunto; «dejar de usar la herramienta protege de una sospecha de fraude» es un tema.

**Caso negativo.** Material que contradice o complica la interpretación en curso. *Definición operacional:* se buscó de manera activa y se reporta qué se hizo con él. *Contraejemplo:* elegir para el informe solo las citas que ilustran bien.

**Rastro de auditoría.** Cadena documentada desde el material hasta las conclusiones: versiones del libro de códigos, decisiones, memos. *Definición operacional:* un tercero puede elegir una conclusión y recuperar en minutos sus pasajes de apoyo. *Contraejemplo:* un informe final impecable y ningún archivo intermedio.

**Integración.** Operación por la que resultados cualitativos y cuantitativos se conectan para producir una inferencia conjunta. *Definición operacional:* existe un punto identificable del diseño donde uno informa al otro o donde se comparan. *Contraejemplo:* un informe con un capítulo de encuesta y otro de entrevistas que nunca se mencionan.

## Desarrollo

### Producir: de la conversación al material

La calidad se decide antes del análisis. Una guía de entrevista pide episodios antes que opiniones: «cuéntame la última vez que abriste el asistente» produce material; «¿te parece útil?» produce cortesía. El consentimiento informa de qué se graba, quién lo verá y si algún texto será procesado por un servicio externo de IA; en muchos contextos se requiere además revisión ética institucional, y conviene comprobar las normas vigentes que te apliquen. La anonimización se hace antes de compartir, y recuerda que una combinación de cargo y anécdota puede identificar a alguien sin nombrarlo.

### Analizar: un ciclo, no una extracción

Braun y Clarke (2006) describen el análisis temático en seis fases: familiarización, generación de códigos iniciales, búsqueda de temas, revisión, definición y denominación, y redacción. Las fases son recursivas. Los temas no «emergen» solos: los construye alguien con una pregunta, y por eso hay que documentar cómo.

```mermaid
flowchart TD
    A[Leer material completo] --> B[Codificar segmentos]
    B --> C[Libro de codigos versionado]
    C --> D[Proponer temas]
    D --> E[Buscar casos negativos]
    E -->|Obligan a cambiar| C
    E -->|El tema resiste o se acota| F[Definir tema con pasajes]
    F --> G[Informe con rastro de auditoria]
```

### Auditar: qué revisar en un análisis ajeno o propio

| Pregunta de auditoría | Señal de alarma |
|---|---|
| ¿A quién se entrevistó y quién falta? | Solo usuarios satisfechos o localizables |
| ¿Puedo ir de un tema a sus pasajes? | Citas sin identificador de entrevista y turno |
| ¿Qué contradice el tema? | Ningún caso negativo reportado |
| ¿De cuántas personas sale? | Tres citas memorables de la misma persona |
| ¿Qué hizo la IA? | Codificación automática sin revisión ni registro |
| ¿Desde dónde mira quien analiza? | Relación con el programa evaluado no declarada |

COREQ (Tong, Sainsbury y Craig, 2007) es una lista de 32 ítems para reportar entrevistas y grupos focales, útil como recordatorio de qué debe constar. Cumplirla no vuelve bueno un análisis.

### El acuerdo entre codificadores y el papel de la IA

Cuando los códigos son relativamente descriptivos, que dos personas codifiquen la misma muestra revela definiciones ambiguas. En enfoques más interpretativos, incluidos desarrollos posteriores de Braun y Clarke, se discute que la fiabilidad entre codificadores sea el criterio adecuado. Declara cuál es tu enfoque antes de invocar un coeficiente.

Un modelo de lenguaje puede servir como segundo lector que propone segmentos pasados por alto o busca posibles casos negativos. Tiende a resumir hacia categorías frecuentes y amables, como en el caso de apertura. Regla mínima: ningún tema se sostiene con pasajes que una persona no haya leído en contexto.

### Mezclar

Fetters, Curry y Creswell (2013) distinguen diseños básicos según el orden: explicativo secuencial (primero cuantitativo, luego cualitativo para explicar), exploratorio secuencial (primero cualitativo, luego cuantitativo para medir lo hallado) y convergente (ambos en paralelo y se comparan). Una herramienta sencilla de integración es la *presentación conjunta*: una tabla que pone en la misma fila un resultado numérico, el hallazgo cualitativo correspondiente y la inferencia que sale de leerlos juntos, incluida la discordancia.

## Ejemplo trabajado paso a paso

Material y cifras **ficticios**, continuando el caso.

1. **Punto de partida cuantitativo.** 200 personas probaron el asistente y 120 no volvieron: 60 %.
2. **Muestreo.** Se eligen 12 entrevistas: 6 de quienes dejaron y 6 de quienes siguieron, variando por facultad.
3. **Codificación v1.** Código «falta de conocimiento»: aparece en 7 de 12 entrevistas.
4. **Caso negativo.** Dos personas con ese código habían dado talleres sobre la herramienta. La definición no se sostiene.
5. **Libro de códigos v2.** Se divide en «no sabe cómo usarla» (3 entrevistas) y «no sabe si le está permitido» (4 entrevistas). Comprobación: 3 + 4 = 7.
6. **Tema.** «La incertidumbre sobre qué cuenta como plagio convierte dejar de usar la herramienta en la opción segura». Se asocian los turnos que lo sostienen y una entrevista que lo complica: alguien con la misma duda siguió usándola porque su docente puso las reglas por escrito.
7. **Presentación conjunta.** Se envía una encuesta breve a los 120 que dejaron; responden 80, de los cuales 36 marcan «miedo a una acusación» (45 % de quienes responden) y 16, «no sé usarla» (20 %). Fila de integración: ambas fuentes apuntan a reglas de uso antes que a talleres, con la cautela de que un tercio no respondió.
8. **Decisión.** Publicar una política de uso por curso, mantener un taller pequeño y medir de nuevo el retorno a la segunda semana. Las entrevistas no estiman prevalencias; la encuesta no explica el mecanismo.

## Qué sostiene la evidencia y qué no

**Sostiene por consenso metodológico** que el análisis cualitativo requiere procedimiento explícito y reporte suficiente para evaluarlo (Braun y Clarke, 2006; Tong, Sainsbury y Craig, 2007), y que un diseño mixto se justifica por su integración (Fetters, Curry y Creswell, 2013).

**No sostiene** que doce entrevistas permitan estimar qué porcentaje de una población piensa algo, ni que sean «anécdotas» sin valor inferencial. Tampoco sostiene que la codificación asistida por IA sea equivalente a la humana: depende de material, tarea y modelo, y debe auditarse en cada uso.

## Laboratorio guiado
Trabaja con material propio y no sensible: tres entradas de tu registro de aprendizaje, o dos entrevistas de 15 minutos con consentimiento.

1. Escribe la pregunta y el criterio de selección del material.
2. Lee todo antes de etiquetar nada y redacta un memo de diez líneas.
3. Construye un libro de cuatro códigos con regla de inclusión y de exclusión.
4. Codifica, propone un tema como afirmación discutible y busca activamente un caso negativo.
5. Solo después, pide a una IA segmentos que podrían contradecir tu tema, sin enviar datos personales, y registra qué aceptaste.

## Autonomía y transferencia
Sin IA: un informe concluye, a partir de 8 entrevistas a docentes que se ofrecieron como voluntarios, que «el profesorado ha adoptado con entusiasmo la IA». Audita la frase: qué falta saber, qué caso negativo buscarías y cómo la reescribirías.

## Producto evaluable
Paquete de auditoría: guía o criterio de selección, libro de códigos versionado, un tema con sus pasajes identificados, un caso negativo tratado y declaración de uso de IA.

## Verificación
- ¿Se puede ir de la conclusión a los pasajes en menos de cinco minutos?
- ¿Se buscó material en contra?
- ¿Las afirmaciones respetan lo que el muestreo permite decir?
- ¿Se protegió la identidad y se declaró el procesamiento externo?

## Ejercicios graduados

**Ejercicio 1 (básico).** Reescribe tres preguntas de entrevista para que pidan episodios: (a) «¿confías en la IA?»; (b) «¿te ayuda a estudiar?»; (c) «¿crees que deberían prohibirla?».

<details><summary>Solución</summary>

(a) «Cuéntame la última vez que una respuesta de la IA te hizo comprobar algo por otro lado». (b) «Llévame por tu última sesión de estudio en la que la usaste, desde que abriste los apuntes». (c) «¿Recuerdas algún momento en este curso en que hubieras preferido que no estuviera permitida? ¿Qué pasó?». Las tres anclan la respuesta en algo ocurrido y reducen la opinión de compromiso.

</details>

**Ejercicio 2 (intermedio).** Dos personas codifican 40 segmentos con el código «pide permiso»: ambas lo aplican en 10, ambas no lo aplican en 22 y discrepan en 8. Calcula el acuerdo observado y describe qué harías con los 8.

<details><summary>Solución</summary>

Acuerdo: (10 + 22)/40 = 80 %. Los 8 desacuerdos se leen uno a uno y se agrupan por causa. Si, por ejemplo, la mayoría son casos en que la persona informa que usó la herramienta sin preguntar, la definición no decía si la ausencia de permiso cuenta. Se reescribe la regla, se anota la versión y se prueba sobre segmentos nuevos. El porcentaje solo, sin corrección por azar y sin lectura de discrepancias, dice poco.

</details>

**Ejercicio 3 (avanzado).** En un diseño convergente, la encuesta indica que el 85 % está «satisfecho» con la retroalimentación automática y las entrevistas describen de forma repetida que nadie la usa para revisar su trabajo. Construye la fila de una presentación conjunta, tres explicaciones de la discordancia y el dato que pedirías.

<details><summary>Solución</summary>

Fila: cuantitativo, 85 % satisfecho; cualitativo, se recibe y no se usa; inferencia conjunta, la satisfacción no sirve como indicador de uso. Explicaciones: la pregunta de encuesta midió agrado por recibir algo rápido; respondieron la encuesta personas distintas de las entrevistadas; hay deseabilidad social porque encuesta el propio docente. Dato a pedir: historial de versiones de los trabajos para ver si hubo cambios relacionados con la retroalimentación. La discordancia es un resultado y se reporta; promediarla en «resultados mixtos» la desperdicia.

</details>

## Errores frecuentes

- **Buscar citas para una conclusión previa.** Siempre aparecen; por eso el procedimiento exige buscar el caso negativo.
- **Convertir menciones en porcentajes poblacionales.** «El 58 % opina» a partir de 12 personas elegidas a propósito no tiene sentido inferencial.
- **Delegar la codificación completa a un modelo.** Se pierde la lectura en contexto y se hereda su preferencia por categorías habituales.
- **Subir transcripciones identificables a un servicio externo.** Es un problema de consentimiento y privacidad anterior a cualquier ganancia de tiempo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Material | Opiniones genéricas | Episodios y criterio de selección | Variación deliberada con quién falta declarado |
| Códigos | Etiquetas sin definir | Reglas de inclusión y exclusión | Historial de cambios con motivo |
| Temas | Sustantivos | Afirmaciones con pasajes | Acotados tras un caso negativo |
| Integración | Dos informes paralelos | Presentación conjunta | Discordancia explicada y contrastable |
| Ética y trazabilidad | No se mencionan | Consentimiento y anonimización | Uso de IA auditado paso a paso |

## Fuentes de apoyo

- Braun, V. y Clarke, V. (2006). *Using thematic analysis in psychology*. Qualitative Research in Psychology. [DOI](https://doi.org/10.1191/1478088706qp063oa) — Sostiene el ciclo de análisis de la clase; lee la descripción de las seis fases.
- Tong, A., Sainsbury, P. y Craig, J. (2007). *Consolidated criteria for reporting qualitative research (COREQ): a 32-item checklist for interviews and focus groups*. International Journal for Quality in Health Care. [DOI](https://doi.org/10.1093/intqhc/mzm042) — Respalda la auditoría del reporte; usa la lista de ítems como control final.
- Fetters, M. D., Curry, L. A. y Creswell, J. W. (2013). *Achieving Integration in Mixed Methods Designs—Principles and Practices*. Health Services Research. [DOI](https://doi.org/10.1111/1475-6773.12117) — Respalda diseños mixtos y presentaciones conjuntas; lee la parte sobre integración en el reporte.

## Para seguir

- Antes: [B04C03 · Diseño y análisis](B04C03-diseno-y-analisis-de-investigacion.md) y [B04C04 · Validez y amenazas a la inferencia](B04C04-validez-y-amenazas-a-la-inferencia.md).
- Después: [B04C07 · Muestreo y potencia](B04C07-muestreo-y-potencia.md), que retoma cuántos casos bastan, y [B06C04 · Gestión de referencias y notas](../06-motor-de-conocimiento/B06C04-gestion-de-referencias-y-notas.md).
- Solución orientativa: [B04C06](../../solutions/B04C06.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C05 · Inferencia causal](B04C05-inferencia-causal.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C07 · Muestreo y potencia →](B04C07-muestreo-y-potencia.md) |
<!-- /nav -->
