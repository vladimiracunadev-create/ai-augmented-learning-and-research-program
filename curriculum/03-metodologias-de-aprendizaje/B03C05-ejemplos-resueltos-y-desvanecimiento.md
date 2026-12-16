<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C04 · Práctica deliberada y retroalimentación](B03C04-practica-deliberada-y-retroalimentacion.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B03C06 · Autoexplicación y enseñar a otros →](B03C06-autoexplicacion-y-ensenar-a-otros.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B03C05 — Ejemplos resueltos y desvanecimiento

Bloque: Metodologías de aprendizaje · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Pasar de estudiar soluciones a producirlas.

## Concepto y glosario
Un ejemplo resuelto presenta un problema junto con los pasos que llevan a su solución. El desvanecimiento es la retirada progresiva de esos pasos, de modo que la persona complete una parte cada vez mayor hasta resolver sola.

**En palabras sencillas:** primero miras cómo se hace entero, después terminas tú el último tramo, después los dos últimos y al final te dan solo el problema.

![Cuadrícula que muestra cómo se retiran los pasos de un ejemplo resuelto](../../assets/diagramas/clases/B03C05.svg)

## Caso de apertura
Una ayudante de docencia (caso ficticio) prepara a quince personas de ciencias sociales para calcular e interpretar un intervalo de confianza para una proporción. Probó dos cosas. El primer año repartió veinte problemas desde la primera sesión: la mitad del grupo no terminó ninguno. El segundo año repartió veinte soluciones completas y comentadas: a todos les pareció clarísimo y en la prueba final, con una hoja en blanco, muchos no supieron qué escribir en la primera línea.

Le quedan dos sesiones de noventa minutos. Además, los estudiantes pueden pedirle a un asistente de IA la solución completa de cualquier ejercicio en segundos, así que el riesgo de quedarse en la segunda situación es mayor que nunca.

La decisión es cuándo dejar de mostrar. Si lo hace demasiado pronto, repite el primer año; si demasiado tarde, el segundo. El desvanecimiento es una forma de no tener que acertar ese momento de una sola vez.

## Conceptos clave en detalle

**Ejemplo resuelto.** Problema con su solución desarrollada por pasos. *Definición operacional:* contiene enunciado, pasos intermedios, resultado y la razón de cada paso no obvio. *Contraejemplo:* una respuesta final correcta sin pasos es una clave de corrección.

**Efecto del ejemplo resuelto.** Ventaja de estudiar ejemplos, frente a resolver problemas equivalentes, en etapas iniciales. *Definición operacional:* se comprueba con una prueba posterior sin ejemplos, igualando o registrando el tiempo. *Contraejemplo:* que la sesión con ejemplos se sienta más fácil no demuestra el efecto.

**Problema de completar.** Ejemplo al que se le han retirado uno o más pasos para que los produzca la persona. *Definición operacional:* puedes señalar qué pasos están dados y cuáles en blanco. *Contraejemplo:* borrar números al azar de la solución puede dejar huecos que solo exigen copiar de otra línea.

**Desvanecimiento hacia atrás.** Secuencia que retira primero el último paso, luego los dos últimos, y así sucesivamente. *Definición operacional:* en cada problema, lo pendiente es siempre el tramo final. *Contraejemplo:* retirar primero el planteamiento es desvanecimiento hacia delante, otra variante.

**Par ejemplo-problema.** Alternancia de un ejemplo con un problema isomorfo para resolver. *Definición operacional:* ambos comparten estructura y difieren en datos o contexto. *Contraejemplo:* seguir un ejemplo de medias con un problema de correlación no forma un par.

**Criterio de avance.** Regla que decide cuándo retirar otro paso. *Definición operacional:* está escrita y se basa en desempeño observado. *Contraejemplo:* avanzar porque terminó la semana.

## Desarrollo

### Por qué estudiar antes de resolver
Quien no tiene todavía un esquema del problema resuelve buscando: prueba operaciones que acerquen el estado actual a la meta. Esa búsqueda puede dar con la respuesta y consumir la capacidad que se necesitaba para entender la estructura ([B01C05](../01-fundamentos-y-cognicion/B01C05-carga-cognitiva-y-atencion.md)). Sweller y Cooper (1985) encontraron, en álgebra, que sustituir parte de la resolución de problemas por el estudio de ejemplos resueltos mejoraba el desempeño posterior en problemas similares.

### Por qué no quedarse ahí
Leer una solución permite asentir a cada paso sin haber decidido ninguno. Renkl, Atkinson, Maier y Staley (2002) estudiaron transiciones graduales, retirando pasos de la solución uno tras otro, y encontraron que favorecían el aprendizaje frente a la alternancia tradicional entre ejemplos completos y problemas. Con más pericia todavía, los ejemplos llegan a estorbar (Kalyuga et al., 2003).

### Una escalera de cinco peldaños

```mermaid
flowchart TD
    A[E0: ejemplo completo, la persona explica cada paso] --> B[E1: falta la interpretación]
    B --> C[E2: faltan intervalo e interpretación]
    C --> D[E3: falta todo desde el error estándar]
    D --> E[E4: problema en blanco]
    E --> F{¿Correcto sin ayuda?}
    F -->|Sí| G[Problema de otro contexto]
    F -->|No| H[Volver al peldaño del paso que falló]
```

La flecha de `H` es lo que distingue el método de una presentación: se retrocede al paso que falló, no al principio.

### Cómo se escribe un buen ejemplo

| Decisión | Versión débil | Versión útil |
|---|---|---|
| Granularidad | «Calculamos el intervalo» | Cuatro pasos con nombre |
| Justificación | Solo operaciones | «Uso error estándar porque me interesa la variación del estimador» |
| Supuestos | Implícitos | «Muestra aleatoria; suficientes casos en cada categoría» |
| Variedad | Cinco ejemplos sobre monedas | Encuesta, control de calidad, asistencia médica |
| Errores | Solo el camino correcto | Un ejemplo con un fallo plantado para encontrar |

### La IA y los límites
Un asistente es muy bueno produciendo ejemplos a demanda, incluidas versiones desvanecidas: «dame el mismo problema con otros datos y deja en blanco los dos últimos pasos». Hay que verificar los cálculos, porque un ejemplo erróneo enseña el error con autoridad. El método es menos directo en tareas abiertas, como diseñar una investigación, donde no hay una secuencia única; ahí conviene mostrar dos o tres soluciones distintas y pedir que se comparen.

## Ejemplo trabajado paso a paso
Problema: en una muestra aleatoria **ficticia** de 400 personas, 240 usan transporte público. Construye un intervalo aproximado del 95 % para la proporción.

1. **Estimar.** p = 240/400 = 0,60.
2. **Comprobar supuestos.** Hay 240 casos de un tipo y 160 del otro, suficientes para la aproximación normal. La aleatoriedad de la muestra viene dada por el enunciado; en la realidad habría que verificarla.
3. **Error estándar.** EE = √(0,60 × 0,40 / 400) = √0,0006 ≈ 0,0245.
4. **Intervalo.** 0,60 ± 1,96 × 0,0245 = 0,60 ± 0,048; es decir, de 0,552 a 0,648.
5. **Interpretar.** Con este procedimiento, los intervalos construidos así cubrirían la proporción poblacional en aproximadamente el 95 % de muestras repetidas. Los valores compatibles van de cerca del 55 % a cerca del 65 %. No se dice que haya 95 % de probabilidad de que la proporción esté en este intervalo ya calculado.

Ahora, la misma tarea desvanecida:

6. **E1.** «150 de 300 piezas llevan recubrimiento». Se entregan p = 0,50, EE ≈ 0,0289 e intervalo de 0,443 a 0,557. Falta la interpretación.
7. **E2.** «90 de 250 pacientes faltaron a control». Se entregan p = 0,36 y EE ≈ 0,0304. Faltan intervalo (0,300 a 0,420) e interpretación.
8. **E3.** «320 de 500 estudiantes entregaron a tiempo». Se entrega p = 0,64. Falta todo desde el error estándar (EE ≈ 0,0215; intervalo 0,598 a 0,682).
9. **E4.** «6 de 40 encuestados conocen la norma. ¿Qué informas?». En blanco, y con trampa: solo hay 6 casos en una categoría, de modo que la persona debe detectar que la aproximación normal es dudosa antes de aplicarla.
10. **Criterio de avance.** Se pasa de peldaño con los pasos pendientes correctos y explicados. Quien falla el error estándar en E3 vuelve a un problema con ese único paso en blanco.

## Laboratorio guiado
Elige un procedimiento de tu área con entre cuatro y seis pasos. Escribe un ejemplo completo con justificaciones, tres versiones desvanecidas hacia atrás y un problema en blanco de otro contexto. Pruébalo con una persona o contigo tras una semana. Registra en qué peldaño apareció el primer error. Si generas variantes con IA, recalcula cada una y anota los errores que encuentres.

## Autonomía y transferencia
Sin IA: diseña la escalera de desvanecimiento para enseñar a alguien a calcular la cuota de cada persona en una cena compartida donde algunas no bebieron alcohol y se deja un 10 % de propina. Escribe los pasos, qué retirarías en cada peldaño y qué problema final pondrías para comprobar que no memorizó el formato.

## Producto evaluable
Serie de cinco materiales (ejemplo completo, tres desvanecidos y uno en blanco) con criterio de avance.

## Verificación
- ¿Cada paso no obvio tiene su razón escrita?
- ¿La retirada es progresiva y sigue un orden declarado?
- ¿Recalculaste todas las soluciones?
- ¿El último problema exige decidir algo que ningún ejemplo decidió por la persona?

## Qué sostiene la evidencia y qué no
**Se sostiene** que los ejemplos resueltos ayudan a principiantes en dominios con procedimientos bien estructurados, que las transiciones graduales pueden mejorar el paso a la resolución y que la ventaja de los ejemplos disminuye o se invierte con la pericia.

**Es menos firme** la extensión a tareas mal estructuradas y la elección óptima de qué pasos retirar primero.

**No se sostiene** que leer muchas soluciones generadas por IA equivalga a estudiar ejemplos diseñados, ni que cinco peldaños sean un número especial.

## Ejercicios graduados

**1. Básico.** Este es un ejemplo débil: «25 % de descuento sobre 80 son 60». Reescríbelo como ejemplo resuelto útil.

<details><summary>Solución</summary>

Paso 1: identifico la base, 80, porque el porcentaje se aplica al precio original. Paso 2: calculo el descuento, 0,25 × 80 = 20. Paso 3: lo resto, porque se pregunta cuánto se paga: 80 − 20 = 60. Paso 4: compruebo que 60 es tres cuartos de 80. Cada paso tiene operación y razón, y hay una verificación final.
</details>

**2. Intermedio.** Con el ejemplo anterior, escribe E1 y E2 con desvanecimiento hacia atrás (considera tres pasos: base, descuento, resta) y un problema final que impida aplicar la receta a ciegas.

<details><summary>Solución</summary>

E1: «15 % sobre 120. Base: 120. Descuento: 18. ¿Cuánto se paga?» (102). E2: «30 % sobre 45. Base: 45. Completa descuento y pago» (13,50 y 31,50). Problema final: «Un producto cuesta 68 después de un 15 % de descuento. ¿Cuánto costaba?». La respuesta es 68/0,85 = 80; quien aplique la receta a 68 obtendrá un valor erróneo, porque la base ya no es el dato visible.
</details>

**3. Avanzado.** Un curso retiró pasos según calendario. En la semana 4, el 40 % del grupo falla en problemas en blanco, casi siempre al elegir el método, y ejecuta bien cuando se le indica cuál. ¿Qué cambiarías?

<details><summary>Solución</summary>

El desvanecimiento hacia atrás retiró la ejecución final y nunca retiró la selección, que estuvo dada en todos los peldaños. Cambios: añadir ejemplos cuyo primer paso explícito sea «por qué este método y no otro», retirar también ese paso en una segunda serie e intercalar problemas de dos métodos confundibles ([B03C03](B03C03-transferencia-e-intercalado.md)). Sustituir el calendario por un criterio de avance por persona. Comprobación: medir por separado aciertos de selección y de ejecución en una prueba diferida.
</details>

## Errores frecuentes
- **Ejemplos sin razones.** Permiten copiar la forma sin saber cuándo aplica.
- **Quedarse en ejemplos completos.** La sensación de claridad no predice poder producir.
- **Retirar pasos por calendario.** Avanza el curso aunque no avance la persona.
- **No verificar ejemplos generados.** Un error aritmético se aprende como método.
- **Problemas finales idénticos al ejemplo.** Miden memoria del formato.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Ejemplo base | Solo operaciones | Pasos con razones | Supuestos explícitos y verificación |
| Desvanecimiento | Salto de todo a nada | Retirada progresiva | Retrocede al paso que falló |
| Corrección | Sin revisar | Todo recalculado | Incluye un ejemplo con error plantado |
| Prueba final | Mismo contexto | Contexto nuevo | Exige elegir método o detectar que no aplica |

## Fuentes de apoyo
- Sweller, J. y Cooper, G. A. (1985). *The use of worked examples as a substitute for problem solving in learning algebra*. Cognition and Instruction, 2(1), 59–89. [DOI](https://doi.org/10.1207/s1532690xci0201_3) — Evidencia clásica del efecto; lee diseño y prueba posterior.
- Renkl, A., Atkinson, R. K., Maier, U. H. y Staley, R. (2002). *From example study to problem solving: Smooth transitions help learning*. The Journal of Experimental Education, 70(4), 293–315. [DOI](https://doi.org/10.1080/00220970209599510) — Sostiene la retirada gradual de pasos.
- Kalyuga, S., Ayres, P., Chandler, P. y Sweller, J. (2003). *The expertise reversal effect*. Educational Psychologist, 38(1), 23–31. [DOI](https://doi.org/10.1207/S15326985EP3801_4) — Sostiene cuándo los ejemplos dejan de ayudar.

## Para seguir
- [B03C02 — Tutoría socrática y andamiaje](B03C02-tutoria-socratica-y-andamiaje.md): la misma retirada de apoyo, conducida con preguntas.
- [B03C06 — Autoexplicación y enseñar a otros](B03C06-autoexplicacion-y-ensenar-a-otros.md): qué hacer con la cabeza mientras se estudia un ejemplo.
- [B09C03 — Agencia humana y límites de ayuda](../09-independencia-cognitiva/B09C03-agencia-humana-y-limites-de-ayuda.md): cuándo pedir una solución completa a una IA.
- [Solución orientativa de la pregunta de autonomía](../../solutions/B03C05.md). Ábrela solo después de diseñar tu escalera.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B03C04 · Práctica deliberada y retroalimentación](B03C04-practica-deliberada-y-retroalimentacion.md) | [Bloque 03](README.md) · [Índice](../INDEX.md) | [B03C06 · Autoexplicación y enseñar a otros →](B03C06-autoexplicacion-y-ensenar-a-otros.md) |
<!-- /nav -->
