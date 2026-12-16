<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B13C01 · Métricas de progreso](B13C01-metricas-de-progreso.md) | [Bloque 13](README.md) · [Índice](../INDEX.md) | [B13C03 · Interpretación y mejora continua →](B13C03-interpretacion-y-mejora-continua.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B13C02 — Diseño comparativo de intervención

Bloque: Analítica de aprendizaje · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Comparar modalidades de enseñanza.

## Concepto y glosario
Un contraste justo requiere grupos comparables, medidas equivalentes y registro de cambios.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Una profesora de química quiere saber si un tutor de IA configurado para hacer preguntas (modo socrático) ayuda a aprender estequiometría mejor que la guía impresa de siempre. Tiene dos cursos: el de la mañana, con 24 estudiantes, y el vespertino, con 19, donde la mayoría trabaja de día. Lo cómodo es evidente: tutor en la mañana, guía en la tarde, prueba común al final.

Si la mañana saca mejores notas, ¿qué habrá aprendido ella sobre el tutor? Casi nada. El resultado también es compatible con que quienes no trabajan duerman más, con que el horario importe o con que ese curso ya supiera más. La alternativa, sortear modalidad dentro de cada curso, es metodológicamente mejor y trae otros problemas: compañeros que se prestan el tutor, una versión del modelo que puede cambiar a mitad de semestre y la pregunta de si es justo negar a la mitad un recurso que parece útil.

Esta clase trata de qué diseño responde qué pregunta, qué amenazas quedan en pie en cada caso y qué debe estar escrito antes de que la primera persona abra el material. Los números son ficticios.

> 💡 **Ejemplo breve.** La asignación aleatoria reduce desequilibrios en promedio, pero una muestra pequeña puede seguir desequilibrada.

![Desequilibrio inicial posible con sorteo simple frente a sorteo por pares en doce estudiantes ficticios](../../assets/diagramas/clases/B13C02.svg)

## Conceptos clave en detalle

**Estimando.** La cantidad precisa que el estudio intenta estimar. *Definición operacional:* se escribe con población, condiciones comparadas, resultado, momento y resumen, por ejemplo «diferencia media en puntaje autónomo a 30 días entre asignar tutor socrático y asignar guía, en estudiantes de este curso». *Contraejemplo:* «ver si la IA funciona» no es un estimando; ningún análisis puede fallar en responderlo.

**Asignación aleatoria.** Procedimiento en que un mecanismo de azar, ajeno a participantes e investigadores, decide la condición. *Definición operacional:* puede reproducirse a partir de un registro (lista, semilla, fecha) y se ejecuta después de cerrar la inclusión. *Contraejemplo:* dejar que cada persona elija, o alternar por orden de llegada cuando quien inscribe conoce el orden.

**Amenaza a la validez interna.** Explicación alternativa de la diferencia observada dentro del propio estudio. *Definición operacional:* puedes nombrar un mecanismo por el cual aparecería la diferencia aunque la modalidad no tuviera efecto. *Contraejemplo:* que la muestra sea de un solo colegio no es, por sí mismo, una amenaza interna; afecta a la generalización.

**Amenaza a la validez externa.** Razón por la que un efecto bien estimado aquí podría no valer en otro sitio, momento o versión. *Definición operacional:* puedes nombrar una condición que cambia en el destino y que plausiblemente modifica el efecto. *Contraejemplo:* una prueba final más fácil para un grupo que para otro no es un problema de generalización; rompe la comparación misma.

## Desarrollo

### La escalera de diseños

| Diseño | Qué controla | Qué deja abierto | Cuándo es razonable |
|---|---|---|---|
| Antes y después, un grupo | Nivel inicial de ese grupo | Maduración, familiaridad con la prueba, hechos externos | Ensayar materiales |
| Dos grupos existentes, con pretest | Parte de la diferencia inicial | Selección por variables no medidas | Cuando sortear es imposible |
| Aleatorización simple | Selección, en promedio | Desequilibrio en muestras chicas, contaminación | Muestras moderadas |
| Aleatorización por bloques | Además, equilibrio en la variable de bloque | Lo no incluido en los bloques | Muestras chicas con un predictor fuerte |

### Lo que se rompe durante el estudio

```mermaid
flowchart LR
    A[Inclusión cerrada] --> B[Pretest]
    B --> C[Asignación]
    C --> D[Intervención]
    D --> E[Prueba autónoma]
    E --> F[Prueba diferida]
    C -.contaminación.-> D
    D -.abandono desigual.-> E
    D -.cambio de versión.-> E
    E -.corrector sabe el grupo.-> F
```

Cada flecha punteada necesita un registro. El abandono es la más traicionera: si la modalidad exigente pierde a quienes iban peor, su media sube sin que nadie aprenda más. Por eso se analiza a las personas en el grupo al que fueron asignadas (análisis por intención de tratar) y se informa cuántas faltan en cada brazo y por qué.

### Límites éticos del diseño

Un estudio con personas, y especialmente con estudiantes de quien los evalúa, plantea problemas de consentimiento y de poder que el método no resuelve. El laboratorio dice explícitamente que no reclutes sin revisión. En la práctica: consulta qué instancia ética o institucional corresponde, separa la participación de la calificación, permite retirarse sin costo y prevé cómo recibirá el grupo de control el recurso si resulta útil. Mientras eso no exista, el protocolo se ensaya con datos sintéticos.

## Ejemplo trabajado paso a paso

Doce estudiantes **ficticios**, dos condiciones (guía y tutor), y un pretest de 0 a 100. Queremos ver qué aporta bloquear por nivel inicial.

1. **Ordena por pretest:** 30, 34, 38, 42, 46, 50, 54, 58, 62, 66, 70, 74.
2. **Imagina una asignación simple desafortunada.** El sorteo entrega a tutor: 46, 54, 62, 66, 70, 74; y a guía: 30, 34, 38, 42, 50, 58. Media de tutor: 372/6 = 62. Media de guía: 252/6 = 42. Hay **20 puntos de ventaja antes de enseñar nada**, y fue azar legítimo.
3. **Calcula cuántas asignaciones son posibles.** Elegir 6 de 12 da 924 asignaciones. La más extrema posible pone a los seis mejores juntos: medias 64 y 40, 24 puntos de diferencia.
4. **Forma bloques de dos vecinos:** (30, 34), (38, 42), (46, 50), (54, 58), (62, 66), (70, 74), y sortea dentro de cada par quién va a tutor. Ahora hay 2⁶ = 64 asignaciones posibles.
5. **Acota el desequilibrio.** Cada par difiere en 4 puntos. En el peor caso, el tutor recibe siempre al mayor del par: la diferencia de medias es 6 × 4 / 6 = **4 puntos**. El bloqueo redujo el peor caso de 24 a 4.
6. **Registra.** Semilla o moneda utilizada, fecha, pares y resultado del sorteo, antes de entregar materiales.
7. **Fija el análisis.** Contraste principal: diferencia dentro de cada par en puntaje autónomo a 30 días, promediada sobre los seis pares. Si una persona abandona, se informa su par como incompleto y se muestra el resultado con y sin ese par.
8. **Declara el alcance.** Con seis pares esto es un piloto: sirve para saber si la logística funciona y cuánta variación hay. No sirve para afirmar que el tutor es mejor.

## Qué sostiene la evidencia y qué no

**Sostiene** que la asignación aleatoria hace independiente, en expectativa, la condición asignada de las características previas, medidas o no; esa es la base de su uso para inferir efectos. **Sostiene también** que esa garantía es sobre el procedimiento, no sobre cada sorteo concreto, como muestra el paso 2.

**No sostiene** que aleatorizar arregle mediciones malas, abandono desigual o contaminación entre grupos. Tampoco que un efecto estimado con una versión de un modelo, unas instrucciones y una asignatura se traslade a otra combinación. Y no permite concluir «no hay diferencia» a partir de un piloto pequeño que no la detectó: ausencia de evidencia con poca precisión no es evidencia de equivalencia.

## Laboratorio guiado
Diseña piloto sin IA, IA directa e IA socrática con pretest y evaluación diferida; no reclutes personas sin revisión.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Describe dos amenazas internas y dos externas.

## Producto evaluable
Protocolo piloto preregistrable.

## Verificación
- ¿El producto cumple el objetivo «comparar modalidades de enseñanza»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Reescribe como estimando completo la frase: «queremos comprobar que los videos ayudan a aprender anatomía».

<details><summary>Solución</summary>

Una versión aceptable: «Diferencia media en el porcentaje de estructuras identificadas correctamente, en una prueba sin material de apoyo aplicada 21 días después, entre estudiantes de primer año de este curso asignados a estudiar la unidad con videos y asignados a estudiarla con atlas impreso, con el mismo tiempo disponible». Están población, condiciones, resultado, momento y resumen. Obsérvese que la frase original presuponía la dirección («ayudan») y la nueva admite cualquier signo.

</details>

**Ejercicio 2 (intermedio).** En un piloto ficticio se asignan 20 personas a cada brazo. Terminan 19 en control, con media 70, y 12 en tratamiento, con media 78. Calcula la media de tratamiento sobre las 20 asignadas suponiendo que las 8 ausentes habrían obtenido 55. ¿Qué enseña el cálculo?

<details><summary>Solución</summary>

(12 × 78 + 8 × 55) / 20 = (936 + 440) / 20 = 68,8. Bajo ese supuesto, la ventaja aparente de 8 puntos frente a 70 se convierte en una desventaja de 1,2. El 55 es inventado y por eso no es «el resultado»: es una cota de sensibilidad. Lo que enseña es que con 40 % de abandono en un brazo y 5 % en el otro, la conclusión depende de personas que no se midieron, y que el informe debe decirlo.

</details>

**Ejercicio 3 (avanzado).** Solo puedes trabajar con seis secciones completas de un curso, sin posibilidad de sortear personas dentro de una sección. Propón un diseño, indica cuál es la unidad de análisis y explica por qué tener 180 estudiantes no equivale a tener 180 observaciones independientes.

<details><summary>Solución</summary>

Un diseño posible es aleatorizar secciones: formar tres pares de secciones parecidas en pretest, horario y docente, y sortear dentro de cada par. La unidad de asignación es la sección, así que hay seis unidades asignadas y tres por brazo. Los estudiantes de una sección comparten docente, hora, compañeros e incidentes, por lo que sus resultados están correlacionados; analizarlos como 180 observaciones independientes produciría intervalos demasiado estrechos. El análisis debe resumir por sección o usar un modelo que represente la agrupación, y con seis unidades el estudio sigue siendo exploratorio. Conviene además que un mismo docente no quede entero en un solo brazo.

</details>

## Errores frecuentes

1. **Dejar que la comodidad asigne.** Curso de la mañana contra curso de la tarde confunde la modalidad con todo lo que distingue a esos cursos.
2. **Aplicar la prueba final con la herramienta disponible en un brazo.** Se mide entonces desempeño asistido contra desempeño autónomo.
3. **Analizar solo a quienes cumplieron.** Seleccionar después de la asignación reintroduce la autoselección que el sorteo había quitado.
4. **No fijar la versión ni las instrucciones del modelo.** Si cambian a mitad del estudio, «la intervención» son dos intervenciones.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Pregunta | Vaga o con la respuesta incluida | Estimando completo | Declara contraste principal y secundarios |
| Asignación | Por conveniencia, sin advertirlo | Procedimiento de azar registrable | Bloqueo justificado y reproducible |
| Medición | Pruebas distintas por grupo | Misma regla y formas paralelas | Corrección enmascarada |
| Amenazas | Lista genérica | Mecanismos concretos, internos y externos | Cada amenaza tiene registro o mitigación |
| Ética | No se menciona | Sin reclutamiento antes de revisión | Prevé retiro, separación de notas y acceso posterior |

## Fuentes de apoyo

- Rubin, D. B. (1974). *Estimating causal effects of treatments in randomized and nonrandomized studies*. Journal of Educational Psychology. [DOI 10.1037/h0037350](https://doi.org/10.1037/h0037350) — Formaliza el efecto causal como comparación de resultados potenciales. Lee la definición inicial y la parte sobre aleatorización.
- Holland, P. W. (1986). *Statistics and Causal Inference*. Journal of the American Statistical Association. [DOI 10.1080/01621459.1986.10478354](https://doi.org/10.1080/01621459.1986.10478354) — Explica por qué el contrafactual individual no se observa. Lee la exposición del problema fundamental de la inferencia causal.
- Bastani, H. et al. (2025). *Generative AI without guardrails can harm learning: Evidence from high school mathematics*. PNAS. [DOI 10.1073/pnas.2422633122](https://doi.org/10.1073/pnas.2422633122) — Ejemplo de estudio de campo que compara formas de acceso a IA generativa y separa desempeño asistido y sin asistencia. Lee diseño y limitaciones.

## Para seguir

- [B13C01 — Métricas de progreso](B13C01-metricas-de-progreso.md): definición de los resultados que este diseño compara.
- [B13C03 — Interpretación y mejora continua](B13C03-interpretacion-y-mejora-continua.md): qué hacer con lo que el piloto devuelva.
- [B16C02 — Preregistro y replicación](../16-validacion-del-programa/B16C02-preregistro-y-replicacion.md): cómo dejar fijadas estas decisiones de forma verificable.
- [Solución orientativa de B13C02](../../solutions/B13C02.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B13C01 · Métricas de progreso](B13C01-metricas-de-progreso.md) | [Bloque 13](README.md) · [Índice](../INDEX.md) | [B13C03 · Interpretación y mejora continua →](B13C03-interpretacion-y-mejora-continua.md) |
<!-- /nav -->
