<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C01 · Recuperación activa y práctica espaciada](B03C01-recuperacion-activa-y-practica-espaciada.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B03C03 · Transferencia e intercalado →](B03C03-transferencia-e-intercalado.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B03C02 — Tutoría socrática y andamiaje

Bloque: Metodologías de aprendizaje · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Usar pistas sin delegar la solución.

## Concepto y glosario
La tutoría socrática plantea preguntas para explicitar el razonamiento; el andamiaje se retira gradualmente.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura
Un estudiante (caso ficticio) debe escribir una función que fusione intervalos de reservas de una sala: recibe `[9,11], [10,12], [14,15]` y debe devolver `[9,12], [14,15]`. Lleva veinte minutos atascado y abre un asistente de IA con la instrucción: «Sé mi tutor, no me des la solución».

El asistente empieza bien: «¿Qué tendría que ser cierto para que dos intervalos se unan?». El estudiante responde a medias. Segunda pregunta. Responde «no sé». Tercera: «Piensa qué pasaría si los ordenaras por hora de inicio y compararas cada uno con el anterior, quedándote con el máximo de los finales». Eso ya es la solución entera con signos de interrogación. El estudiante la transcribe, pasa las pruebas y cierra la sesión convencido de haberla resuelto. Al día siguiente no puede fusionar rangos de fechas de vacaciones, que es el mismo problema.

La decisión difícil es del tutor, humano o máquina: cuánta ayuda dar cuando la persona está atascada. Poca, y abandona. Mucha, y el trabajo lo hace otro. Esta clase propone decidir de antemano una escala de pistas, registrar cuál se usó y comprobar al final sin ninguna.

> 💡 **Ejemplo breve.** En vez de generar una función, el tutor pregunta cuáles son entradas, invariantes y casos límite.

![Escalera de tres pistas graduadas después de un intento sin ayuda](../../assets/diagramas/clases/B03C02.svg)

## Conceptos clave en detalle

**Andamiaje.** Apoyo temporal que permite realizar una tarea que la persona aún no puede completar sola, ajustado a su desempeño y retirado al crecer este. Wood, Bruner y Ross (1976) introdujeron la metáfora en el estudio de la tutoría. *Definición operacional:* la ayuda disminuye entre intentos sucesivos en función de lo observado. *Contraejemplo:* una plantilla que se usa igual el primer día y el último es una herramienta permanente.

**Tutoría socrática.** Conducción del razonamiento mediante preguntas que hacen explícitos supuestos y pasos. *Definición operacional:* la pregunta admite más de una respuesta y obliga a la persona a aportar contenido. *Contraejemplo:* «¿no crees que deberías ordenar primero?» es una instrucción con entonación interrogativa.

**Pista graduada.** Ayuda perteneciente a una secuencia ordenada por cuánto revela. *Definición operacional:* está escrita antes de la sesión y tiene un nivel asignado. *Contraejemplo:* improvisar ayudas cada vez más explícitas a medida que sube la frustración no produce una escala.

**Fuga de solución.** Entrega, dentro de una pista, de la decisión que la tarea pretendía entrenar. *Definición operacional:* tras leerla, alguien que no entendió el problema puede completarlo por transcripción. *Contraejemplo:* recordar la sintaxis para ordenar una lista no es fuga si el objetivo era decidir que hay que ordenar.

**Desvanecimiento.** Retiro planificado del apoyo. *Definición operacional:* existe un criterio escrito para bajar un nivel en el problema siguiente. *Contraejemplo:* quitar toda la ayuda de golpe el día del examen.

**Transcripción anotada.** Registro de la sesión con marcas de quién aportó cada paso. *Definición operacional:* cada decisión clave está etiquetada como propia, inducida por pregunta o entregada. *Contraejemplo:* guardar el chat sin anotar no permite distinguir después.

## Desarrollo

### Una escala de tres pistas
El laboratorio pide tres niveles. Una construcción que funciona para muchos problemas:

| Nivel | Qué hace la pista | Ejemplo con intervalos | Qué conserva la persona |
|---|---|---|---|
| 1. Orientar | Dirige la atención | «Dibuja los tres intervalos sobre una línea» | Todas las decisiones |
| 2. Acotar | Reduce el espacio de búsqueda | «¿Cambiaría algo si llegaran en otro orden?» | El método |
| 3. Mostrar un paso | Resuelve una pieza | «Ordena por inicio. Decide tú cuándo dos se unen» | La condición de fusión y los casos límite |

Ningún nivel entrega la solución completa. Si tras el 3 no hay avance, el diagnóstico es que falta un prerrequisito ([B02C01](../02-marco-de-competencias/B02C01-niveles-y-prerrequisitos.md)) y lo que corresponde es estudiar un ejemplo resuelto.

### La regla de contingencia
El mecanismo central es responder a lo que la persona acaba de hacer: si falla, subir un nivel; si acierta, bajar uno en el paso siguiente.

```mermaid
flowchart TD
    A[Intento sin ayuda, con tiempo acordado] --> B{¿Avanza?}
    B -->|Sí| C[Pedir que explique por qué funciona]
    B -->|No| D[Pedir que diga dónde se detiene]
    D --> E[Dar la pista del nivel siguiente]
    E --> F{¿Avanza?}
    F -->|Sí| C
    F -->|No, quedan niveles| E
    F -->|No, sin niveles| G[Revisar prerrequisitos]
    C --> H[Problema semejante sin pistas]
```

### Cuando el tutor es un modelo de lenguaje
Los asistentes generales tienden a ser serviciales, y la forma más directa de serlo es resolver. Tres medidas reducen la fuga: escribir tú la escala y pegarla en la instrucción; pedir que haga una sola pregunta por turno y espere; y prohibir que nombre el algoritmo o escriba código antes de que tú lo hagas. Aun así, audita: relee la sesión y etiqueta qué fue tuyo.

La precaución tiene respaldo experimental. Bastani et al. (2025), en un estudio con estudiantes de secundaria en matemáticas, observaron que el acceso a un asistente sin salvaguardas mejoraba el desempeño durante la práctica y empeoraba el posterior sin acceso, y que un diseño con pistas mitigaba en gran medida ese daño.

### Límites
La tutoría por preguntas es lenta y puede ser exasperante para quien necesita un dato puntual. Con conocimiento arbitrario (un nombre de parámetro, una convención) preguntar no ayuda: se informa. Y hay situaciones de trabajo en que el objetivo legítimo es entregar, no aprender; ahí delegar puede ser correcto. Lo que no es correcto es registrar esa entrega como evidencia de aprendizaje.

## Ejemplo trabajado paso a paso
Sesión rehecha sobre el problema de intervalos. Datos **ficticios**.

1. **Fija el objetivo de la sesión.** Decidir la condición de fusión y sus casos límite. La sintaxis no es el objetivo y puede consultarse.
2. **Intento sin ayuda, 10 minutos.** Compara todos los pares; falla con `[1,3], [6,8], [2,7]`.
3. **Pista 1, minuto 10.** «Dibuja ese caso». Ve que el tercero une a los otros dos.
4. **Pista 2, minuto 16.** «¿Y si llegaran en otro orden?». Propone por sí mismo ordenar por inicio.
5. **Trabajo propio, minutos 16 a 31.** Escribe la condición `inicio <= fin_actual`. Descubre con `[1,10], [2,3]` que debe conservar el máximo de los finales. No usa la pista 3.
6. **Explicación.** Se le pide justificar por qué basta comparar con el último intervalo fusionado. Responde que, ordenados por inicio, ninguno posterior puede tocar a uno ya cerrado sin tocar al actual.
7. **Anota la transcripción.** Cuatro decisiones: representar el problema (inducida por pista 1), ordenar (inducida por pista 2), condición de fusión (propia), máximo de finales (propia).
8. **Prueba de retiro.** Dos días después, rangos de vacaciones con fechas, sin pistas, 25 minutos. Lo resuelve en 19 y falla en un caso: dos periodos contiguos, donde la regla de negocio decide si se unen.
9. **Conclusión acotada.** Puede producir el método con otro contexto. Queda pendiente preguntar por la semántica de los extremos antes de codificar.

## Laboratorio guiado
Resuelve un caso con una escala de tres pistas, registrando cuándo las usaste.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Resuelve un problema de estructura semejante sin pistas.

## Producto evaluable
Transcripción anotada y solución autónoma.

## Verificación
- ¿El producto cumple el objetivo «usar pistas sin delegar la solución»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Qué sostiene la evidencia y qué no
**Se sostiene** que la tutoría con interacción paso a paso puede producir mejoras sustanciales, y que no toda la ventaja requiere un tutor humano: la revisión de VanLehn (2011) encontró efectos de sistemas tutores basados en pasos cercanos a los de la tutoría humana. También hay evidencia experimental de que la ayuda irrestricta de IA puede mejorar la práctica y perjudicar el aprendizaje.

**Es incierto** en qué medida esos resultados se trasladan a adultos, a otras materias y a modelos actuales, que cambian con rapidez.

**No se sostiene** que escribir «sé socrático» en una instrucción garantice tutoría, ni que tres niveles sean un número especial.

## Ejercicios graduados

**1. Básico.** ¿Cuáles de estas intervenciones son fuga de solución, si el objetivo es aprender a encontrar un error de índice fuera de rango? (a) «¿Qué valor tiene `i` en la última vuelta?». (b) «Cambia `<=` por `<`». (c) «¿Probaste con una lista de un elemento?».

<details><summary>Solución</summary>

Solo (b): entrega la corrección y puede aplicarse sin entender nada. (a) acota dónde mirar y deja el diagnóstico a la persona. (c) orienta hacia un caso límite. La prueba es siempre la misma: ¿se puede completar la tarea por transcripción después de leerla?
</details>

**2. Intermedio.** Escribe tres pistas graduadas para alguien que debe calcular qué porcentaje de usuarios volvió en febrero, dadas las listas de usuarios de enero y febrero.

<details><summary>Solución</summary>

Nivel 1: «Invéntate cinco usuarios en enero y cuatro en febrero y contéstalo a mano». Nivel 2: «En tu ejemplo, ¿sobre cuántas personas estás calculando el porcentaje?». Nivel 3: «El numerador son quienes aparecen en ambas listas. Decide tú el denominador y qué haces con los duplicados». Orden correcto: cada nivel revela más y ninguno da la fórmula completa. El denominador se reserva porque es la decisión donde suele estar el error.
</details>

**3. Avanzado.** Una plataforma informa que, con su tutor de IA, el 94 % de los ejercicios se completa, frente al 61 % sin él, y concluye que enseña mejor. Diseña la medición que falta.

<details><summary>Solución</summary>

Completar con ayuda disponible mide el sistema persona más tutor. Falta el desempeño posterior sin tutor. Diseño: asignación aleatoria a tutor con escala de pistas, tutor irrestricto o práctica sin IA; mismo tiempo; a la semana, prueba común sin ninguna ayuda con problemas isomorfos y alguno de transferencia. Resultado principal fijado antes: aciertos en esa prueba. Secundarios: abandono y número de pistas. Reportar el abandono es necesario, porque si en una condición se van quienes más sufren, su promedio mejora artificialmente.
</details>

## Errores frecuentes
- **Preguntas que contienen la respuesta.** Se sienten socráticas y entrenan a transcribir.
- **Dar la primera pista a los treinta segundos.** Sin un intento propio no hay información sobre dónde ayudar.
- **Subir la ayuda por impaciencia.** El criterio debe ser el desempeño observado.
- **No retirar el andamio.** Si nunca hay un problema sin pistas, no sabes qué se aprendió.
- **Confiar en la autoevaluación tras la sesión.** Haber seguido una buena conversación produce sensación de dominio.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Escala de pistas | Improvisada | Tres niveles escritos antes | Reserva explícitamente la decisión central |
| Uso | Pide la solución | Intenta antes de cada pista | Registra minuto, nivel y efecto |
| Transcripción | Sin anotar | Decisiones etiquetadas | Identifica una fuga y la reescribe |
| Solución autónoma | No hay | Problema semejante sin pistas | Diferida y con contexto distinto |

## Fuentes de apoyo
- Wood, D., Bruner, J. S. y Ross, G. (1976). *The role of tutoring in problem solving*. Journal of Child Psychology and Psychiatry, 17(2), 89–100. [DOI](https://doi.org/10.1111/j.1469-7610.1976.tb00381.x) — Origen de la noción de andamiaje; lee la descripción de las funciones del tutor.
- VanLehn, K. (2011). *The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems*. Educational Psychologist, 46(4), 197–221. [DOI](https://doi.org/10.1080/00461520.2011.611369) — Sostiene la comparación entre granularidades de tutoría.
- Bastani, H. et al. (2025). *Generative AI without guardrails can harm learning: Evidence from high school mathematics*. PNAS, 122(26). [DOI](https://doi.org/10.1073/pnas.2422633122) — Evidencia sobre ayuda de IA irrestricta frente a ayuda por pistas; lee diseño y resultados.

## Para seguir
- [B03C05 — Ejemplos resueltos y desvanecimiento](B03C05-ejemplos-resueltos-y-desvanecimiento.md): qué hacer antes de que las pistas tengan sentido.
- [B05C02 — Prompts, contexto y trazabilidad](../05-agentes-e-ia/B05C02-prompts-contexto-y-trazabilidad.md): cómo escribir y registrar la instrucción al tutor.
- [B09C03 — Agencia humana y límites de ayuda](../09-independencia-cognitiva/B09C03-agencia-humana-y-limites-de-ayuda.md): cuándo delegar es legítimo.
- [Solución orientativa de la prueba de autonomía](../../solutions/B03C02.md). Ábrela solo después de resolver tu problema sin pistas.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C01 · Recuperación activa y práctica espaciada](B03C01-recuperacion-activa-y-practica-espaciada.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B03C03 · Transferencia e intercalado →](B03C03-transferencia-e-intercalado.md) |
<!-- /nav -->
