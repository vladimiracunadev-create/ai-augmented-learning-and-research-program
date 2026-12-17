<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B43C01 · Efecto Mateo y ventaja acumulativa](B43C01-efecto-mateo-y-ventaja-acumulativa.md) | [Bloque 43](README.md) · [Índice](../INDEX.md) | [B43C03 · Premios y distinciones: cómo se deciden y quién los gana →](B43C03-premios-y-distinciones.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B43C02 — Suerte, azar y trayectorias

Bloque: Cómo se reparte el reconocimiento · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Entender qué papel tiene el azar en una trayectoria científica según los modelos y los datos, qué no se puede concluir de ellos y qué decisiones razonables quedan para quien investiga: más intentos, apuestas distintas y expectativas honestas.

## Concepto y glosario
**Azar** (o **suerte**, en esta clase) es lo que influye en un resultado sin que la persona lo controle ni lo anticipe: qué revisor te toca, si hay una vacante el año en que terminas, si un tema se pone de moda cuando publicas. En un modelo estadístico es la parte del resultado que las variables incluidas no explican; decir que «hay azar» no significa que nada importe, sino que lo que importa no alcanza para predecir con precisión.

**Trayectoria** es la secuencia de trabajos, cargos y logros de una persona en el tiempo. **Impacto** es, aquí, el reconocimiento de un trabajo medido casi siempre por sus citas ([B25C01 — Citas, índice h y métricas básicas](../25-metricas-bibliometricas-citas-e-indice-h/B25C01-citas-indice-h-y-metricas-basicas.md)). **Productividad** es cuántos trabajos produce una persona por periodo. **Modelo basado en agentes** es una simulación donde personas simplificadas siguen reglas simples y se observa el resultado colectivo. **Trayectoria típica** es el patrón promedio de muchas personas; no describe a ninguna.

Esta clase sigue a [B43C01 — Efecto Mateo y ventaja acumulativa](B43C01-efecto-mateo-y-ventaja-acumulativa.md) y prepara [B43C03 — Premios y distinciones: cómo se deciden y quién los gana](B43C03-premios-y-distinciones.md).

**En palabras sencillas:** explica a alguien de otra disciplina por qué «hay mucha suerte en el éxito» no equivale a «da lo mismo lo que hagas».

## Laboratorio guiado
Haz una línea de tiempo de tu trayectoria (o la de una persona ficticia) con diez hitos: una beca, un rechazo, un tema, un cambio de grupo, un artículo. Marca cada hito con **M** si dependió sobre todo de tu trabajo, **S** si de circunstancias que no controlaste y **A** si de ambas. Contesta: ¿cuántos «A» hay? ¿Qué hito habría sido distinto con otro revisor o en otra fecha?
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano. No pegues en un servicio de IA datos personales de otras personas ni informes confidenciales de evaluación sin revisar qué autoriza tu institución.

![Cuatro columnas: talento parecido, azar que llega en eventos, resultado muy desigual y la parte que depende de la persona, con más intentos distintos](../../assets/diagramas/clases/B43C02.svg)

## Caso de apertura

Renata e Ignacio terminaron el doctorado el mismo año, en grupos parecidos y con tesis de calidad semejante (personas y caso ficticios). Cada uno envió su primer artículo a una revista de buen nivel. El de Ignacio cayó con un revisor que lo entendió y lo aceptó con cambios menores; el de Renata, con uno que no compartía su enfoque y lo rechazó. Aceptado después en otra revista a los catorce meses, el de Renata tuvo la mitad de lecturas que el de Ignacio, que además fue compartido por un investigador conocido y coincidió con una convocatoria de fondos.

Nada de eso dice que Ignacio trabajara más ni mejor, ni que da igual lo que cada uno hiciera: los dos hicieron trabajo sólido, necesario para tener alguna chance. Lo que muestra es que, entre dos trabajos parecidos, una parte de la diferencia puede venir de circunstancias que ninguno controlaba.

> 💡 **Ejemplo breve.** Cien personas lanzan un dado cada año para ver si una oportunidad «les sale». Quienes tienen más talento lanzan un dado cargado a su favor, pero solo un poco. Tras veinte años, quienes más oportunidades acumularon no son siempre las del dado más cargado: algunas con un dado casi normal tuvieron una buena racha. Es un juego, no ciencia real.

## Conceptos clave en detalle

**Azar en un modelo.** La parte del resultado que no explican las variables del modelo. *Definición operacional:* si repites el proceso con las mismas personas y condiciones y el resultado cambia, esa variación es azar para el modelo.

**Impacto aleatorio.** Idea de Sinatra y colaboradores (2016): en la carrera de una persona, descontada su productividad, el momento en que sale su trabajo de mayor impacto parece ubicarse al azar. *Definición operacional:* ordenas los trabajos de una persona en el tiempo y el más citado puede ser el primero, el décimo o el último con probabilidades similares.

**Sesgo de supervivencia.** Solo vemos a quienes llegaron. *Definición operacional:* antes de sacar una lección de una historia exitosa, cuenta cuántas personas intentaron algo parecido y no aparecen en ella. *Contraejemplo:* afirmar «lo importante es la perseverancia» entrevistando solo a quienes perseveraron y ganaron.

## Desarrollo

### Qué encontraron Sinatra y colaboradores

Sinatra y colaboradores (2016) analizaron las publicaciones de 2887 físicos y datos de personas de otros campos. Según el resumen del artículo, cuando se descuenta la productividad (que suele ser mayor al inicio de la carrera), el trabajo de mayor impacto ocurre al azar en la trayectoria. Pero los autores añaden que generar un trabajo de alto impacto **no** es un proceso completamente aleatorio: su modelo combina azar, productividad y un factor **Q**, propio de cada persona y constante durante su carrera.

El modelo no dice «todo es azar»: dice que **cuándo** ocurre el golpe más grande es difícil de predecir.

Qué no dice el resumen: que Q sea «talento» ni que pueda medirse antes de ver los resultados. Q se estima desde los resultados y puede incluir ventajas no personales (recursos, red, prestigio institucional); y el «impacto» son citas, una medida limitada.

### La revisión de la ciencia de la ciencia

Fortunato y colaboradores (2018) revisan la **ciencia de la ciencia** (*science of science*): el estudio, con grandes bases de datos, de cómo se hace la ciencia, desde la elección de un problema hasta las trayectorias. Según el resumen, entender mejor lo que precede a la ciencia de impacto permitiría diseñar sistemas y políticas que mejoren las posibilidades de cada persona. Solo se pudo leer el resumen, así que la clase no atribuye a esa revisión ninguna cifra sobre el azar.

### Edad y creatividad

Jones y Weinberg (2011) estudiaron con datos de premios Nobel la relación entre edad y creatividad. Según el resumen, varía mucho más con el tiempo que entre campos y sigue los cambios en la formación y en el peso de las contribuciones teóricas. Lección: la edad de los grandes aportes no es una ley fija.

Cuidado con la **selección**: el estudio mira a laureados, un grupo minúsculo y ya filtrado por haber sido reconocido; no dice qué ocurre con la mayoría. Los premios se ven en [B43C03](B43C03-premios-y-distinciones.md).

### Talento y suerte en un modelo simple, y por qué se discute

Pluchino y colaboradores (2018) construyeron un modelo basado en agentes. Parten de que el talento se distribuye de forma gaussiana y la riqueza, su medida de éxito, es muy desigual. Según el resumen, el modelo muestra que, aunque cierto talento es necesario, casi nunca las personas más talentosas llegan a los picos de éxito: las superan personas de talento promedio, pero considerablemente más afortunadas.

Es un modelo **estilizado**: lo que sale es consecuencia de las reglas puestas, y el resumen no muestra que describan carreras científicas reales. Aquí se trata como **ilustración de lo que puede pasar** bajo ciertos supuestos, no como medición del azar en la ciencia. No se pudo contrastar su recepción crítica; si lo usas, búscala.

Janosov y colaboradores (2020) están más cerca de los datos. Según su resumen, separaron suerte y habilidad individual en cine, música, libros y ciencia, y compararon el factor de suerte entre campos; concluyen que la suerte afecta de forma consistente el impacto en todos los sectores considerados. El resumen no permite saber cuánto pesa en cada uno.

### Una simulación para sentirlo

Simulación **propia de esta clase, no réplica de un estudio**. Mil personas ficticias con talento entre 0 y 1 (promedio 0,6) enfrentan 80 eventos: la mitad oportunidades (se aprovechan con probabilidad igual al talento y duplican el capital) y la otra mitad contratiempos (con probabilidad 0,5 pierden la mitad del capital, sin importar el talento).

```python
import random, statistics

def simular(semilla, n=1000, eventos=80):
    random.seed(semilla)
    talento = [min(max(random.gauss(0.6, 0.1), 0.0), 1.0) for _ in range(n)]
    capital = []
    for t in talento:
        c = 10.0
        for _ in range(eventos):
            if random.random() < 0.5:        # llega una oportunidad
                if random.random() < t:      # se aprovecha según el talento
                    c *= 2
            elif random.random() < 0.5:      # contratiempo: no depende del talento
                c /= 2
        capital.append(c)
    orden = sorted(range(n), key=lambda i: -capital[i])
    mejor = max(range(n), key=lambda i: talento[i])
    return orden.index(mejor) + 1, talento, orden

pos, talento, orden = simular(43)
print("Talento medio de todos:", round(sum(talento) / len(talento), 3))
print("Talento medio de los 10 primeros:", round(sum(talento[i] for i in orden[:10]) / 10, 3))
print("Posición de la persona más talentosa:", pos, "de 1000")
posiciones = sorted(simular(1000 + s)[0] for s in range(20))
print("Posición de la más talentosa en 20 repeticiones:", posiciones)
print("Mediana:", statistics.median(posiciones))
```

Salida real con `uv run --no-project python`:

```
Talento medio de todos: 0.601
Talento medio de los 10 primeros: 0.71
Posición de la persona más talentosa: 558 de 1000
Posición de la más talentosa en 20 repeticiones: [1, 2, 3, 6, 26, 32, 70, 93, 101, 101, 115, 185, 202, 209, 218, 222, 261, 394, 410, 442]
Mediana: 108.0
```

Los diez primeros tienen talento medio 0,71, claramente sobre el 0,60 del total: el talento **sí cuenta**. Pero la persona más talentosa quedó 558.ª en una corrida y, en veinte repeticiones, fue desde la 1.ª hasta la 442.ª, con mediana 108. No muestra nada sobre ciencia real: cambia los supuestos y cambia el resultado.

### Qué se puede hacer con muchos intentos

Si el momento de un éxito es difícil de predecir, tiene sentido **aumentar los intentos distintos** sin bajar su calidad. Son propuestas de la clase, no resultados de los estudios:

- **Varias apuestas, no una.** Un artículo, una colaboración, un proyecto y un fondo a la vez, con riesgos distintos. Si una falla, las otras siguen. Ver [B43C05](B43C05-un-plan-de-reconocimiento-honesto.md).
- **Intentar otra vez con información.** Un rechazo tiene mucho azar; revisarlo, tomar lo útil y reenviar es decisión tuya. Ver [B41C01](../41-la-vida-de-quien-investiga/B41C01-impostor-y-agotamiento.md).
- **Quitar obstáculos para ser leído:** acceso abierto, datos, código e identificadores ([B22C01](../22-identidad-reputacion-y-trayectoria-cientifica/B22C01-orcid-doi-y-afiliacion.md)). No garantiza nada.

### Por qué una trayectoria típica no pronostica la tuya

Un patrón promedio resume a muchas personas y oculta la variación individual: que el trabajo más citado suela aparecer a mitad de carrera no dice cuándo ocurrirá el tuyo, ni si ocurrirá. Los datos cubren a quienes permanecieron y publicaron, las bases favorecen ciertos idiomas y países ([B25C03 — Bibliometría, redes y sesgos](../25-metricas-bibliometricas-citas-e-indice-h/B25C03-bibliometria-redes-y-sesgos.md)) y un modelo estima probabilidades de un grupo, no de una persona. Ninguna estadística puede decirte «a tu edad ya es tarde».

## Ejemplo trabajado paso a paso

Volvamos a Renata. Todo es ficticio.

1. **Hecho.** Su primer artículo es rechazado con un informe de dos párrafos.
2. **Separar.** Lo que depende de ella (claridad, diseño, elección de revista, reenvío) y lo que no (quién revisó, el tema de moda).
3. **Leer el informe.** Corrige las críticas útiles y explica mejor la que refleja un desacuerdo de enfoque.
4. **Cartera.** Reenvía a otra revista y avanza un segundo trabajo de riesgo distinto: un conjunto de datos abierto.
5. **Visibilidad.** Sube un preprint ([B21C01](../21-ecosistema-mundial-de-publicacion-cientifica/B21C01-preprint-servers-y-requisitos.md)) y comparte el código.
6. **Comparar con cuidado.** Del mayor alcance del artículo de Ignacio anota qué pudo ser azar, qué ventaja y qué mérito; no concluye nada sobre su valor.
7. **Revisión.** A los seis meses tiene cuatro apuestas en marcha, con riesgos distintos.
8. **Límite honesto.** No sabe si alguna será reconocida; sabe que la cantidad de intentos de calidad depende de ella.

## Qué sostiene la evidencia y qué no

Sinatra y colaboradores (2016) muestran, con miles de personas, que el momento del trabajo de mayor impacto es en buena parte aleatorio descontada la productividad, y que hay un factor individual persistente; se midieron citas, un indicador parcial. Janosov y colaboradores (2020) hallan señales de azar en varios sectores creativos. Pluchino y colaboradores (2018) es un modelo estilizado; Jones y Weinberg (2011) estudian laureados, un grupo seleccionado; Fortunato y colaboradores (2018) es una revisión general. No se sabe cuánto de la desigualdad de reconocimiento es azar y cuánto ventaja acumulada ([B43C01](B43C01-efecto-mateo-y-ventaja-acumulativa.md)), ni cómo se comporta el azar en carreras latinoamericanas. Nada de esto muestra que hacer más intentos asegure reconocimiento: es una recomendación prudente de la clase, no un resultado probado.

## Ejercicios graduados

**Básico.** Un colega ficticio dice: «Sinatra prueba que todo es suerte, así que da lo mismo cuánto trabajes». Corrige esa lectura en dos frases, con base en el resumen.

<details><summary>Solución</summary>

«Según su resumen, descontada la productividad, el momento en que sale el trabajo de mayor impacto de una carrera es aleatorio; pero el proceso no es completamente aleatorio y hay un factor individual persistente (Q) además de la productividad. El estudio no prueba que todo sea suerte ni que el trabajo dé lo mismo: dice que cuándo llega el golpe más grande es difícil de predecir».

</details>

**Intermedio.** Modifica la simulación (por ejemplo, 20 eventos en vez de 80, o contratiempos que afecten más a quien tiene menos capital) y describe qué resultado cambia y qué conclusión ya no podrías sostener. Pega la salida real obtenida con `uv run --no-project python`.

<details><summary>Solución</summary>

Respuesta posible: con menos eventos el azar se acumula menos y la persona más talentosa suele quedar mejor ubicada; con contratiempos que dependen del capital, el azar se convierte en ventaja acumulada y se parece al efecto Mateo ([B43C01](B43C01-efecto-mateo-y-ventaja-acumulativa.md)). Debe incluir la salida real, nombrar el parámetro cambiado y cerrar diciendo que depende de los supuestos.

</details>

**Avanzado.** Una institución ficticia propone sortear el 30 % de sus fondos internos entre propuestas que superen un umbral de calidad, porque «el azar ya pesa mucho». Evalúala en una página: qué argumentos de la clase la apoyan, cuáles no y qué datos harían falta.

<details><summary>Solución</summary>

A favor: puede ser más transparente y barato que ordenar finamente. Con cuidado: el modelo de Pluchino y colaboradores (2018) es estilizado; los estudios citados no evalúan el sorteo como política; el umbral conserva juicio humano y sus sesgos ([B43C04](B43C04-sesgos-de-genero-pais-e-idioma.md)). Datos necesarios: cuánto coinciden los evaluadores ([B43C05](B43C05-un-plan-de-reconocimiento-honesto.md)), cuántas propuestas están cerca del umbral y qué opinan quienes postulan. Conclusión prudente: pregunta abierta que merece un piloto con evaluación.

</details>

## Errores frecuentes

1. **Concluir «da lo mismo lo que haga» o, al revés, «el mérito siempre gana».** Los estudios muestran azar y a la vez un papel de la productividad.
2. **Tomar un modelo simple como un hecho del mundo.**
3. **Generalizar desde laureados.**
4. **Usar una trayectoria típica para pronosticar tu vida.** Describe un grupo.
5. **Culparte de cada rechazo o atribuirte cada éxito.** Ambos tienen una parte de circunstancias.

## Prueba de autonomía
Sin IA, y con tu situación real o una ficticia, escribe: en cinco líneas, qué dice y qué no dice el estudio de Sinatra y colaboradores (2016); tu línea de tiempo con tres hitos marcados M, S o A y por qué; tres apuestas distintas que tienes o podrías tener en marcha, con su riesgo; y una frase que desmienta «todo es suerte» y otra que desmienta «el mérito siempre gana».

## Producto evaluable
Una nota de dos páginas con la línea de tiempo, una simulación propia modificada con su salida real y lectura crítica, la cartera de apuestas con riesgos y un párrafo final sobre lo que depende de ti, lo que no y los límites de lo que se sabe.

## Verificación
- ¿Distingues azar de «da lo mismo» y lo explicas con el estudio?
- ¿Dices qué no muestra un modelo simple y por qué?
- ¿Tu cartera tiene apuestas con riesgos distintos y no solo una?
- ¿Evitas usar una trayectoria típica como pronóstico individual?

## Profundización
Lee Sinatra y colaboradores (2016) y busca la discusión crítica sobre Pluchino y colaboradores (2018). Anota cómo se midió el impacto y qué excluye. Registra enlace, fecha y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Comprensión del azar | «Todo es suerte» o «mérito siempre gana» | Distingue azar de «da lo mismo» | Explica el azar en un modelo y lo aplica a un caso |
| Uso de la evidencia | Atribuye a los estudios lo que no dicen | Dice qué muestra cada fuente | Señala selección, supuestos y límites |
| Simulación | Sin salida real | Salida real y lectura simple | Modifica supuestos y explica qué conclusión cambia |
| Cartera de apuestas | Una sola apuesta | Varias apuestas | Varias con riesgos distintos y fechas de revisión |
| Cuidado y límites | Promete reconocimiento | Reconoce lo que no controla | Separa persona, circunstancia y límite del conocimiento |

## Fuentes de apoyo

Referencias comprobadas en Crossref (título y autores) el 17-12-2026; solo se leyeron los resúmenes y no se pudo comprobar la recepción crítica de cada trabajo.

- Sinatra, R., Wang, D., Deville, P., Song, C. y Barabási, A.-L. (2016). *Quantifying the evolution of individual scientific impact*. Science, 354(6312), aaf5239. [https://doi.org/10.1126/science.aaf5239](https://doi.org/10.1126/science.aaf5239) — Impacto aleatorio, productividad y factor Q. Consultado el 17-12-2026.
- Fortunato, S., Bergstrom, C. T., Börner, K., Evans, J. A., Helbing, D., Milojević, S., Petersen, A. M., Radicchi, F. y otros (2018). *Science of science*. Science, 359(6379), eaao0185. [https://doi.org/10.1126/science.aao0185](https://doi.org/10.1126/science.aao0185) — Revisión de la ciencia de la ciencia. Consultado el 17-12-2026.
- Jones, B. F. y Weinberg, B. A. (2011). *Age dynamics in scientific creativity*. PNAS, 108(47), 18910-18914. [https://doi.org/10.1073/pnas.1102895108](https://doi.org/10.1073/pnas.1102895108) — Edad y creatividad en laureados Nobel. Consultado el 17-12-2026.
- Pluchino, A., Biondo, A. E. y Rapisarda, A. (2018). *Talent versus luck: the role of randomness in success and failure*. Advances in Complex Systems, 21(3-4), 1850014. [https://doi.org/10.1142/S0219525918500145](https://doi.org/10.1142/S0219525918500145) — Modelo basado en agentes, discutible. Consultado el 17-12-2026.
- Janosov, M., Battiston, F. y Sinatra, R. (2020). *Success and luck in creative careers*. EPJ Data Science, 9, 9. [https://doi.org/10.1140/epjds/s13688-020-00227-w](https://doi.org/10.1140/epjds/s13688-020-00227-w) — Suerte y habilidad en varios sectores creativos. Consultado el 17-12-2026.

## Para seguir

- [B43C01 — Efecto Mateo y ventaja acumulativa](B43C01-efecto-mateo-y-ventaja-acumulativa.md): cuando el que tiene más recibe más.
- [B43C03 — Premios y distinciones: cómo se deciden y quién los gana](B43C03-premios-y-distinciones.md): cómo funcionan los premios.
- [B43C05 — Un plan de reconocimiento honesto](B43C05-un-plan-de-reconocimiento-honesto.md): la cartera de apuestas con indicadores propios.
- [B25C01 — Citas, índice h y métricas básicas](../25-metricas-bibliometricas-citas-e-indice-h/B25C01-citas-indice-h-y-metricas-basicas.md): qué miden las citas.
- [B41C01 — Impostor y agotamiento](../41-la-vida-de-quien-investiga/B41C01-impostor-y-agotamiento.md): cuidarte ante el rechazo.
- [Solución orientativa de esta clase](../../solutions/B43C02.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B43C01 · Efecto Mateo y ventaja acumulativa](B43C01-efecto-mateo-y-ventaja-acumulativa.md) | [Bloque 43](README.md) · [Índice](../INDEX.md) | [B43C03 · Premios y distinciones: cómo se deciden y quién los gana →](B43C03-premios-y-distinciones.md) |
<!-- /nav -->
