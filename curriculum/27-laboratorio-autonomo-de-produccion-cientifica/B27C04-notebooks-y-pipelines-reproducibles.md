<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B27C03 · Empaquetado y depósito preparado](B27C03-empaquetado-y-deposito-preparado.md) | [Bloque 27](README.md) · [Índice](../INDEX.md) | [B27C05 · Replicar un paper ajeno →](B27C05-replicar-un-paper-ajeno.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B27C04 — Notebooks y pipelines reproducibles

Bloque: Laboratorio autónomo de producción científica. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Pasar de la exploración a un análisis que corre de cero. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

Notebook: documento que intercala texto, código y resultados, ejecutable por celdas. Pipeline: secuencia de pasos con entradas y salidas declaradas que se ejecuta completa con un comando. Estado oculto: valores en memoria de los que depende un resultado y que no se deducen de leer el documento.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un notebook tiene tres celdas: cargar, excluir un valor extremo, calcular la media. Ejecutadas en orden dan 11. Si la segunda se salta, dan 32. El código en pantalla es el mismo en ambos casos.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Los datos son sintéticos, elegidos para que el efecto se vea.

![Tres órdenes de ejecución de las mismas tres celdas de un notebook producen 11, 32 y un error, frente a un pipeline que siempre corre de cero](../../assets/diagramas/clases/B27C04.svg)

## Caso de apertura

Tu artículo volvió de revisión con una petición razonable: repetir la figura 3 excluyendo a los participantes de la primera semana (situación ficticia). Abres el notebook con el que la hiciste hace siete meses. Tiene 112 celdas, los números de ejecución van salteados, hay tres celdas llamadas «prueba», una ruta a una carpeta de tu portátil anterior y un comentario que dice «correr esto antes de lo de abajo, menos si ya». Pulsas «ejecutar todo» y falla en la celda 14. Lo arreglas, termina, y la figura 3 sale distinta de la publicada, antes siquiera de aplicar la exclusión.

Tienes diez días para responder. Puedes parchear celdas hasta que la figura se parezca a la original, lo que equivale a buscar el código que produce el resultado deseado. Puedes reconstruir el análisis como un pipeline y aceptar que quizá debas comunicar a la revista que una cifra publicada no se reobtiene. La segunda opción es más cara y más incómoda. Esta clase trata de cómo se hace, y sobre todo de cómo no llegar a esa situación.

## Conceptos clave en detalle

**Estado oculto.** *Definición:* información en memoria que condiciona un resultado sin estar determinada por el documento leído de arriba abajo. *Definición operacional:* reiniciar el entorno y ejecutar todo en orden produce otra salida o un error. *Contraejemplo:* una constante definida en la primera celda y usada en la última no es estado oculto: la lectura secuencial la explica.

**Ejecución de cero.** *Definición:* obtener los resultados partiendo de un entorno nuevo y de los datos de entrada. *Definición operacional:* en una copia limpia, un comando documentado genera todas las salidas sin intervención manual. *Contraejemplo:* «a mí me corre» en una sesión abierta desde hace tres semanas.

**Dato crudo inmutable.** *Definición:* archivo de entrada que ningún paso modifica. *Definición operacional:* su hash es idéntico antes y después de ejecutar el pipeline. *Contraejemplo:* un script que limpia el CSV y lo guarda sobre sí mismo; la segunda ejecución ya no parte del mismo dato.

**Idempotencia.** *Definición:* ejecutar dos veces produce lo mismo que ejecutar una. *Definición operacional:* correr el pipeline dos veces seguidas deja salidas idénticas byte a byte, o diferencias explicadas y acotadas. *Contraejemplo:* un paso que añade filas al final de `resultados.csv` duplica los resultados en la segunda corrida.

**Entorno declarado.** *Definición:* descripción de lo que el código necesita para correr. *Definición operacional:* versión del lenguaje y de las dependencias en un archivo que permite recrearlas; en este repositorio se usa Python 3.11+ y uv. *Contraejemplo:* «requiere pandas» sin versión.

**Prueba de humo.** *Definición:* comprobación rápida de que el pipeline completo corre y produce algo con la forma esperada. *Definición operacional:* un comando, sobre datos pequeños, con al menos una aserción sobre la salida. *Contraejemplo:* revisar visualmente que la gráfica «se ve bien».

## Desarrollo

### Explorar y producir son dos modos

El notebook es excelente para pensar: mirar datos, probar una idea, equivocarse barato. Sus virtudes para explorar (ejecutar en cualquier orden, conservar estado, editar sobre la marcha) son sus defectos para producir evidencia. No hay que abandonarlo; hay que saber en qué momento algo pasa de «a ver qué sale» a «esto va a sostener una afirmación», y cambiar de modo ahí.

| Aspecto | Modo exploración | Modo producción |
|---|---|---|
| Orden de ejecución | Libre | Fijo, de cero |
| Rutas | Lo que funcione hoy | Relativas al proyecto |
| Funciones | Opcionales | Pasos con entrada y salida |
| Cifras del texto | Ninguna | Todas salen de aquí |
| Criterio de calidad | Aprendí algo | Otra persona obtiene lo mismo |

### Anatomía mínima de un pipeline

No hace falta un orquestador. Cuatro elementos bastan para la mayoría de los trabajos de una persona: una carpeta de datos crudos de solo lectura, funciones para cada etapa, un punto de entrada que las llama en orden y una carpeta de salidas que se puede borrar entera sin pena.

```mermaid
flowchart LR
    A[datos/crudos<br/>solo lectura] --> B[limpiar]
    B --> C[analizar]
    C --> D[tablas y figuras]
    D --> E[salidas/<br/>borrable]
    F[entorno declarado] -.-> B
    G[parámetros y semilla] -.-> C
    E --> H[prueba: borrar salidas<br/>y volver a correr]
```

La prueba decisiva está en `H`: si te da miedo borrar `salidas/`, hay algo en ella que no sabes regenerar.

### Del notebook al pipeline en cinco movimientos

Primero, congela lo que hay: copia el notebook tal cual y guarda sus salidas actuales como referencia. Segundo, reinicia y ejecuta todo; anota cada fallo, porque cada uno es una dependencia oculta. Tercero, identifica las celdas de las que dependen las cifras que vas a afirmar y descarta el resto del camino de producción. Cuarto, convierte esas celdas en funciones que reciben sus entradas como argumentos y devuelven sus salidas. Quinto, escribe el punto de entrada, córrelo en una copia limpia y compara contra la referencia del primer paso.

Si la comparación no coincide, no ajustes hasta que coincida. Localiza la primera etapa donde diverge y averigua por qué. Puede ser un error antiguo, uno nuevo o una versión de biblioteca, y la respuesta es distinta en cada caso.

### Fuentes habituales de no determinismo

Orden de archivos devuelto por el sistema (usa `sorted`), iteración sobre conjuntos, semillas sin fijar, fecha actual incrustada en la salida, dependencias sin versión, datos descargados de una URL que cambia y operaciones en paralelo cuyo orden varía. Pimentel et al. (2019) estudiaron a gran escala notebooks publicados en GitHub y documentaron que muchos no se ejecutan o no reproducen sus resultados, con causas como dependencias ausentes y ejecución fuera de orden.

### Qué pedirle a un asistente de IA

Convertir celdas en funciones, proponer aserciones o explicar un error son buenos usos. Dos usos son peligrosos: pedirle que «haga que salga la misma figura», que invita a ajustar el código hacia el resultado, y dejar que modifique datos crudos para resolver un error. Formula el encargo con la restricción: «no toques `datos/crudos/`, no cambies ninguna exclusión y, si una salida difiere de la referencia, detente y dímelo».

## Ejemplo trabajado paso a paso

Vamos a reproducir el fallo del estado oculto con datos **sintéticos**, sin necesidad de Jupyter.

1. Los datos son `[10, 12, 11, 95]`. El 95 es el valor que la segunda celda excluye.
2. Representa cada celda como una función que lee y modifica un diccionario `estado`, que hace de memoria del kernel.
3. Predice: en orden 1, 2, 3 la media es (10 + 12 + 11)/3 = 11. Sin la celda 2, la media es 128/4 = 32. Sin la celda 1, no hay datos.
4. Ejecuta:

```python
datos = [10, 12, 11, 95]

def celda_1(estado):
    estado["x"] = list(datos)

def celda_2(estado):
    estado["x"] = [v for v in estado["x"] if v < 50]

def celda_3(estado):
    return sum(estado["x"]) / len(estado["x"])

def correr(orden):
    estado, salida = {}, None
    for celda in orden:
        try:
            salida = celda(estado)
        except KeyError as e:
            return f"KeyError: {e}"
    return salida

print("1,2,3 :", correr([celda_1, celda_2, celda_3]))
print("1,3   :", correr([celda_1, celda_3]))
print("2,3   :", correr([celda_2, celda_3]))
```

5. Lee la salida: `11.0`, `32.0` y `KeyError: 'x'`.
6. Fíjate en cuál es el peligroso. El tercero avisa. El segundo entrega un número con toda normalidad, casi el triple del primero.
7. Reescribe sin estado compartido: `media(excluir(cargar(), umbral=50))`. Ya no existe la posibilidad de «olvidar ejecutar» la exclusión, y el umbral queda visible como parámetro.
8. Añade una prueba de humo: comprueba que la salida sobre estos cuatro valores es 11 y que la lista `datos` sigue teniendo cuatro elementos después de correr (dato crudo intacto).
9. Comprueba idempotencia: ejecuta dos veces. Ambas deben dar 11.
10. Escribe en el README del análisis la línea que lo ejecuta todo, pídele a otra persona que la corra en su equipo y anota cada pregunta que te haga. Cada pregunta es documentación que faltaba.

## Qué sostiene la evidencia y qué no

**Sostiene** que la ejecución fuera de orden y las dependencias no declaradas son causas reales y frecuentes de no reproducibilidad en notebooks publicados (Pimentel et al., 2019). **Sostiene** como práctica razonable un conjunto de reglas para escribir y compartir notebooks (Rule et al., 2019) y para organizar proyectos computacionales (Wilson et al., 2017).

**No sostiene** que los notebooks sean inadecuados para investigar: un notebook que se ejecuta de cero, con entorno declarado, puede ser plenamente reproducible. **No sostiene** que un pipeline que corre sea correcto; puede producir de forma impecable y repetible una cifra errónea.

**Queda a juicio** cuánta infraestructura merece cada proyecto. Contenedores, orquestadores e integración continua aportan garantías y cuestan tiempo de aprendizaje y mantenimiento. Para un análisis de una tarde, el criterio mínimo sigue siendo uno: borrar las salidas, correr un comando, obtener lo mismo.

## Ejercicio guiado

Toma un notebook propio o uno sintético de al menos ocho celdas. Reinicia, ejecuta todo en orden y registra cada fallo o diferencia. Clasifica cada uno: estado oculto, ruta, dependencia, dato o no determinismo.

## Laboratorio aplicado

Convierte ese notebook en un script con tres funciones (cargar, analizar, informar) y un punto de entrada. Ejecútalo dos veces en una carpeta limpia dentro de un expediente creado con `paper-init`, genera el manifiesto con `paper-manifest` y verifica con `paper-verify`.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Que un notebook muestre código y resultado en la misma página prueba que ese código produjo ese resultado?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B27C04.md).

