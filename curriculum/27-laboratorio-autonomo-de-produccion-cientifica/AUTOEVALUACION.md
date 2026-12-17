# Autoevaluación · Bloque 27 · Laboratorio autónomo de producción científica

<!-- figura:inicio -->
![Qué clase repasar según la pregunta que falles, bloque 27](../../assets/diagramas/autoevaluaciones/B27.svg)
<!-- figura:fin -->

[← Volver al bloque](README.md) · [Índice de clases](../INDEX.md)

Diez preguntas, unos 15 minutos. Contesta sin mirar las clases y abre cada respuesta solo después de decidir. Si fallas una, el enlace te dice qué repasar.

## 1. El campo `loss`

La salida de `report` muestra `loss = 8` para una modalidad. Sabes que se define como `autonomous - retention30`. ¿Qué significa?

- **A.** Que el puntaje subió 8 puntos a los 30 días
- **B.** Que se perdieron 8 participantes de esa modalidad entre la prueba autónoma y la medición realizada a los 30 días
- **C.** Que el puntaje cayó 8 puntos entre la prueba autónoma y la medición a 30 días
- **D.** Que con ayuda se rinde 8 puntos mejor que sin ella

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Con esa definición, un valor positivo es una caída. Quien supone el signo contrario escribe la conclusión al revés; la última opción describe `gap`.

📖 Repasa: [B27C01 · Protocolo, datos y análisis reproducible](B27C01-protocolo-datos-y-analisis-reproducible.md)

</details>

## 2. Cambió el plan

Después de ver los resultados decides excluir a tres participantes, por una razón que te parece buena y que no estaba en el protocolo. ¿Qué haces?

- **A.** Registras una desviación fechada, con el motivo y que ya conocías los resultados
- **B.** Editas el protocolo para que incluya la exclusión, de modo que plan y análisis final queden perfectamente coherentes
- **C.** Borras las tres filas de los datos crudos
- **D.** Regeneras el manifiesto y no lo mencionas

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Una desviación deja constancia de qué cambió, por qué, si ya se conocían los resultados y qué afecta. Editar el protocolo para que coincida con lo hecho no la registra: la borra.

📖 Repasa: [B27C01 · Protocolo, datos y análisis reproducible](B27C01-protocolo-datos-y-analisis-reproducible.md)

</details>

## 3. Auditoría en verde

`paper-audit` no señala nada en tu `claims.csv`: todas las filas están `verified` con fuente, localizador y nota. ¿Qué puedes concluir?

- **A.** Que todas las fuentes existen
- **B.** Que cada una de las fuentes citadas sostiene la frase del manuscrito a la que fue asociada en el registro
- **C.** Que ningún localizador fue inventado
- **D.** Que la verificación está completa como declaración; el apoyo real puede fallar

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** La herramienta informa de completitud declarada (`complete_declared`). No detecta una fuente inexistente, un localizador inventado ni una fuente real que no diga lo que escribiste.

📖 Repasa: [B27C02 · Laboratorio de citas y fuentes verificables](B27C02-laboratorio-de-citas-y-fuentes-verificables.md)

</details>

## 4. Calibrar el verbo

La fuente reporta una correlación entre uso de tarjetas de repaso y notas, en 40 estudiantes de una asignatura. ¿Qué frase es fiel?

- **A.** «Está demostrado que las tarjetas de repaso mejoran las notas»
- **B.** «Se encontró una asociación entre ambas en 40 estudiantes de una asignatura»
- **C.** «Las tarjetas de repaso aumentan de forma general el rendimiento académico de los estudiantes universitarios»
- **D.** «El uso de tarjetas es la causa de las diferencias en las notas»

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** La fuerza del verbo y el alcance no pueden exceder diseño, población y medida de la fuente. Una correlación en una asignatura no sostiene causalidad ni generalización.

📖 Repasa: [B27C02 · Laboratorio de citas y fuentes verificables](B27C02-laboratorio-de-citas-y-fuentes-verificables.md)

</details>

## 5. Armar el paquete

Vas a enviar tu trabajo a una revisora externa. ¿Cuál es la forma segura de construir el paquete?

- **A.** Partir de una carpeta vacía y copiar solo lo que figura en el índice
- **B.** Comprimir la carpeta de trabajo completa para que no falte nada
- **C.** Duplicar la carpeta de trabajo y borrar lo que parezca sobrar
- **D.** Enviar el enlace al repositorio con todo su historial

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Se construye por inclusión. Borrar lo que sobra exige acordarse de todo lo que no debía estar, incluidos archivos ocultos, metadatos e historial.

