<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B25C02 · Evaluación responsable y métricas editoriales](B25C02-evaluacion-responsable-y-metricas-editoriales.md) | [Bloque 25](README.md) · [Índice](../INDEX.md) | [B25C04 · Manipulación de métricas →](B25C04-manipulacion-de-metricas.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B25C03 — Bibliometría, redes y sesgos

Bloque: Métricas bibliométricas, citas e índice h. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Analizar datos académicos sin inferir más de lo que permiten. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Coautoría: vínculo de colaboración; cocitación: dos obras referidas juntas; sesgo de cobertura: registros faltantes o desiguales por campo o idioma.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

La red de coautoría puede reflejar colaboración, pero no determina quién hizo una contribución ni causalidad.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Red de coautoría sintética con y sin el trabajo T3, mostrando que el nodo de mayor grado cambia de S a P](../../assets/diagramas/clases/B25C03.svg)

## Caso de apertura

Una fundación ficticia quiere financiar «al nodo central» de la investigación sobre sequía en una región andina. Le encarga a una analista un mapa de coautoría. El grafo es elocuente: un investigador está conectado con casi todos. La recomendación parece escribirse sola.

Antes de enviarla, la analista revisa los datos y encuentra tres cosas. El 40 % de la centralidad de esa persona proviene de un único informe de consorcio con sesenta firmantes. Dos nodos periféricos, «J. Quispe» y «Juan Quispe M.», parecen ser la misma persona. Y la base usada casi no recoge revistas locales en español, donde publica el grupo que instaló los pluviómetros comunitarios. Puede entregar el mapa como está, con una nota al pie, o decir a la fundación que su pregunta no se contesta con ese instrumento. Esta clase trata de qué puede afirmarse desde una red bibliométrica y con qué pruebas de robustez.

## Conceptos clave en detalle

**Red de coautoría.** Grafo en el que los nodos son personas y una arista une a quienes firman juntos al menos un documento. *Definición operacional:* se declara fuente, periodo, regla de desambiguación y cómo se pondera una arista. *Contraejemplo:* unir a dos personas porque trabajan en la misma universidad; eso es una red de afiliación.

**Cocitación.** Relación entre dos documentos citados conjuntamente por un tercero, formalizada por Small (1973). *Definición operacional:* la fuerza del vínculo entre A y B es el número de documentos cuya bibliografía contiene a ambos. *Contraejemplo:* que A cite a B es una cita directa y no una cocitación.

**Acoplamiento bibliográfico.** Relación entre dos documentos que comparten referencias. *Definición operacional:* se cuentan las obras presentes en ambas bibliografías. *Contraejemplo:* dos artículos sobre el mismo tema sin ninguna referencia común no están acoplados, por parecidos que sean.

**Grado.** Número de vecinos de un nodo. *Definición operacional:* en coautoría sin ponderar, cantidad de personas distintas con las que se ha firmado. *Contraejemplo:* leer grado 59 como «59 colaboraciones estrechas» cuando todas vienen de una sola firma masiva.

**Desambiguación.** Decisión sobre qué registros corresponden a la misma entidad. *Definición operacional:* existe una regla escrita que combina identificadores, afiliación, coautores y tema, y una categoría para casos dudosos. *Contraejemplo:* fusionar todos los «Wang, Y.» porque la cadena coincide.

**Sesgo de cobertura.** Diferencia sistemática entre lo que existe y lo que la fuente registra. *Definición operacional:* se compara la base con una lista independiente para un subconjunto conocido y se reporta qué falta. *Contraejemplo:* un error de tipeo aislado; es un error, pero no tiene dirección sistemática.

## Desarrollo

### Tres redes a partir de los mismos documentos

Con un mismo conjunto de artículos se pueden construir grafos que responden preguntas diferentes, y confundirlos es la fuente de muchas conclusiones infundadas.

