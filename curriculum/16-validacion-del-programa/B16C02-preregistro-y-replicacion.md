<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B16C01 · Piloto y verificación de instrumentos](B16C01-piloto-y-verificacion-de-instrumentos.md) | [Bloque 16](README.md) · [Índice](../INDEX.md) | [B16C03 · Auditoría final y evolución →](B16C03-auditoria-final-y-evolucion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B16C02 — Preregistro y replicación

Bloque: Validación del programa · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Reducir flexibilidad retrospectiva.

## Concepto y glosario
Preregistro documenta hipótesis y análisis antes de observar resultados; cambios posteriores deben declararse.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Terminaste de analizar un estudio sobre tarjetas de repaso generadas con IA. La diferencia principal es pequeña y ambigua. Entonces notas algo: si excluyes a las siete personas que completaron la prueba en menos de cuatro minutos, la diferencia se vuelve clara y a favor de tu hipótesis. Y el argumento es bueno: nadie puede contestar en serio en cuatro minutos.

El problema es que no sabes si habrías propuesto ese corte en caso de que, al aplicarlo, el efecto hubiera desaparecido. Nadie lo sabe, incluida la versión de ti que escribe el informe de buena fe.

Tienes tres caminos: reportar el análisis con exclusión como si fuera el plan; descartarlo por haber surgido después; o reportar ambos, rotulando cuál estaba previsto, y llevar el corte de cuatro minutos a una réplica donde quede fijado antes de ver datos. Esta clase trata de por qué el tercero es el defendible y de cómo dejar las cosas preparadas para no depender de tu memoria. El caso es ficticio.

> 💡 **Ejemplo breve.** Excluir registros solo después de ver que contradicen la hipótesis sesga la evaluación.

![Línea de tiempo de un preregistro con el punto en que se abren los datos](../../assets/diagramas/clases/B16C02.svg)

## Conceptos clave en detalle

**Preregistro.** Documento con pregunta, hipótesis, diseño y análisis, fijado y fechado antes de observar los resultados. *Definición operacional:* un tercero puede comprobar la fecha y comparar el plan con el informe. *Contraejemplo:* un plan en un archivo local que su autor puede editar sin dejar rastro.

**Análisis confirmatorio y exploratorio.** El primero somete a prueba una predicción especificada antes; el segundo busca patrones en los datos. *Definición operacional:* el criterio de distinción es si la decisión analítica podría haber dependido del resultado. *Contraejemplo:* llamar confirmatorio a un análisis porque usa una prueba estadística.

**Grados de libertad del investigador.** Conjunto de decisiones razonables que admiten más de una respuesta: exclusiones, variables, transformaciones, subgrupos, momento de parar. *Definición operacional:* puedes escribir al menos dos versiones defendibles de la decisión. *Contraejemplo:* corregir una fórmula que dividía por la columna equivocada.

**Desviación declarada.** Cambio respecto del plan, documentado con fecha, razón y efecto sobre el resultado. *Definición operacional:* el informe muestra el análisis original y el modificado cuando ambos pueden ejecutarse. *Contraejemplo:* actualizar el preregistro para que coincida con lo que se hizo.

**Réplica.** Nuevo estudio que somete a prueba la misma afirmación con datos nuevos. *Definición operacional:* se declara qué se mantiene, qué se varía y qué resultado contaría en contra. *Contraejemplo:* volver a correr el mismo código sobre los mismos datos, que comprueba reproducibilidad computacional.

## Desarrollo

### Por qué la flexibilidad engaña

Supón que no existe ningún efecto y que cada análisis tiene 5 % de probabilidad de dar «positivo» por azar. Si pruebas k análisis independientes y te quedas con cualquiera que salga, la probabilidad de al menos un falso positivo es 1 − 0,95ᵏ: 5 % con uno, 14,3 % con tres, 40,1 % con diez. En la práctica los análisis alternativos no son independientes, así que la cifra exacta cambia, pero la dirección se mantiene. Simmons, Nelson y Simonsohn (2011) mostraron cuánto puede lograrse combinando decisiones que, una por una, parecen inocuas. El preregistro no prohíbe explorar: impide que lo explorado se disfrace de predicho, que es la distinción entre predicción y posdicción que desarrollan Nosek et al. (2018).

### Qué se fija y qué puede moverse

| Elemento | En el preregistro | Si hay que cambiarlo |
|---|---|---|
| Resultado principal | Uno, con su fórmula | Desviación mayor: el análisis pasa a leerse como exploratorio |
| Tamaño y regla de parada | n o fecha de cierre, con razón | Declarar qué se sabía de los resultados al cambiar |
| Exclusiones | Reglas aplicables sin mirar el resultado | Reportar con y sin |
| Modelo estadístico | Especificación y alternativa si fallan supuestos | Mostrar ambos |
| Análisis adicionales | Lista abierta | Rotular exploratorios |

Lo que más protege es escribir los **condicionales**: «si más del 20 % no rinde la prueba diferida, el análisis principal se acompañará de cotas». Muchos cambios «inevitables» eran previsibles.

### Dónde y cuándo se sella

Existen registros públicos, como OSF, que asignan fecha y permiten embargo; para un ejercicio del curso basta un documento en un commit publicado en un repositorio que no controles en solitario, sabiendo que es una garantía más débil. El punto crítico es la posición en la línea de tiempo:

```mermaid
flowchart LR
    A[Piloto] --> B[Redactar plan]
    B --> C[Probar el análisis con datos sintéticos]
    C --> D[Sellar plan con fecha]
    D --> E[Recoger datos]
    E --> F[Abrir resultados]
    F --> G[Análisis planificado]
    G --> H[Desviaciones y exploración rotuladas]
    H --> I[Réplica]
```

El paso C se omite a menudo y ahorra la mayoría de las desviaciones: si el código de análisis corre sobre datos sintéticos con la forma esperada, se descubren antes las columnas que faltan y los modelos que no pueden estimarse. Para el contenido del documento, parte de la [plantilla de protocolo](../../templates/PROTOCOL.md).

## Ejemplo trabajado paso a paso

El estudio **ficticio** de las tarjetas, reportado correctamente.

1. **Recupera el plan sellado.** Resultado principal: puntaje autónomo a 21 días. Exclusiones previstas: formularios vacíos. Sin regla de tiempo mínimo.
2. **Ejecuta el análisis planificado.** 60 personas, 30 por grupo. Ningún formulario vacío. Medias: 71,0 con tarjetas de IA y 69,0 con tarjetas propias. Diferencia: +2,0.
3. **Registra la desviación propuesta.** Fecha, y la frase: «después de ver los resultados se consideró excluir respuestas completadas en menos de 4 minutos».
4. **Aplica la exclusión.** Salen 7 personas: 1 del grupo de IA y 6 del grupo de tarjetas propias. Quedan 29 y 24.
5. **Reconstruye qué movió el resultado.** Supón que la persona excluida del grupo de IA tenía 42 y que las 6 del otro grupo promediaban 85. Nueva media de IA: (30 × 71 − 42)/29 = 2.088/29 = 72,0. Nueva media de propias: (30 × 69 − 6 × 85)/24 = 1.560/24 = 65,0. Diferencia: +7,0.
6. **Interroga la exclusión.** Las 6 personas rápidas del grupo de comparación tenían puntajes altos. «Contestó rápido» no era «contestó sin mirar»: quizá sabían la materia. La regla eliminó desproporcionadamente a los mejores de un grupo.
7. **Redacta.** «Análisis preregistrado: +2,0 puntos. Análisis exploratorio posterior, excluyendo tiempos bajo 4 minutos: +7,0; la exclusión retiró de forma desigual a personas con puntajes altos del grupo de comparación y no se interpreta como evidencia a favor».
8. **Diseña la réplica.** Datos nuevos, mismo resultado principal, control de atención definido antes (dos ítems de comprobación), tareas alternativas de otro tema. Contaría en contra una diferencia menor que la mínima de interés declarada, por ejemplo 4 puntos.

## Qué sostiene la evidencia y qué no

**Sostiene** que la flexibilidad analítica no declarada eleva la tasa de falsos positivos, y que preregistro y réplica forman parte de un conjunto más amplio de prácticas propuestas para mejorar la fiabilidad (Munafò et al., 2017).

**No sostiene** que un estudio preregistrado esté bien diseñado, ni que uno no preregistrado sea falso, ni que todo tipo de investigación deba registrarse igual: el trabajo cualitativo o descriptivo tiene formatos propios de transparencia. Y una réplica que no encuentra el efecto no demuestra por sí sola que el original fuera incorrecto; puede diferir en población, material o precisión.

## Laboratorio guiado
Completa el protocolo preregistrable y crea un plan de réplica con tareas alternativas.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Explica qué decisiones podrían cambiar después y cómo se declararán.

## Producto evaluable
Registro anticipado y réplica planificada.

## Verificación
- ¿El producto cumple el objetivo «reducir flexibilidad retrospectiva»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Rotula como confirmatorio o exploratorio: (a) la diferencia en la métrica principal sellada en marzo; (b) la diferencia «solo entre mujeres mayores de 40», encontrada en mayo; (c) una correlación que un revisor pidió tras leer los resultados.

<details><summary>Solución</summary>

(a) Confirmatorio. (b) Exploratorio: subgrupo elegido con los datos a la vista. (c) Exploratorio: que la idea sea de otra persona no cambia que surgió después de conocer los resultados.

</details>

**Ejercicio 2 (intermedio).** Un informe prueba 6 resultados independientes al 5 % sin efecto real en ninguno. Calcula la probabilidad de al menos un falso positivo. ¿Cuál sería usando el umbral 0,05/6 para cada uno?

<details><summary>Solución</summary>

Sin corrección: 1 − 0,95⁶ ≈ 26,5 %. Con 0,05/6 ≈ 0,00833 por prueba: 1 − (1 − 0,00833)⁶ ≈ 4,9 %. La corrección de Bonferroni controla el error conjunto a costa de potencia. Declarar un único resultado principal es otra manera de resolver el problema desde el diseño.

</details>

**Ejercicio 3 (avanzado).** Escribe el párrafo de desviación para este hecho: el plan decía prueba a 30 días, pero la plataforma estuvo caída y se aplicó entre los días 33 y 41. Nadie había mirado resultados.

<details><summary>Solución</summary>

Un modelo: «Desviación 1, registrada el [fecha]. El plan establecía la prueba diferida al día 30. Por una interrupción de la plataforma (incidencia [número]), se aplicó entre los días 33 y 41. La decisión se tomó antes de extraer o ver puntajes. Se mantiene el resultado principal y se añade un análisis de sensibilidad que incluye los días transcurridos; se informa la distribución de días por grupo. Si esa distribución difiriera entre grupos, la comparación principal quedaría comprometida». Contiene qué, cuándo, por qué, qué se sabía y cómo se acota el efecto.

</details>

## Errores frecuentes

1. **Preregistrar generalidades.** «Se usarán métodos estadísticos apropiados» conserva intactos todos los grados de libertad.
2. **Editar el plan para que coincida con lo hecho.** Destruye la única función del documento.
3. **Ocultar lo exploratorio.** El remedio es rotularlo; suele ser la fuente de la siguiente hipótesis.
4. **Llamar réplica a una reejecución.** Mismos datos y mismo código comprueban el cómputo, no la afirmación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Plan | Genérico | Resultado, exclusiones y parada definidos | Condicionales y análisis probado en sintéticos |
| Sellado | Sin fecha verificable | Fecha anterior a los datos | Registro que no controla el autor |
| Desviaciones | Ocultas | Declaradas con razón | Con resultado original y modificado |
| Réplica | «Repetir» | Qué se mantiene y qué varía | Declara qué contaría en contra |

## Fuentes de apoyo

- Nosek, B. A. et al. (2018). *The preregistration revolution*. PNAS. [DOI 10.1073/pnas.1708274114](https://doi.org/10.1073/pnas.1708274114) — Sostiene la distinción entre predicción y posdicción. Lee también los desafíos prácticos del preregistro.
- Simmons, J. P., Nelson, L. D. y Simonsohn, U. (2011). *False-Positive Psychology*. Psychological Science. [DOI 10.1177/0956797611417632](https://doi.org/10.1177/0956797611417632) — Muestra cuánto puede producir la flexibilidad analítica. Lee la demostración con decisiones combinadas.
- Munafò, M. R. et al. (2017). *A manifesto for reproducible science*. Nature Human Behaviour. [DOI 10.1038/s41562-016-0021](https://doi.org/10.1038/s41562-016-0021) — Sitúa preregistro y réplica entre otras medidas de reproducibilidad. Lee la tabla de propuestas.

## Para seguir

- [B16C01 — Piloto y verificación de instrumentos](B16C01-piloto-y-verificacion-de-instrumentos.md): lo que debe estar resuelto antes de sellar.
- [B13C03 — Interpretación y mejora continua](../13-analitica-de-aprendizaje/B13C03-interpretacion-y-mejora-continua.md): criterios previos para decisiones de docencia.
- [B16C03 — Auditoría final y evolución](B16C03-auditoria-final-y-evolucion.md): cómo se revisa todo esto a nivel de programa.
- [Solución orientativa de B16C02](../../solutions/B16C02.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B16C01 · Piloto y verificación de instrumentos](B16C01-piloto-y-verificacion-de-instrumentos.md) | [Bloque 16](README.md) · [Índice](../INDEX.md) | [B16C03 · Auditoría final y evolución →](B16C03-auditoria-final-y-evolucion.md) |
<!-- /nav -->
