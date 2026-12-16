<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11C04 · Figuras y tablas científicas](B11C04-figuras-y-tablas-cientificas.md) | [Bloque 11](README.md) · [Índice](../INDEX.md) | [B11C06 · Presentar en un congreso: póster y ponencia →](B11C06-presentar-en-un-congreso-poster-y-ponencia.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B11C05 — Resultados nulos y negativos

Bloque: Publicación científica · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Informar lo que no funcionó con el mismo rigor.

## Concepto y glosario
Un resultado nulo es uno en el que no se detecta el efecto o la diferencia buscada; un resultado negativo, en sentido amplio, es uno contrario a lo esperado o un procedimiento que no funcionó. Informarlos con rigor exige distinguir tres cosas: evidencia de que el efecto es demasiado pequeño para importar, evidencia insuficiente para decidir y un estudio que no llegó a poner a prueba la idea.

**En palabras sencillas:** no encontrar las llaves después de mirar diez segundos no significa que no estén en la casa. **Glosario:** intervalo de confianza es un rango de valores compatibles con los datos bajo un procedimiento y unos supuestos; potencia es la probabilidad de detectar un efecto de cierto tamaño si existe; margen de equivalencia es la diferencia máxima que se consideraría irrelevante.

## Caso de apertura

Tu equipo pasó un semestre probando un tutor con IA para ejercicios de álgebra. La hipótesis era que mejoraría la prueba final. Los datos, sintéticos en esta clase, dan una diferencia de 3 puntos sobre 100 a favor del tutor, con un intervalo de confianza del 95 % que va de −9 a 15.

Hay que escribir el informe para quien financió. Alguien propone la frase «el tutor no tiene efecto». Otra persona propone «el tutor muestra una tendencia prometedora». Una tercera sugiere mirar por subgrupos hasta encontrar dónde funciona; ya vio que en la sección de los martes la diferencia es de 14 puntos.

Las tres salidas son malas por razones distintas. La primera afirma una ausencia que los datos no establecen. La segunda viste de hallazgo una estimación compatible con un perjuicio. La tercera fabrica un resultado por selección. La decisión difícil es escribir un informe que diga exactamente cuánto se aprendió, que puede ser poco, y que siga siendo útil para decidir qué hacer con el próximo semestre.

> 💡 **Ejemplo breve.** Dos estudios informan que un recordatorio por correo «no tuvo efecto significativo» en la entrega de tareas. Uno tenía 18 estudiantes y es compatible con un efecto enorme. El otro tenía miles y acota el efecto a menos de un punto. La misma frase describe dos estados de conocimiento opuestos.

![Cuatro intervalos de confianza frente a un margen de equivalencia de más menos cinco puntos y la conclusión que autoriza cada uno](../../assets/diagramas/clases/B11C05.svg)

## Conceptos clave en detalle

**Resultado no concluyente.** Definición: los datos son compatibles tanto con un efecto relevante como con ninguno. Definición operacional: el intervalo incluye el cero y también valores que superan el mínimo relevante. Contraejemplo: un intervalo de −1 a 1, con mínimo relevante de 5, también incluye el cero y es muy informativo.

**Evidencia de equivalencia.** Definición: respaldo a que el efecto es menor, en valor absoluto, que un margen fijado. Definición operacional: se define el margen antes de analizar y se aplica un procedimiento adecuado, como dos pruebas unilaterales. Contraejemplo: obtener p > 0,05 en la prueba habitual no demuestra equivalencia.

**Fallo de implementación.** Definición: la intervención no ocurrió como se diseñó. Definición operacional: existe un indicador de fidelidad (uso, dosis, adherencia) por debajo del mínimo acordado. Contraejemplo: si el 90 % del grupo usó el tutor según lo previsto y no hubo mejora, no puede atribuirse el nulo a que no se usó.

**Comprobación positiva.** Definición: evidencia de que el dispositivo de medición puede detectar un efecto cuando lo hay. Definición operacional: se incluye una condición o contraste de resultado conocido. Contraejemplo: una prueba final que todos aprueban con 100 no puede mostrar mejoras, funcione o no el tutor.

**Análisis posterior.** Definición: análisis decidido después de ver los datos. Definición operacional: se rotula como exploratorio y se informa cuántos se hicieron. Contraejemplo: presentar la sección de los martes como hipótesis original.

## Desarrollo

### Leer el intervalo antes que el valor p

La pregunta útil es qué efectos quedan razonablemente descartados. Con un mínimo relevante y un intervalo, hay cuatro situaciones básicas. Supón que importa una diferencia de 5 puntos o más.

| Intervalo del 95 % | ¿Incluye 0? | ¿Cabe dentro de ±5? | Lectura defendible |
|---|---|---|---|
| −9 a 15 | Sí | No | No concluyente |
| −2 a 3 | Sí | Sí | Compatible solo con efectos menores que el mínimo relevante |
| 1 a 4 | No | Sí | Efecto detectable y menor que el mínimo relevante |
| 7 a 13 | No | No, está por encima | Efecto compatible con ser relevante |

Altman y Bland resumieron el primer error en el título de una nota de 1995: la ausencia de evidencia no es evidencia de ausencia. Para afirmar equivalencia existen procedimientos específicos; Lakens ofrece una introducción a las dos pruebas unilaterales. En su forma habitual con nivel 0,05, ese procedimiento corresponde a comprobar si el intervalo del 90 % cabe entero dentro del margen.

### Diagnosticar por qué no apareció

Antes de interpretar un nulo se recorre una secuencia de preguntas, de la más barata a la más cara.

```mermaid
flowchart TD
    A[No se ve el efecto] --> B{¿Se aplicó la intervención?}
    B -->|no| C[Fallo de implementación]
    B -->|sí| D{¿La medida podía detectarlo?}
    D -->|no| E[Fallo de medición]
    D -->|sí| F{¿El intervalo excluye efectos relevantes?}
    F -->|no| G[No concluyente: falta precisión]
    F -->|sí| H[Evidencia contra un efecto relevante, en estas condiciones]
```

Solo la última casilla habla contra la idea; las otras tres hablan del estudio.

### Por qué hacerlos visibles

Rosenthal describió en 1979 el problema del cajón de archivo: si los estudios sin resultados significativos se quedan guardados, la literatura visible puede sugerir efectos que el conjunto de estudios realizados no respalda. Registrar el plan antes de recoger datos, como discuten Nosek y colaboradores, hace visible que el estudio existió y separa lo planificado de lo descubierto después. Qué revistas aceptan informes registrados o resultados nulos cambia; compruébalo en su información vigente.

## Ejemplo trabajado paso a paso

Datos **sintéticos**, continuación del caso, con aproximación normal para simplificar.

1. **Umbral previo.** El equipo consideraba que valía adoptar el tutor con una mejora de al menos 5 puntos sobre 100.
2. **Estimación.** Diferencia de 3 puntos; error estándar 6,12.
3. **Intervalo del 95 %.** 3 ± 1,96 × 6,12 = 3 ± 12,0: de −9,0 a 15,0.
4. **Clasificación.** Incluye 0, incluye 5 e incluye valores negativos grandes. No concluyente.
5. **Fidelidad y medición.** El 84 % de los asignados completó el uso mínimo previsto y la prueba final no mostró efecto techo. Falla la precisión.
6. **Qué haría falta.** El error estándar decrece aproximadamente con la raíz del tamaño muestral. Para que la semiamplitud baje de 12 a 3 puntos (dividirla por 4) se necesitaría, a igualdad de lo demás, unas 16 veces la muestra.
7. **El subgrupo.** El equipo había mirado 10 secciones. Si ninguna tuviera efecto real y las pruebas fueran independientes, la probabilidad de obtener al menos un falso positivo al 5 % sería 1 − 0,95^10 ≈ 0,40. Los 14 puntos de los martes se reportan, si acaso, como exploratorios junto con las otras nueve.
8. **Redacción.** «La diferencia estimada fue de 3 puntos (IC 95 %: −9 a 15). El estudio no permite distinguir entre un perjuicio moderado, ningún efecto y un beneficio relevante. La implementación fue adecuada; la limitación principal es la precisión. No recomendamos adoptar ni descartar el tutor con esta evidencia».

## Qué sostiene la evidencia y qué no

**Sostiene** que un resultado no significativo no equivale a ausencia de efecto (Altman y Bland, 1995) y que existen procedimientos para evaluar equivalencia frente a un margen (Lakens, 2017).

**Sostiene como mecanismo** que la publicación selectiva por resultado puede distorsionar la literatura visible (Rosenthal, 1979).

**No sostiene** que el registro previo garantice buena ciencia. Aumenta la transparencia sobre qué se planeó; un plan deficiente sigue siéndolo.

## Laboratorio guiado
Toma un intento tuyo que no funcionó, o construye un caso sintético. Escribe qué esperabas, el mínimo relevante y por qué. Recorre el árbol de diagnóstico, calcula o consigue un intervalo y redacta un informe de una página. Cuenta y declara todos los análisis que hiciste. Si usas IA, pídele lecturas rivales antes de mostrarle tu conclusión y registra el aporte humano.

## Autonomía y transferencia
Sin IA: una compañera te dice que cambió el orden de las unidades de un curso y «no sirvió de nada», porque el promedio subió 2 puntos y la diferencia no fue significativa. Escribe las cuatro preguntas que le harías, en orden, y qué concluirías según cada combinación de respuestas.

## Producto evaluable
Informe de resultado nulo o negativo de una página, con estimación e intervalo, diagnóstico, análisis realizados y recomendación acotada.

## Verificación
- ¿El informe distingue no concluyente, fallo del estudio y evidencia contra un efecto relevante?
- ¿El mínimo relevante está justificado y se sabe cuándo se fijó?
- ¿Se declaran todos los análisis, incluidos los posteriores?
- ¿La recomendación no dice más que el intervalo?

## Ejercicios graduados

**Ejercicio 1 (básico).** Con un mínimo relevante de 10 minutos de ahorro por tarea, clasifica estos intervalos del 95 % para el ahorro: (a) 14 a 22; (b) −3 a 4; (c) −6 a 25.

<details><summary>Solución</summary>

(a) Compatible con un ahorro relevante: todo el intervalo supera 10. (b) Los valores compatibles son menores que el mínimo relevante en ambas direcciones: evidencia contra un ahorro relevante en esas condiciones. (c) No concluyente: admite que empeore, que no cambie y que ahorre más del doble de lo exigido.

</details>

**Ejercicio 2 (intermedio).** Un equipo prueba 20 variantes de un mensaje de recordatorio, ninguna con efecto real, con pruebas independientes al 5 %. ¿Cuántos falsos positivos espera y cuál es la probabilidad de al menos uno? ¿Qué debe decir el informe si publica la ganadora?

<details><summary>Solución</summary>

Valor esperado: 20 × 0,05 = 1 falso positivo. Probabilidad de al menos uno: 1 − 0,95^20 ≈ 0,64. El informe debe decir que se probaron 20, mostrar los resultados de todas, indicar que la ganadora fue seleccionada después y que su estimación probablemente exagera el efecto. La confirmación requiere datos nuevos.

</details>

**Ejercicio 3 (avanzado).** Un piloto de retroalimentación por audio no mejoró la reescritura de ensayos. Los registros muestran que el 62 % de los estudiantes nunca abrió los audios. La docente quiere concluir que el audio no sirve; el proveedor quiere analizar solo a quienes los abrieron, que mejoraron 9 puntos. Escribe qué puede afirmar cada análisis y cuál es el paso siguiente.

<details><summary>Solución</summary>

El análisis por asignación responde qué pasa al ofrecer audio tal como se ofreció: con esta implementación no se observó mejora, lo que debe reportarse con su intervalo. No autoriza a decir que escuchar retroalimentación en audio sea inútil, porque la mayoría no la recibió. El análisis de quienes abrieron compara personas autoseleccionadas, probablemente más motivadas, y los 9 puntos no estiman el efecto. Paso siguiente: averiguar por qué no se abrían, corregir la entrega y probar de nuevo con un criterio de fidelidad fijado de antemano.

</details>

## Errores frecuentes

1. **Escribir «no hay efecto» ante p > 0,05.** Convierte falta de precisión en hallazgo de ausencia.
2. **Escribir «tendencia» ante un intervalo amplio.** Es el error simétrico: elige la mitad favorable de los valores compatibles.
3. **Salvar el estudio con subgrupos.** Con suficientes cortes aparece algo; sin contar los cortes, el lector no puede descontarlo.
4. **Fijar el mínimo relevante después.** Cualquier intervalo puede volverse «irrelevante» o «relevante» moviendo el umbral.
5. **Ocultar la baja fidelidad.** Se entierra una idea que nunca se probó.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Estimación | Solo «no significativo» | Valor e intervalo | Lectura frente a un mínimo relevante previo |
| Diagnóstico | Atribución sin comprobar | Fidelidad y medición revisadas | Comprobación positiva incluida |
| Transparencia | Se muestra lo favorable | Todos los análisis declarados | Plan previo y desviaciones documentadas |
| Lenguaje | Ausencia o tendencia infladas | Proporcional al intervalo | También título y resumen calibrados |
| Utilidad | Termina en «no funcionó» | Recomendación acotada | Diseño y tamaño aproximado del estudio que resolvería la duda |

## Profundización
Busca en tu disciplina un resultado nulo publicado o un registro de estudio sin publicación asociada. Identifica qué información permite clasificarlo en el árbol de diagnóstico y cuál falta. Registra fuente, fecha y estado de verificación.

## Fuentes de apoyo

- Altman, D. G. y Bland, J. M. (1995). *Statistics notes: Absence of evidence is not evidence of absence*. BMJ. [DOI](https://doi.org/10.1136/bmj.311.7003.485) — Sostiene la distinción central de la clase; lee la nota completa.
- Lakens, D. (2017). *Equivalence Tests*. Social Psychological and Personality Science. [DOI](https://doi.org/10.1177/1948550617697177) — Sostiene el uso de márgenes de equivalencia; lee la introducción a las dos pruebas unilaterales.
- Rosenthal, R. (1979). *The file drawer problem and tolerance for null results*. Psychological Bulletin. [DOI](https://doi.org/10.1037/0033-2909.86.3.638) — Formulación clásica del cajón de archivo; lee el planteamiento del problema.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C. y Mellor, D. T. (2018). *The preregistration revolution*. Proceedings of the National Academy of Sciences. [DOI](https://doi.org/10.1073/pnas.1708274114) — Sostiene la separación entre análisis planificados y posteriores.

## Para seguir

- [B11C03 — Revisión por pares y respuesta](B11C03-revision-por-pares-y-respuesta.md): cómo defender un informe que reduce su propia afirmación.
- [B11C04 — Figuras y tablas científicas](B11C04-figuras-y-tablas-cientificas.md): cómo mostrar intervalos y dispersión.
- [B10C02 — Contribución de investigación doctoral](../10-trayectorias-avanzadas/B10C02-contribucion-de-investigacion-doctoral.md): criterio de refutación y mínimo relevante fijados de antemano.
- [Solución orientativa de esta clase](../../solutions/B11C05.md). Ábrela solo después de haber escrito tu propio intento de la tarea sin IA.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11C04 · Figuras y tablas científicas](B11C04-figuras-y-tablas-cientificas.md) | [Bloque 11](README.md) · [Índice](../INDEX.md) | [B11C06 · Presentar en un congreso: póster y ponencia →](B11C06-presentar-en-un-congreso-poster-y-ponencia.md) |
<!-- /nav -->
