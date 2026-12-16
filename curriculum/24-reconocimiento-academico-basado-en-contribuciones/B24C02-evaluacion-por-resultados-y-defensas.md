<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B24C01 · Credenciales, microcredenciales y evidencia](B24C01-credenciales-microcredenciales-y-evidencia.md) | [Bloque 24](README.md) · [Índice](../INDEX.md) | [B24C03 · Escala alternativa de aportes científicos →](B24C03-escala-alternativa-de-aportes-cientificos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B24C02 — Evaluación por resultados y defensas

Bloque: Reconocimiento académico basado en contribuciones. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Establecer criterios de dominio sin depender de años cumplidos. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Evaluación auténtica exige ejecutar una tarea pertinente; criterio no compensable impide aprobar con puntaje alto si falta integridad o metodología.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

La CLI puede mostrar 90 puntos, pero bloquear ruta doctoral si no hay revisión independiente o evidencia de contribución original.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Cuatro expedientes ficticios: el puntaje ponderado de cada uno frente a su estado tras aplicar mínimos y compuertas](../../assets/diagramas/clases/B24C02.svg)

## Caso de apertura

Un programa interno de formación en investigación de operaciones, ficticio, debe decidir quién pasa a dirigir estudios sin supervisión. Hasta ahora la regla era de antigüedad: tres años en el equipo. La directora propone sustituirla por un puntaje: nueve criterios ponderados, se aprueba con 80. El primer expediente evaluado con la regla nueva obtiene 88,5. Es de alguien con métodos excelentes, escritura impecable y un desempeño de 60 en autonomía: cuando se le retiró el asistente de IA durante la prueba, no pudo diagnosticar por qué su propio modelo no convergía.

El puntaje dice que sí. El propósito de la evaluación dice que no, porque el cargo consiste precisamente en decidir sin ayuda cuando algo falla. La directora tiene que elegir entre respetar la regla que acaba de anunciar, hacer una excepción discrecional o admitir que la regla estaba mal diseñada. Esta clase trata de cómo escribir reglas de dominio que no produzcan ese dilema: qué se puede promediar, qué no, y cómo se prueba cada cosa.

## Conceptos clave en detalle

**Criterio compensable.** Dimensión en la que un desempeño alto puede cubrir uno modesto en otra. *Definición operacional:* entra en un promedio ponderado. *Contraejemplo:* la integridad de los datos; una redacción sobresaliente no compensa resultados fabricados.

**Criterio no compensable.** Condición que debe cumplirse por sí sola para aprobar. *Definición operacional:* su incumplimiento deja el resultado en «pendiente» con independencia del total. *Contraejemplo:* la calidad de las diapositivas de la defensa, que puede ser floja sin invalidar el trabajo.

**Umbral.** Valor mínimo que separa dos decisiones. *Definición operacional:* está escrito antes de ver los expedientes e incluye qué ocurre en el borde. *Contraejemplo:* «un nivel adecuado de rigor», que cada evaluador fija al leer y suele moverse con la simpatía.

**Evaluación auténtica.** Evaluación mediante una tarea que reproduce rasgos relevantes de la práctica para la que se certifica internamente. *Definición operacional:* puede señalarse qué situación real imita y en qué se diferencia; Gulikers, Bastiaens y Kirschner (2004) descomponen esa semejanza en cinco dimensiones. *Contraejemplo:* un test de opción múltiple sobre tipos de validez para decidir quién diseña estudios.

**Defensa.** Interrogación en vivo sobre un trabajo propio. *Definición operacional:* incluye preguntas no conocidas de antemano y al menos una petición de modificar o extender el trabajo. *Contraejemplo:* una presentación ensayada sin turno de preguntas.

**Calibración.** Proceso por el que dos o más evaluadores comprueban que aplican la rúbrica de manera parecida. *Definición operacional:* califican los mismos casos por separado, comparan y discuten discrepancias antes de evaluar expedientes reales. *Contraejemplo:* repartir los expedientes entre evaluadores que nunca vieron un caso común.

## Desarrollo

### Del tiempo servido al dominio demostrado