```mermaid
flowchart TD
    D[Conjunto de documentos] --> A[Coautoria: persona - persona]
    D --> C[Cita directa: documento -> documento]
    D --> K[Cocitacion: citados juntos por un tercero]
    D --> B[Acoplamiento: comparten referencias]
    A --> QA[Quien firma con quien]
    C --> QC[Quien usa o discute a quien]
    K --> QK[Que obras percibe juntas la literatura]
    B --> QB[Que trabajos se apoyan en lo mismo]
```

La coautoría tiene dirección nula: si A firma con B, B firma con A. La cita directa tiene dirección. La cocitación puede crecer durante décadas, a medida que aparecen nuevos documentos citantes; el acoplamiento queda fijado cuando ambos documentos se publican.

### De la lista de autores al grafo

Un documento con k autores genera k(k − 1)/2 pares. Con 4 autores son 6 aristas; con 60 son 1.770. Sin corrección, unos pocos documentos masivos dominan la estructura. Las opciones habituales son excluir documentos por encima de cierto número de firmantes, ponderar cada arista de forma inversa al tamaño del equipo o reportar ambas versiones. Newman (2001) es un punto de partida clásico para el análisis de redes de colaboración científica, incluidas diferencias marcadas entre disciplinas. Ninguna regla es neutra: hay que declararla y mostrar qué cambia.

### Catálogo de sesgos y su prueba

| Sesgo | Síntoma | Prueba de robustez | Qué reportar |
|---|---|---|---|
| Cobertura por idioma o área | Grupos enteros ausentes o periféricos | Contrastar con un catálogo regional o listas institucionales | Fracción no recuperada |
| Homonimia | Nodos con grado inverosímil | Revisar muestra manual; usar ORCID cuando exista | Casos fusionados, separados y dudosos |
| Variantes de nombre | Nodos duplicados periféricos | Comparar antes y después de normalizar | Cambio en número de nodos |
| Firma masiva | Cliques enormes | Excluir o ponderar por tamaño | Ranking con y sin |
| Ventana temporal | Veteranos centrales | Repetir por periodos iguales | Estabilidad del resultado |

Mongeon y Paul-Hus (2015) documentan diferencias de cobertura de revistas entre Web of Science y Scopus por área, país e idioma, razón suficiente para no tratar ninguna de las dos como el universo.

### Privacidad y uso

Los nombres en un artículo son públicos; un perfil de relaciones construido sobre personas identificables es otra cosa. Para aprender, usa grafos sintéticos. Para un análisis real, recoge solo los campos necesarios, comprueba la normativa de protección de datos aplicable y no publiques inferencias sobre individuos, como quién «depende» de quién, que la red no sostiene. El identificador ORCID ayuda con la desambiguación y no autoriza por sí mismo cualquier uso de los datos asociados.

## Ejemplo trabajado paso a paso

Cinco trabajos sintéticos con autores anónimos: T1 {P, Q}, T2 {P, R}, T3 {P, Q, R, S}, T4 {S, U}, T5 {U}.

1. **Cuenta los pares de cada trabajo.** T1: 1. T2: 1. T3: 6. T4: 1. T5: 0.
2. **Une pares repetidos.** P–Q aparece en T1 y T3; P–R, en T2 y T3. Los 9 pares generan 7 aristas distintas: PQ, PR, PS, QR, QS, RS, SU.
3. **Calcula grados.** P: 3, Q: 3, R: 3, S: 4, U: 1. S es el nodo de mayor grado.
4. **Comprueba.** La suma de grados es 14, el doble de 7 aristas.
5. **Aplica una prueba de robustez: excluye T3**, el único trabajo con cuatro firmas. Quedan 3 aristas: PQ, PR, SU. Grados: P 2, Q 1, R 1, S 1, U 1.
6. **Compara.** El nodo más conectado pasa de S a P. S debía tres de sus cuatro vínculos a un solo documento.
7. **Automatiza y verifica** con biblioteca estándar (ejecutado para esta clase):