📖 Repasa: [B27C03 · Empaquetado y depósito preparado](B27C03-empaquetado-y-deposito-preparado.md)

</details>

## 6. Todo verificado

`paper-verify` pasa y la lista de comprobación está completa. ¿Qué falta para que el material pueda salir?

- **A.** Nada: si ambos comandos terminan sin errores, el paquete queda autorizado para publicarse en cualquier canal
- **B.** Borrar `manifest.json` y generarlo otra vez
- **C.** La autorización humana registrada: persona, fecha, versión y destino
- **D.** Reservar un DOI, que equivale a haber publicado

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Integridad y declaraciones completas responden otras preguntas. La puerta de liberación es un acto humano separado, para una versión y un destino concretos.

📖 Repasa: [B27C03 · Empaquetado y depósito preparado](B27C03-empaquetado-y-deposito-preparado.md)

</details>

## 7. Funciona en mi sesión

Tu notebook produce la figura correcta. Reinicias el entorno, ejecutas todo en orden y falla en la celda 7. ¿Qué revela eso?

- **A.** Que basta con fijar la semilla
- **B.** Que el resultado dependía de estado oculto
- **C.** Que los datos crudos deben editarse hasta que corra
- **D.** Que el notebook estaba listo para producción

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Si reiniciar y ejecutar en orden cambia la salida o da error, había información en memoria que el documento no determina. La semilla no resuelve dependencias ocultas.

📖 Repasa: [B27C04 · Notebooks y pipelines reproducibles](B27C04-notebooks-y-pipelines-reproducibles.md)

</details>

## 8. La figura no coincide

Pasaste tu notebook a un pipeline, lo corres de cero y una cifra difiere de la referencia guardada. ¿Cuál es el siguiente paso?

- **A.** Ajustar el código hasta que salga la cifra anterior
- **B.** Modificar los datos crudos hasta eliminar la diferencia
- **C.** Quedarte con la cifra que favorezca más a la conclusión
- **D.** Localizar la primera etapa donde diverge y averiguar por qué

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** La divergencia puede deberse a un error antiguo, uno nuevo o una versión de biblioteca. Ajustar hasta coincidir convierte una comprobación en una búsqueda del resultado deseado.

📖 Repasa: [B27C04 · Notebooks y pipelines reproducibles](B27C04-notebooks-y-pipelines-reproducibles.md)

</details>

## 9. ¿Cuántos participantes?

Quieres replicar un estudio con 30 participantes que informó un efecto grande. ¿Cómo dimensionas tu muestra?

- **A.** Con 30, para que sea una replicación cercana
- **B.** Usando el efecto publicado, que es la mejor estimación disponible
- **C.** Para el efecto mínimo de interés, lo que suele exigir bastante más muestra
- **D.** Reclutando hasta que el resultado sea significativo y parando ahí

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Los efectos publicados a partir de muestras pequeñas tienden a estar sobreestimados, así que dimensionar con ellos deja la réplica sin potencia. Parar al alcanzar significación es parada opcional.

📖 Repasa: [B27C05 · Replicar un paper ajeno](B27C05-replicar-un-paper-ajeno.md)

</details>

## 10. Un nulo sospechoso

Tu réplica sobre el efecto de cierta retroalimentación da nulo. Después descubres que casi ningún participante abrió la retroalimentación. ¿Qué faltaba en el plan?

- **A.** Una comprobación positiva con criterio de aprobación previo
- **B.** Un análisis de subgrupos que rescatara el efecto
- **C.** Una frase atribuyendo mala fe a los autores originales
- **D.** Un criterio de éxito decidido después de ver los datos

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** La comprobación positiva indica si el procedimiento funcionó. Un nulo de un procedimiento que no se aplicó no informa sobre el efecto.

📖 Repasa: [B27C05 · Replicar un paper ajeno](B27C05-replicar-un-paper-ajeno.md)

</details>

## Cómo leer tu resultado

| Aciertos | Qué hacer |
|:--:|---|
| 9–10 | Dominas lo central del bloque. Lee la explicación de la que hayas fallado o dudado y sigue adelante. |
| 6–8 | Repasa las clases enlazadas en tus fallos, rehaz uno de sus ejercicios y vuelve a contestar esas preguntas en unos días. |
| 0–5 | Vuelve a recorrer el bloque en orden, empezando por el [README](README.md), haz los ejercicios sin mirar las soluciones y repite la autoevaluación completa después. |