La antigüedad es un sustituto barato: supone que la exposición produce capacidad. Falla en ambos sentidos, porque retiene a quien ya domina y promueve a quien repitió tres veces el mismo primer año. La evaluación por resultados invierte la carga: define qué debe poder hacerse y observa si se hace. A cambio, traslada toda la dificultad al diseño de la prueba. Una mala prueba por resultados puede ser más arbitraria que una regla de antigüedad.

### Arquitectura de la decisión

La herramienta `assess` de este repositorio implementa una versión sencilla de la idea: nueve criterios con pesos, un mínimo de 80 en el total, mínimos de 75 en métodos, reproducibilidad y autonomía para los niveles avanzado y doctoral, compuertas declaradas y, en el nivel doctoral, un mínimo de 85 en originalidad. Su salida nunca es un grado; es una lista de pendientes sobre evidencia declarada, cuya autenticidad no verifica.

```mermaid
flowchart TD
    A[Expediente] --> B{Compuertas: integridad y, segun nivel, revision, defensa, aporte}
    B -->|Alguna pendiente| P[Pendiente]
    B -->|Completas| C{Minimos por criterio}
    C -->|Alguno bajo| P
    C -->|Todos cumplidos| D{Ponderado >= 80}
    D -->|No| P
    D -->|Si| E[Criterios declarados completos]
    E --> F[Decision humana con acta]
    P --> G[Plan de mejora y nueva fecha]
```

El diagrama ordena el razonamiento; la implementación calcula todo y devuelve todos los pendientes juntos, que es mejor para quien debe corregir.

### Las tres pruebas y lo que detecta cada una

| Instrumento | Detecta bien | Detecta mal | Riesgo principal |
|---|---|---|---|
| Portafolio revisado | Capacidad sostenida, calidad de acabado | Autoría, dependencia de IA | Trabajo ajeno o generado |
| Examen autónomo | Lo que la persona hace sola | Proyectos largos, colaboración | Penaliza ansiedad o discapacidad sin ajustes |
| Defensa con modificación | Comprensión de decisiones | Persistencia en el tiempo | Favorece la soltura oral |
| Tarea de transferencia | Uso fuera del caso conocido | Profundidad en el caso propio | Difícil de hacer equivalente entre personas |

Ninguna basta sola. La combinación mínima razonable es un producto, una prueba sin asistencia y una interrogación.

### Calibrar y permitir apelar

Antes de usar la rúbrica, dos evaluadores califican por separado un conjunto de casos y miden su acuerdo. El porcentaje de coincidencia es intuitivo pero incluye el acuerdo esperable por azar; el coeficiente kappa de Cohen (1960) lo descuenta: κ = (p_o − p_e) / (1 − p_e). Jonsson y Svingby (2007) revisan evidencia según la cual las rúbricas pueden mejorar la consistencia, sobre todo si son analíticas, específicas y se acompañan de ejemplos y formación, sin garantizar por sí solas la validez. Toda decisión lleva además acta, motivo y vía de apelación ante alguien distinto de quien decidió.

## Ejemplo trabajado paso a paso

Cuatro expedientes ficticios en nivel doctoral, calculados con la función `assess` del repositorio. En el expediente base todos los criterios valen 90 y las cuatro compuertas están declaradas.

1. **Expediente base.** Ponderado: 90,0. Pendientes: ninguno. Estado: criterios declarados completos.
2. **Baja solo la autonomía a 60.** La autonomía pesa 5 %, así que el total cae 5 % de 30 puntos: 90 − 1,5 = 88,5. Sigue muy por encima de 80, pero la salida es `autonomy menor a 75`. Estado: pendiente. Es el caso de apertura.
3. **Vuelve al base y retira la confirmación de integridad.** El ponderado sigue en 90,0: la compuerta no toca el promedio. Salida: `evidencia declarada pendiente: integrity`. Estado: pendiente.
4. **Vuelve al base, sube conceptual y pensamiento crítico a 100 y baja métodos a 74.** Cada uno de esos tres criterios pesa 15 %. Cambio: +1,5 + 1,5 − 2,4 = +0,6. Ponderado: 90,6, mayor que el base. Salida: `methods menor a 75`. Estado: pendiente, con mejor puntaje que el expediente que aprobaba.
5. **Lee la lección del paso 4.** Ordenar personas por el ponderado habría puesto al expediente 4 por delante del 1.
6. **Redacta la decisión.** «Expediente 4: pendiente por métodos (74, mínimo 75). Plan: rehacer el análisis de sensibilidad con revisión independiente. Nueva evaluación en ocho semanas».
7. **Declara el límite.** Los números entraron como declaraciones. Antes de dar valor al resultado, alguien debe abrir la evidencia que justifica cada 90.

