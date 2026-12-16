<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C02 · Revisión del estado del arte](B04C02-revision-del-estado-del-arte.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C04 · Validez y amenazas a la inferencia →](B04C04-validez-y-amenazas-a-la-inferencia.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B04C03 — Diseño y análisis de investigación

Bloque: Metodología científica · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Elegir métodos coherentes con la pregunta.

## Concepto y glosario
Un diseño descriptivo caracteriza; uno experimental busca estimar efectos con comparaciones controladas; el método cualitativo explora significados y contexto.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Una plataforma ofrece tutoría con IA de uso voluntario. Al cierre del semestre, el 80 % de quienes la usaron aprobó el examen frente al 45 % de quienes no la usaron. La dirección quiere anunciar que la tutoría sube la aprobación en 35 puntos y hacerla obligatoria.

La investigadora encargada tiene tres opciones. Puede reportar la diferencia tal cual: es rápida y es verdadera como descripción. Puede ajustar por el rendimiento previo, que sí está registrado, sabiendo que no tiene la motivación ni las horas de trabajo remunerado de cada estudiante. O puede proponer un diseño nuevo, asignando al azar el orden de acceso el semestre siguiente, lo que retrasa la decisión seis meses y plantea una cuestión ética sobre quién espera.

Ninguna opción domina. La elección depende de qué afirmación se quiere sostener: «quienes la usan aprueban más» no necesita experimento; «obligar a usarla hará aprobar más» sí necesita algo que separe la herramienta de las personas que eligieron usarla. El diseño se escoge después de escribir la frase que se quiere poder decir al final.

> 💡 **Ejemplo breve.** Entrevistas sobre frustración responden preguntas distintas a un ensayo de rendimiento.

![Barras de aprobación por grupo: la diferencia bruta de 35 puntos baja a 5 al estratificar (datos sintéticos)](../../assets/diagramas/clases/B04C03.svg)

## Conceptos clave en detalle

**Diseño de investigación.** Plan que determina qué se compara, en quiénes, cuándo y con qué datos para responder una pregunta. *Definición operacional:* a partir de él se puede dibujar la tabla final vacía, con filas y columnas, antes de recoger nada. *Contraejemplo:* «usaremos métodos mixtos» nombra una familia, no un plan.

**Asignación aleatoria.** Procedimiento en que el azar decide quién recibe cada condición. *Definición operacional:* existe un registro de la secuencia y de quién la generó, y nadie pudo alterarla conociendo a los participantes. *Contraejemplo:* muestrear al azar a quién se encuesta da representatividad posible; no asigna tratamientos.

**Validez interna y validez externa.** La primera trata de si la diferencia observada se debe a lo que se dice; la segunda, de a quién y a qué contextos se traslada. *Definición operacional:* para la interna se enumeran explicaciones rivales dentro del estudio; para la externa, diferencias entre el estudio y el lugar de aplicación. *Contraejemplo:* un experimento impecable con diez voluntarios expertos tiene una respuesta interna defendible y dice poco sobre principiantes.

**Sesgo de selección.** Distorsión producida porque la entrada o la permanencia en los grupos se relaciona con el resultado. *Definición operacional:* puedes nombrar una característica que hace más probable estar en un grupo y, a la vez, tener mejor o peor resultado. *Contraejemplo:* una muestra pequeña es imprecisa, pero no está sesgada por ser pequeña.

**Dato faltante informativo.** Ausencia cuya probabilidad depende de lo que se quiere medir o de algo relacionado. *Definición operacional:* la tasa de faltantes difiere entre grupos o entre niveles de rendimiento previo. *Contraejemplo:* perder tres formularios porque se mojó una caja, sin relación con su contenido.

**Plan de análisis.** Especificación previa de resultado principal, comparación, tratamiento de faltantes y regla de interpretación. *Definición operacional:* otra persona podría ejecutar el análisis sin preguntarte nada. *Contraejemplo:* «se aplicarán las pruebas estadísticas pertinentes».

## Desarrollo

### La pregunta elige el diseño

| Frase que quieres poder decir | Diseño razonable | Amenaza principal |
|---|---|---|
| «Así se distribuye X en esta población» | Descriptivo transversal | Cobertura y no respuesta |
| «X y Y aparecen juntas» | Observacional correlacional | Confusores, dirección |
| «Cambiar X cambia Y» | Experimento aleatorizado | Abandono, incumplimiento, artificialidad |
| «Cambiar X parece cambiar Y y no puedo aleatorizar» | Cuasiexperimento | Supuestos no contrastables del todo |
| «Así viven o interpretan X quienes lo atraviesan» | Cualitativo (entrevistas, observación) | Selección de casos, influencia del investigador |
| «Este cambio me sirvió a mí» | Caso único con medidas repetidas | Tendencias previas, expectativas |

La tabla no es una jerarquía. Un ensayo aleatorizado contesta mal la pregunta por la experiencia de frustración, y veinte entrevistas contestan mal la pregunta por el tamaño de un efecto.

### Cómo un confusor fabrica un efecto

El mecanismo del caso es simple. Si quienes llegan mejor preparados usan más la tutoría y además aprueban más por estar preparados, la comparación bruta mezcla dos diferencias. Estratificar por preparación previa compara a personas parecidas en esa variable. La aleatorización ataca el problema por otro lado: en expectativa equilibra *todas* las características previas, medidas o no, aunque en una muestra concreta puedan quedar desequilibrios por azar.

### Faltantes y decisiones posteriores

Los faltantes se planifican antes. Hay que decidir qué se reporta (cuántos faltan, en qué grupo, por qué), cuál es el análisis principal y qué análisis de sensibilidad lo acompañará. Uno muy informativo y fácil es el de extremos: recalcular suponiendo que todos los faltantes de un grupo fracasaron y los del otro tuvieron éxito, y luego al revés. Si la conclusión sobrevive, los faltantes no la amenazan; si cambia de signo, esa es la noticia.

Separa también lo confirmatorio de lo exploratorio. El prerregistro (Nosek et al., 2018) es una forma de fijar esa frontera por escrito; para un trabajo de curso basta un archivo fechado antes de abrir los datos.

### Investigación cualitativa y diseños mixtos

## Ejemplo trabajado paso a paso

Datos **sintéticos**, construidos para el caso de apertura.

1. **Tabla bruta.** Usuarios: 100 personas, 80 aprueban (80 %). No usuarios: 100 personas, 45 aprueban (45 %). Diferencia: 35 puntos.
2. **Estrato de preparación alta.** Usuarios: 80 personas, 72 aprueban (90 %). No usuarios: 20 personas, 17 aprueban (85 %). Diferencia: 5 puntos.
3. **Estrato de preparación baja.** Usuarios: 20 personas, 8 aprueban (40 %). No usuarios: 80 personas, 28 aprueban (35 %). Diferencia: 5 puntos.
4. **Comprobar.** 72 + 8 = 80 aprobados entre usuarios; 17 + 28 = 45 entre no usuarios. Los estratos reconstruyen la tabla bruta.
5. **Estandarizar.** En el conjunto hay 100 personas de preparación alta y 100 de baja. Si todos usaran la tutoría, con estas tasas aprobaría 0,5·90 + 0,5·40 = 65 %; si nadie la usara, 0,5·85 + 0,5·35 = 60 %. Diferencia ajustada: 5 puntos.
6. **Interpretar.** De los 35 puntos brutos, 30 se explican en estos datos por quién eligió usar la tutoría. Los 5 restantes podrían ser efecto de la herramienta o de confusores no medidos, como la motivación.
7. **Decidir.** La frase defendible es: «ajustando por preparación previa, la diferencia observada es de unos 5 puntos; no identifica un efecto causal». La obligatoriedad no está justificada. Se propone acceso escalonado con orden aleatorio, con revisión ética previa donde corresponda.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que la asociación bruta entre uso voluntario de un recurso y resultados puede diferir mucho del efecto del recurso. Es un resultado lógico, reproducible con la aritmética del ejemplo.

**Sostiene con firmeza** que decidir el análisis después de ver los datos amplía el margen para encontrar resultados favorables, razón por la que se separa predicción de posdicción (Nosek et al., 2018).

**Es materia de juicio** cuánto ajuste basta en un estudio observacional. No hay prueba interna de que se hayan medido todos los confusores relevantes, y ajustar por variables equivocadas puede empeorar la estimación.

**No sostiene** que la aleatorización resuelva por sí sola la validez: el abandono diferencial, la contaminación entre grupos o un instrumento deficiente pueden arruinar un experimento. Tampoco sostiene que la tutoría con IA tenga un efecto de 5 puntos; esa cifra es inventada.

## Laboratorio guiado
Compara tres diseños, selecciona uno y explica sesgos, tratamiento de faltantes y limitaciones.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Defiende el diseño frente a tres objeciones.

## Producto evaluable
Protocolo y plan de análisis.

## Verificación
- ¿El producto cumple el objetivo «elegir métodos coherentes con la pregunta»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Elige un diseño para cada pregunta y nombra su amenaza principal: (a) qué proporción del alumnado usa asistentes para programar; (b) por qué algunas personas dejan de usarlos; (c) si mostrar pistas en tres niveles, en lugar de la solución completa, mejora una prueba sin ayuda.

<details><summary>Solución</summary>

(a) Encuesta descriptiva sobre una muestra definida; amenaza: no respuesta y deseabilidad social. (b) Entrevistas con muestreo intencional que incluya a quien dejó y a quien continúa; amenaza: racionalización retrospectiva. (c) Experimento con asignación aleatoria del formato de ayuda y prueba sin asistencia; amenazas: abandono diferencial y que la gente consiga la solución completa por fuera (contaminación).

</details>

**Ejercicio 2 (intermedio).** En un ensayo ficticio con 50 personas por grupo, en tratamiento 30 aprueban, 10 suspenden y faltan 10; en control, 20 aprueban, 25 suspenden y faltan 5. Calcula la diferencia en tasa de aprobación entre casos completos y luego en los dos escenarios extremos. ¿Qué puedes afirmar?

<details><summary>Solución</summary>

Casos completos: 30/40 = 75 % frente a 20/45 ≈ 44,4 %, diferencia ≈ 30,6 puntos. Extremo desfavorable (faltantes de tratamiento suspenden, faltantes de control aprueban): 30/50 = 60 % frente a 25/50 = 50 %, diferencia 10 puntos. Extremo favorable (al revés): 40/50 = 80 % frente a 20/50 = 40 %, diferencia 40 puntos. El signo se mantiene en los tres casos; la magnitud va de 10 a 40 puntos. Se puede defender la dirección en esta muestra con más comodidad que el tamaño. Esto no incorpora aún la incertidumbre muestral.

</details>

**Ejercicio 3 (avanzado).** Quieres saber si escribir un diario de errores mejora tu propio desempeño en demostraciones matemáticas. Solo hay un participante: tú. Diseña un estudio de caso único que sea mejor que «probar un mes y ver», con plan de análisis y regla de interpretación.

<details><summary>Solución</summary>

Construye de antemano 16 conjuntos de problemas de dificultad parecida y asigna al azar, por bloques de dos semanas, la condición «con diario» o «sin diario» (por ejemplo, 8 semanas en orden A-B-B-A decidido por sorteo entre ABBA y BAAB). Mide la proporción de demostraciones correctas en un conjunto no visto al final de cada semana, calificadas con pauta fija y sin mirar la condición. Fija como regla que solo mantendrás el diario si ambos bloques con diario superan a ambos bloques sin él. Amenazas que quedan: aprendizaje acumulado, expectativas propias y arrastre del hábito a los bloques sin diario. La conclusión vale para ti y esas tareas.

</details>

## Errores frecuentes

- **Elegir el método antes que la pregunta.** Se decide «hacer una encuesta» y la pregunta se deforma hasta caber en lo que una encuesta puede responder.
- **Leer uso voluntario como tratamiento.** La decisión de usar el recurso contiene información sobre la persona; sin tratar la selección, se atribuye a la herramienta.
- **Ajustar por todo lo disponible.** Incluir mediadores o variables afectadas por el resultado puede introducir sesgo en lugar de quitarlo.
- **Analizar solo a quien terminó.** Si la intervención hace abandonar a quien va peor, el grupo que queda parece mejor.
- **Tratar «no significativo» como «sin efecto».** Con poca muestra, la ausencia de significación es compatible con efectos relevantes en ambas direcciones.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Coherencia | El diseño no puede producir la frase prometida | Diseño acorde con el tipo de pregunta | Compara dos alternativas y justifica el descarte |
| Sesgos | Lista genérica | Explicaciones rivales específicas del caso | Indica qué dato o variante debilitaría cada una |
| Faltantes | No se prevén | Regla de reporte y análisis principal | Análisis de sensibilidad calculado |
| Plan de análisis | «Se analizarán los datos» | Ejecutable por otra persona | Separa confirmatorio de exploratorio con fecha |
| Límites y ética | Ausentes | Alcance de la conclusión declarado | Identifica quién asume costes o riesgos y qué revisión corresponde |

## Fuentes de apoyo

- Nosek, B. A., Ebersole, C. R., DeHaven, A. C. y Mellor, D. T. (2018). *The preregistration revolution*. PNAS. [DOI](https://doi.org/10.1073/pnas.1708274114) — Respalda separar lo confirmatorio de lo exploratorio; lee la distinción entre predicción y posdicción.
- von Elm, E. et al. (2007). *Strengthening the reporting of observational studies in epidemiology (STROBE) statement: guidelines for reporting observational studies*. BMJ. [DOI](https://doi.org/10.1136/bmj.39335.541782.AD) — Lista de qué reportar en un estudio observacional; revisa sesgos, confusores y faltantes.
- Schulz, K. F., Altman, D. G. y Moher, D. (2010). *CONSORT 2010 Statement: updated guidelines for reporting parallel group randomised trials*. BMJ. [DOI](https://doi.org/10.1136/bmj.c332) — Lista de qué reportar en un ensayo aleatorizado; revisa asignación y flujo de participantes.

## Para seguir

- Antes: [B04C01 · Preguntas, hipótesis y operacionalización](B04C01-preguntas-hipotesis-y-operacionalizacion.md) y [B04C02 · Revisión del estado del arte](B04C02-revision-del-estado-del-arte.md).
- Después: [B07C02 · Estadística descriptiva e incertidumbre](../07-laboratorios/B07C02-estadistica-descriptiva-e-incertidumbre.md) y [B07C03 · Simulación y experimentos controlados](../07-laboratorios/B07C03-simulacion-y-experimentos-controlados.md), para practicar el análisis.
- Solución orientativa de la prueba de autonomía: [B04C03](../../solutions/B04C03.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C02 · Revisión del estado del arte](B04C02-revision-del-estado-del-arte.md) | [Bloque 04](README.md) · [Índice](../INDEX.md) | [B04C04 · Validez y amenazas a la inferencia →](B04C04-validez-y-amenazas-a-la-inferencia.md) |
<!-- /nav -->