```python
from itertools import combinations
autores = {"T1": ["P", "Q"], "T2": ["P", "R"], "T3": ["P", "Q", "R", "S"],
           "T4": ["S", "U"], "T5": ["U"]}

def coautoria(trabajos):
    w = {}
    for t in trabajos:
        for par in combinations(sorted(autores[t]), 2):
            w[par] = w.get(par, 0) + 1
    return w

def grado(w):
    g = {}
    for a, b in w:
        g[a] = g.get(a, 0) + 1
        g[b] = g.get(b, 0) + 1
    return dict(sorted(g.items()))

for nombre, ts in [("completa", list(autores)), ("sin T3", ["T1", "T2", "T4", "T5"])]:
    w = coautoria(ts)
    print(nombre, "aristas:", len(w), "grado:", grado(w))
```

La salida es `completa aristas: 7 grado: {'P': 3, 'Q': 3, 'R': 3, 'S': 4, 'U': 1}` y `sin T3 aristas: 3 grado: {'P': 2, 'Q': 1, 'R': 1, 'S': 1, 'U': 1}`.

8. **Escribe la conclusión permitida.** «En este conjunto, la identidad del nodo de mayor grado depende de incluir o no un documento; no se sostiene designar un nodo central».

## Qué sostiene la evidencia y qué no

Los métodos de coautoría y cocitación tienen una tradición larga y bien descrita (Small, 1973; Newman, 2001), y son útiles para explorar la estructura de un campo, formular hipótesis y encontrar literatura. Que la cobertura de las bases es desigual está documentado (Mongeon y Paul-Hus, 2015).

No sostienen por sí solos afirmaciones sobre liderazgo, influencia intelectual, reparto del trabajo, mérito ni causalidad. Que dos personas estén unidas no informa de cómo fue su relación; que no lo estén no informa de que no hayan trabajado juntas. Una medida de centralidad es una propiedad del grafo que construiste, con tus decisiones dentro.

## Ejercicio guiado

Construye grafo sintético de cinco trabajos y autores; distingue citas, coautoría y tema; evita datos personales innecesarios.

## Laboratorio aplicado

Identifica duplicados, nombres ambiguos, fuentes y periodos. Explora cómo cambian métricas al excluir una base.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Coincidir en un grafo implica colaborar realmente?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B25C03.md).

## Producto de evaluación

Grafo sintético y auditoría de sesgo.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Básico.** ¿Qué relación hay en cada caso? (a) El artículo X incluye al Y en su bibliografía. (b) X e Y aparecen ambos en la bibliografía de Z. (c) X e Y citan ambos a W. (d) La autora de X firma Y junto con otra persona.

<details><summary>Solución</summary>

(a) Cita directa de X a Y. (b) Cocitación de X e Y por Z. (c) Acoplamiento bibliográfico entre X e Y por compartir W. (d) Hay un vínculo de coautoría entre las dos personas que firman Y; la relación entre X e Y es solo de autoría compartida por una persona.

</details>

**Intermedio.** Un conjunto sintético tiene 30 artículos de 3 autores y 1 informe de 40 autores, sin personas repetidas entre documentos. ¿Cuántas aristas de coautoría aporta cada parte y qué porcentaje del total aporta el informe?

<details><summary>Solución</summary>

Cada artículo de 3 autores aporta 3 pares: 30 × 3 = 90 aristas. El informe aporta 40 × 39 / 2 = 780. Total: 870. El informe, que es 1 de 31 documentos, aporta 780/870 ≈ 89,7 % de las aristas. Cualquier estadístico basado en aristas sin ponderar describirá sobre todo a ese documento.

</details>

**Avanzado.** La fundación del caso de apertura insiste en recibir «algo». Diseña una entrega de una página que sea útil y no sobreafirme.

<details><summary>Solución</summary>