## Qué sostiene la evidencia y qué no

Existe literatura seria que respalda diseñar evaluaciones con tareas auténticas (Gulikers et al., 2004) y usar rúbricas con criterios explícitos, con las condiciones y reservas que resumen Jonsson y Svingby (2007). Que un promedio permite compensaciones indeseadas no necesita evidencia empírica: es aritmética.

No están sostenidos los números concretos de esta herramienta. Los pesos y los umbrales de 75, 80 y 85 son decisiones de diseño del programa, discutibles y sin validación predictiva. Tampoco hay garantía de que aprobar estas pruebas anticipe buen desempeño posterior como investigador. Si vas a usar un esquema así con consecuencias para personas, necesitas pilotaje, revisión de sesgos, ajustes por discapacidad y conformidad con la normativa aplicable.

## Ejercicio guiado

Usa assess con un expediente ficticio y demuestra cómo cambian resultados si falla autonomía o integridad. Revisa la evidencia real antes de dar valor.

## Laboratorio aplicado

Diseña defensa de 20 minutos, examen autónomo y ejercicio de transferencia con revisión independiente.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Un puntaje alto sustituye la evaluación institucional?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B24C02.md).

## Producto de evaluación

Rúbrica calibrable y acta de defensa.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** Clasifica como compensable o no compensable, para certificar internamente que alguien puede publicar análisis con datos de pacientes: (a) elegancia de los gráficos; (b) autorización de uso de los datos; (c) velocidad de entrega; (d) ausencia de resultados fabricados.

<details><summary>Solución</summary>

(a) y (c) son compensables. (b) y (d) son no compensables: ningún desempeño en otra dimensión hace aceptable usar datos sin autorización o inventar resultados. La pregunta que decide es: ¿publicarías el trabajo si esto fallara y todo lo demás fuera perfecto?

</details>

**Intermedio.** Dos evaluadoras calificaron por separado 20 expedientes ficticios como «avanza» o «no avanza». Coinciden en que avanzan 8 y en que no avanzan 7. En 4 casos solo A dice avanza y en 1 solo B. Calcula el acuerdo observado y kappa de Cohen.

<details><summary>Solución</summary>

Acuerdo observado: p_o = (8 + 7) / 20 = 0,75. A dice «avanza» en 12 casos (0,60) y B en 9 (0,45). Acuerdo esperado por azar: p_e = 0,60 × 0,45 + 0,40 × 0,55 = 0,27 + 0,22 = 0,49. Kappa: (0,75 − 0,49) / (1 − 0,49) = 0,26 / 0,51 ≈ 0,51. Un 75 % de coincidencia sonaba bien; descontado el azar, queda la mitad del margen posible. Antes de evaluar expedientes reales conviene leer juntas los 5 desacuerdos, en especial por qué A es sistemáticamente más permisiva.

</details>

**Avanzado.** Diseña una defensa de 20 minutos para alguien que entrega un análisis de series de tiempo hecho con asistencia de IA declarada. Debe distinguir comprensión de memorización del texto.

<details><summary>Solución</summary>

Estructura posible: 5 minutos de exposición sin diapositivas generadas; 7 minutos de preguntas sobre decisiones (por qué esa partición temporal, qué pasaría con una partición aleatoria); 5 minutos de modificación en vivo (se entrega la misma serie con un cambio de nivel insertado y se pide decir qué parte del análisis deja de valer); 3 minutos para que la persona formule la objeción más fuerte contra su propio trabajo. La modificación es la pieza discriminante, porque su respuesta no está en el documento. El acta registra preguntas, respuestas, pendientes y versión defendida. Se acuerdan de antemano los ajustes de accesibilidad.