## Producto de evaluación

Pipeline que corre de cero con un comando, entorno declarado, prueba de humo y nota de diferencias respecto del notebook original.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

### Ejercicio 1 (básico)

Señala qué problema de reproducibilidad hay en cada línea: (a) `open("/Users/yo/Desktop/datos.csv")`; (b) `for f in os.listdir("crudos"):` seguido de una concatenación cuyo orden importa; (c) `df.to_csv("crudos/datos.csv")` después de limpiar.

<details><summary>Solución</summary>

(a) Ruta absoluta de un equipo concreto: en otro no existe; usar una ruta relativa al proyecto. (b) No determinismo: `os.listdir` no garantiza orden; usar `sorted(os.listdir("crudos"))`. (c) Se sobrescribe el dato crudo: la segunda ejecución parte de datos ya limpiados; escribir en una carpeta de salidas o de intermedios.

</details>

### Ejercicio 2 (intermedio)

Con los datos `[10, 12, 11, 95]`, alguien ejecuta la celda 1, luego la 2, después edita el umbral de la celda 2 de 50 a 11,5 y la vuelve a ejecutar sin correr de nuevo la 1, y finalmente corre la 3. ¿Qué media obtiene? ¿Y qué media obtendría si después cambia el umbral otra vez a 50 y repite solo las celdas 2 y 3?