Cinco bloques. Pregunta que sí se responde: qué grupos han publicado conjuntamente sobre sequía en esta fuente y periodo. Método: fuente, fechas, consulta, regla de desambiguación y de firmas masivas. Hallazgo: componentes de colaboración, mostrados con y sin el informe de consorcio, sin ranking de personas. Ausencias: literatura local en español no cubierta, con la lista de fuentes que habría que añadir y el caso de los pluviómetros como ejemplo de lo invisible. Recomendación: convocatoria abierta con criterios publicados y consulta a organizaciones locales, en lugar de asignar fondos al nodo de mayor grado. Se adjunta qué decisión no debe tomarse con este material.

</details>

## Errores frecuentes

- **Leer centralidad como liderazgo.** La posición en el grafo puede deberse a un solo documento, a la edad o a la cobertura.
- **Mezclar tipos de arista.** Citas y coautorías en un mismo grafo sin distinguir producen medidas sin interpretación.
- **Fusionar nombres por coincidencia de cadena.** Crea superinvestigadores inexistentes; no fusionar variantes crea el error opuesto.
- **Presentar un solo grafo.** Sin versiones alternativas no se sabe qué parte del hallazgo es decisión de procesamiento.
- **Confundir ausencia en la base con ausencia en el mundo.** El silencio de la fuente suele recaer sobre idiomas y regiones concretas.
- **Recolectar más datos personales de los necesarios.** Aumenta el riesgo sin mejorar la respuesta a la pregunta.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Definición de la red | Aristas sin definir | Nodos y aristas definidos | Fuente, periodo y reglas reproducibles |
| Desambiguación | Ausente | Regla escrita | Regla, casos dudosos y efecto en resultados |
| Robustez | Un solo grafo | Una prueba | Varias pruebas y conclusión que sobrevive |
| Sesgos | Mención genérica | Cobertura examinada | Contraste con fuente independiente |
| Inferencia | Atribuye mérito o causas | Descriptiva | Explicita qué decisiones no autoriza |

## Fuentes de apoyo

- Newman, M. E. J. (2001). *The structure of scientific collaboration networks*. Proceedings of the National Academy of Sciences. [DOI](https://doi.org/10.1073/pnas.98.2.404) — Sostiene la construcción y lectura de redes de coautoría; lee cómo define nodos y enlaces.
- Small, H. (1973). *Co-citation in the scientific literature: A new measure of the relationship between two documents*. Journal of the American Society for Information Science. [DOI](https://doi.org/10.1002/asi.4630240406) — Definición original de cocitación y su contraste con el acoplamiento bibliográfico.
- Mongeon, P., y Paul-Hus, A. (2015). *The journal coverage of Web of Science and Scopus: a comparative analysis*. Scientometrics. [DOI](https://doi.org/10.1007/s11192-015-1765-5) — Sostiene la advertencia sobre cobertura; lee diferencias por país e idioma.
- ORCID. *What is an ORCID iD and how do I use it?*. [Página oficial](https://support.orcid.org/hc/en-us/articles/360006897334-What-is-an-ORCID-iD-and-how-do-I-use-it) — Qué es el identificador y cómo se usa.
- DORA. *San Francisco Declaration on Research Assessment*. [Texto oficial](https://sfdora.org/read/) — Recomendaciones para no evaluar personas ni artículos por el factor de impacto de la revista.

## Para seguir

- [B25C01 — Citas, índice h y métricas básicas](B25C01-citas-indice-h-y-metricas-basicas.md): procedencia y deduplicación de los conteos.
- [B25C04 — Manipulación de métricas](B25C04-manipulacion-de-metricas.md): redes aplicadas a buscar anillos de citas, con sus límites.
- [B22C01 — ORCID, DOI y afiliación](../22-identidad-reputacion-y-trayectoria-cientifica/B22C01-orcid-doi-y-afiliacion.md): identificadores para desambiguar.
- [Solución orientativa de esta clase](../../solutions/B25C03.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 4 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B25C02 · Evaluación responsable y métricas editoriales](B25C02-evaluacion-responsable-y-metricas-editoriales.md) | [Bloque 25](README.md) · [Índice](../INDEX.md) | [B25C04 · Manipulación de métricas →](B25C04-manipulacion-de-metricas.md) |
<!-- /nav -->