</details>

## Errores frecuentes

- **Promediar la integridad.** Si entra en el total, existe un puntaje suficientemente alto para aprobar un fraude.
- **Fijar el umbral después de ver a los candidatos.** La regla se vuelve una racionalización de la preferencia.
- **Confundir el puntaje con la evidencia.** Un 90 escrito en un JSON solo dice que alguien escribió 90.
- **Evaluar con IA disponible y concluir autonomía.** Lo que se midió es el desempeño del conjunto persona y herramienta.
- **Reportar solo porcentaje de acuerdo.** Con categorías desbalanceadas puede ser alto aunque los evaluadores casi no compartan criterio.
- **Omitir la apelación.** Toda rúbrica se equivoca en algún caso; sin vía de revisión, el error se vuelve definitivo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Diseño de criterios | Todo se promedia | Separa compensables y no compensables | Justifica cada compuerta con un caso de falla |
| Instrumentos | Uno solo | Producto, prueba autónoma e interrogación | Añade transferencia y ajustes de accesibilidad |
| Umbrales | Vagos o posteriores | Escritos antes | Con regla para casos límite |
| Calibración | Ausente | Casos comunes comparados | Kappa u otra medida, con análisis de desacuerdos |
| Acta | Solo resultado | Motivos y pendientes | Motivos, plan de mejora y vía de apelación |

## Fuentes de apoyo

- Gulikers, J. T. M., Bastiaens, T. J., y Kirschner, P. A. (2004). *A five-dimensional framework for authentic assessment*. Educational Technology Research and Development. [DOI](https://doi.org/10.1007/BF02504676) — Sostiene el concepto de evaluación auténtica; lee el modelo de cinco dimensiones.
- Jonsson, A., y Svingby, G. (2007). *The use of scoring rubrics: Reliability, validity and educational consequences*. Educational Research Review. [DOI](https://doi.org/10.1016/j.edurev.2007.05.002) — Sostiene qué puede esperarse de una rúbrica en fiabilidad y validez; lee la síntesis y sus reservas.
- Cohen, J. (1960). *A Coefficient of Agreement for Nominal Scales*. Educational and Psychological Measurement. [DOI](https://doi.org/10.1177/001316446002000104) — Origen del coeficiente kappa usado en la calibración; lee la motivación de corregir por azar.

## Para seguir

- [B24C01 — Credenciales, microcredenciales y evidencia](B24C01-credenciales-microcredenciales-y-evidencia.md): qué pregunta responde cada tipo de evidencia.
- [B24C03 — Escala alternativa de aportes científicos](B24C03-escala-alternativa-de-aportes-cientificos.md): la misma disciplina de umbrales aplicada a contribuciones.
- [B23C03 — Revisión editorial, defensa y respuesta a pares](../23-ingenieria-de-papers-asistida-por-ia/B23C03-revision-editorial-defensa-y-respuesta-a-pares.md): la defensa aplicada a un manuscrito.
- [Solución orientativa de esta clase](../../solutions/B24C02.md): ábrela solo después de tu intento.

## Lecturas y fuentes de partida

- [European Higher Education Area, Qualification Frameworks](https://ehea.info/bologna-policy/qualification-frameworks/). Consulta la sección aplicable y registra su vigencia.
- [Biblioteca del Congreso Nacional de Chile, DFL 2 de Educación, art. 54](https://www.bcn.cl/leychile/navegar?idNorma=1014974). Consulta la sección aplicable y registra su vigencia.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B24C01 · Credenciales, microcredenciales y evidencia](B24C01-credenciales-microcredenciales-y-evidencia.md) | [Bloque 24](README.md) · [Índice](../INDEX.md) | [B24C03 · Escala alternativa de aportes científicos →](B24C03-escala-alternativa-de-aportes-cientificos.md) |
<!-- /nav -->