<details><summary>Solución</summary>

Tras la primera pasada quedan `[10, 12, 11]`. Con umbral 11,5 quedan `[10, 11]` y la media es 10,5. Al volver a 50 y repetir 2 y 3, la media sigue siendo 10,5: el 12 ya no está en memoria, así que ningún umbral lo recupera. Alguien que lea el notebook verá umbral 50 y resultado 10,5, cuando una ejecución de cero da 11. La causa es que la celda 2 sobrescribe su propia entrada.

</details>

### Ejercicio 3 (avanzado)

Reconstruiste un análisis y la cifra principal sale 0,41 donde el artículo publicado dice 0,47 (caso ficticio). Escribe el procedimiento de diagnóstico y lo que harías en cada uno de estos desenlaces: la diferencia se debe a una versión de biblioteca; a una exclusión aplicada dos veces en el notebook; no logras explicarla.

<details><summary>Solución</summary>

Diagnóstico: guardar ambos estados, comparar salidas intermedias etapa por etapa (número de filas, medias por columna) y localizar la primera divergencia; no editar código buscando 0,47. Versión de biblioteca: documentar el cambio de comportamiento, decidir cuál es el correcto y fijar la versión. Exclusión duplicada: es un error en el resultado publicado; informar a coautores, evaluar si cambia la conclusión y, según eso, comunicar una corrección a la revista. Sin explicación: decirlo. Informar que la cifra no se reobtiene, entregar ambos materiales y no presentar ninguna de las dos como verificada.

</details>

## Errores frecuentes

1. **Entregar el notebook con la sesión de trabajo.** Las salidas guardadas pueden proceder de un orden de ejecución que ya no existe.
2. **Ajustar hasta que coincida con la figura vieja.** Convierte una comprobación en una búsqueda del resultado deseado.
3. **Modificar los datos crudos.** Destruye el punto de partida contra el que se podría diagnosticar cualquier cosa.
4. **Fijar la semilla y dar el asunto por resuelto.** Quedan rutas, versiones, orden de archivos y estado oculto.
5. **Probar solo en el propio equipo.** Las dependencias que ya tienes instaladas son invisibles para ti.
6. **Sobreinvertir en infraestructura.** Semanas configurando herramientas no sustituyen la prueba de correr de cero.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Ejecución | Requiere pasos de memoria | Un comando en copia limpia | Verificado por otra persona |
| Datos | Se modifican los crudos | Crudos intactos, salidas separadas | Hash de crudos comprobado |
| Entorno | No declarado | Versiones declaradas | Entorno recreado desde el archivo |
| Comprobación | Inspección visual | Prueba de humo con aserción | Idempotencia comprobada |
| Diferencias | Ocultadas o parcheadas | Listadas | Explicadas por etapa, con decisión |

## Fuentes de apoyo

- Rule, A. et al. (2019). *Ten simple rules for writing and sharing computational analyses in Jupyter Notebooks*. PLOS Computational Biology. [doi:10.1371/journal.pcbi.1007007](https://doi.org/10.1371/journal.pcbi.1007007) — Reglas de estructura y entrega de notebooks; leer las relativas a documentar el proceso y a modularizar.
- Pimentel, J. F., Murta, L., Braganholo, V. y Freire, J. (2019). *A Large-Scale Study About Quality and Reproducibility of Jupyter Notebooks*. IEEE/ACM 16th International Conference on Mining Software Repositories. [doi:10.1109/MSR.2019.00077](https://doi.org/10.1109/MSR.2019.00077) — Evidencia empírica sobre por qué fallan; leer la taxonomía de problemas de ejecución.
- Wilson, G. et al. (2017). *Good enough practices in scientific computing*. PLOS Computational Biology. [doi:10.1371/journal.pcbi.1005510](https://doi.org/10.1371/journal.pcbi.1005510) — Base para la organización mínima de un proyecto; leer las secciones de gestión de datos y organización.

## Para seguir

- [B27C01 — Protocolo, datos y análisis reproducible](B27C01-protocolo-datos-y-analisis-reproducible.md): el protocolo y el manifiesto que rodean a este pipeline.
- [B27C05 — Replicar un paper ajeno](B27C05-replicar-un-paper-ajeno.md): qué ocurre cuando el pipeline que intentas correr es de otra persona.
- [B27C03 — Empaquetado y depósito preparado](B27C03-empaquetado-y-deposito-preparado.md): cómo se entrega el resultado.
- [Solución orientativa de B27C04](../../solutions/B27C04.md): ábrela solo después de tu intento.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B27C03 · Empaquetado y depósito preparado](B27C03-empaquetado-y-deposito-preparado.md) | [Bloque 27](README.md) · [Índice](../INDEX.md) | [B27C05 · Replicar un paper ajeno →](B27C05-replicar-un-paper-ajeno.md) |
<!-- /nav -->
