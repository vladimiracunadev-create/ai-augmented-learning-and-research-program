<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C05 · Visualización honesta](B07C05-visualizacion-honesta.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B08C01 · Rúbricas y anclajes →](../08-evaluacion/B08C01-rubricas-y-anclajes.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B07C06 — Control de versiones para investigación

Bloque: Laboratorios · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Usar Git para reconstruir cualquier resultado.

## Concepto y glosario
Un sistema de control de versiones registra estados sucesivos de un conjunto de archivos, con autor, fecha y mensaje, y permite recuperar cualquiera de ellos. Git es el más extendido. En investigación, su valor está en unir un resultado informado con el estado exacto del código que lo produjo.

**En palabras sencillas:** es poder contestar «¿con qué versión salió el número de la tabla 2?» y después volver a esa versión sin romper lo que tienes hoy.

![Historial de Git con la etiqueta informe-v1 en el estado que produjo 80,0 y el commit actual que produce 89,5](../../assets/diagramas/clases/B07C06.svg)

## Caso de apertura

Un equipo de tres personas envió un informe en abril. En noviembre, un evaluador pide recalcular la tabla 2 excluyendo un subgrupo. En la carpeta compartida hay `analisis.py`, `analisis_v2.py`, `analisis_final.py`, `analisis_final_ok.py` y `analisis_final_ok_CORREGIDO.py`. Nadie recuerda cuál generó la tabla. Ejecutan el último y obtienen valores distintos de los publicados, incluso antes de excluir a nadie.

Tienen dos opciones malas: responder al evaluador con la tabla nueva completa, lo que cambia en silencio resultados que nadie pidió cambiar, o editar a mano la tabla antigua, lo que produce un documento que ningún código genera. Con un historial y una etiqueta puesta el día del envío, la tarea habría sido: recuperar ese estado, comprobar que reproduce la tabla, hacer la exclusión encima y mostrar la diferencia.

## Conceptos clave en detalle

**Repositorio.** Carpeta de trabajo junto con su historial. *Definición operacional:* contiene un directorio `.git` y responde a `git log`. *Contraejemplo:* una carpeta sincronizada en la nube con «versiones anteriores» guarda copias por archivo y no estados coherentes del conjunto.

**Commit.** Estado registrado del conjunto de archivos seguidos, con autor, fecha, mensaje y referencia a su antecesor. *Definición operacional:* tiene un identificador con el que se puede recuperar exactamente ese contenido. *Contraejemplo:* guardar el archivo en el editor no crea un commit; si se sobrescribe, ese estado puede perderse.

**Etiqueta.** Nombre legible asignado a un commit que importa. *Definición operacional:* `informe-v1` apunta al estado con que se produjo lo enviado. *Contraejemplo:* una rama llamada `final` se mueve cada vez que se le agregan commits; no sirve para fijar un resultado.

**Archivo excluido.** Archivo que deliberadamente no se versiona. *Definición operacional:* coincide con un patrón de `.gitignore` y su ausencia está documentada. *Contraejemplo:* agregar a `.gitignore` una contraseña **después** de haberla incluido en un commit no la saca del historial.

## Desarrollo

### El modelo mental mínimo

Para trabajar solo en un proyecto de investigación bastan tres lugares y cuatro verbos.

```mermaid
flowchart LR
    A[Carpeta de trabajo: lo que editas] -->|git add| B[Área de preparación: lo que irá en el commit]
    B -->|git commit| C[Historial: estados registrados]
    C -->|git tag| D[Estado con nombre: informe-v1]
    C -.->|git diff| A
```

El área de preparación te deja decidir que un commit contenga la corrección del filtro y no el experimento a medias que tienes en otro archivo. Antes de cada commit, `git status` te dice qué va a entrar.

### Qué se versiona y qué no

| Material | ¿En Git? | Cómo se conserva la reconstrucción |
|---|---|---|
| Código de limpieza y análisis | Sí | Commits y etiquetas |
| Manuscrito en texto plano, diccionario de datos | Sí | Commits |
| Datos pequeños, sintéticos o abiertos | Normalmente sí | Commits |
| Datos grandes | No | Ubicación y huella SHA-256 anotadas en el repositorio |
| Datos personales o restringidos | **No** | Procedimiento de acceso documentado |
| Claves y contraseñas | **Nunca** | Fuera del repositorio |
| Resultados que se regeneran | Según el caso | El comando que los genera |

La fila de datos personales merece énfasis: el historial conserva lo que borraste, y un repositorio se copia entero. Si algo sensible llegó a un commit compartido, eliminar el archivo en un commit posterior no lo resuelve; hay que tratarlo como una filtración y avisar a quien corresponda.

### Commits que sirven en noviembre

Un commit útil para investigación es pequeño, deja el análisis en estado ejecutable y tiene un mensaje que dice qué cambió y por qué. «Excluye sesiones de menos de 2 minutos según protocolo, sección 3» permite decidir meses después; «update» obliga a leer la diferencia. Dos reglas adicionales: separa los cambios de formato de los cambios de método, porque mezclados esconden el segundo, y registra en commits distintos el cambio de datos y el de código cuando quieras poder atribuir a uno de ellos una variación del resultado.

Ram (2013) describe cómo este tipo de práctica puede aportar reproducibilidad y transparencia al trabajo científico, y Blischak, Davenport y Wilson (2016) ofrecen una introducción pensada para investigadores.

### Git no guarda el entorno

Recuperar el commit de abril te devuelve el código de abril, no el Python de abril, ni las bibliotecas, ni los datos excluidos. Por eso el control de versiones se apoya en lo visto en [B07C01](B07C01-entorno-reproducible.md) y [B07C04](B07C04-limpieza-y-documentacion-de-datos.md): el manifiesto de entorno y las huellas de los insumos viven **dentro** del repositorio, de modo que la etiqueta los fija junto con el código.

### Con un asistente de código

Un agente que edita archivos puede cambiar diez cosas cuando le pediste una. Git es el instrumento de auditoría natural: haz un commit antes de la sesión, revisa `git diff` después y acepta solo lo que entiendes. No le delegues operaciones que reescriben o descartan historial, como `git reset --hard` o un envío forzado. Y recuerda que un commit registra quién lo firmó, no quién pensó el cambio: la declaración de uso de IA se escribe aparte.

## Ejemplo trabajado paso a paso

Un análisis de juguete, en una carpeta nueva y sin datos reales.

1. **Crear el proyecto.** `notas.txt` contiene 70, 80 y 90, uno por línea. `analisis.py` contiene:

   ```python
   import statistics as st
   print(st.mean(float(x) for x in open("notas.txt")))
   ```

2. **Registrar el estado inicial.**

   ```bash
   git init -b main
   git add notas.txt analisis.py
   git commit -m "Análisis con la media"
   ```

   Si Git pide nombre y correo, configúralos en tu máquina antes de continuar.
3. **Ejecutar y fijar lo enviado.** `python3 analisis.py` imprime `80.0`. Ese es el número del informe: `git tag informe-v1`.
4. **Seguir trabajando.** Un mes después cambias `mean` por `median` y el archivo de notas pasa a 70, 80, 99 y 100. Haces `git commit -am "Cambia a mediana y agrega un caso"`. Ahora el script imprime `89.5`.
5. **Llega la pregunta.** «¿Por qué el informe dice 80 y ustedes obtienen 89,5?». `git diff --stat informe-v1 HEAD` muestra que cambiaron dos archivos: `analisis.py` y `notas.txt`.
6. **Reconstruir sin tocar el trabajo actual.**

   ```bash
   git worktree add ../revision informe-v1
   ```

   Dentro de `../revision`, `python3 analisis.py` vuelve a imprimir `80.0`. Tu carpeta principal no se movió.
7. **Atribuir.** `git diff informe-v1 HEAD` muestra que se combinaron un cambio de estadístico y un cambio de datos. Fue un error hacerlos en un solo commit: para saber cuánto aporta cada uno hay que ejecutar las dos combinaciones cruzadas.
8. **Responder y limpiar.** «El 80 corresponde a la media de 3 casos, estado `informe-v1`. El 89,5 es la mediana de 4 casos, estado actual». Después, `git worktree remove ../revision`.

## Qué sostiene la evidencia y qué no

Que Git permite recuperar estados registrados y comparar versiones es una propiedad documentada de la herramienta, comprobable con el ejemplo anterior y descrita en el libro oficial *Pro Git*. Su pertinencia para la práctica científica está argumentada en publicaciones metodológicas como Ram (2013) y Blischak et al. (2016).

No se sigue que usar Git haga reproducible un proyecto: faltan entorno, datos y un comando que funcione. Tampoco que un historial sea prueba de integridad o de prioridad por sí solo, porque fechas, autores e historia se pueden reescribir localmente. Y la curva de aprendizaje es real: para un equipo sin experiencia, imponer un flujo con ramas y revisiones puede costar más de lo que rinde; commits lineales y etiquetas en los hitos ya resuelven el caso de apertura.

## Ejercicios graduados

**Básico.** Mejora estos tres mensajes de commit: «cambios», «arreglo», «final».

<details><summary>Solución</summary>

No pueden mejorarse sin ver la diferencia, que es precisamente el problema. Versiones posibles, con información inventada para el ejercicio: «Excluye filas con nota fuera de 0–100 (regla R3)»; «Corrige división por cero en grupos sin observaciones»; «Regenera tabla 2 para el envío de abril». El tercero debería ir acompañado de una etiqueta, porque «final» describe una intención que caduca.

</details>

**Intermedio.** Editaste `analisis.py` (una corrección necesaria) y `graficos.py` (una prueba a medias). Quieres registrar solo la corrección. Escribe la secuencia y cómo compruebas que no se coló lo otro.

<details><summary>Solución</summary>

`git status` para ver ambos como modificados; `git add analisis.py`; `git diff --staged` para leer exactamente lo que entrará; `git commit -m "…"`. Después, `git status` debe seguir mostrando `graficos.py` como modificado y `git show --stat HEAD` debe listar solo `analisis.py`. Usar `git add .` o `git commit -a` habría incluido la prueba a medias.

</details>

**Avanzado.** Una compañera te avisa que hace tres semanas subió al repositorio compartido un CSV con nombres y correos de participantes, y que «ya lo borró en el commit de hoy». Ordena las acciones.

<details><summary>Solución</summary>

(1) Tratarlo como expuesto: el archivo sigue en el historial y en toda copia clonada desde entonces. (2) Restringir el acceso al repositorio en la medida en que tengan autoridad para hacerlo. (3) Avisar de inmediato a la persona responsable de datos o al comité correspondiente, que determina obligaciones de notificación. (4) Inventariar quién tuvo acceso y qué copias existen. (5) Solo después, y coordinadamente, evaluar la reescritura del historial y la purga en el servicio de alojamiento. (6) Prevenir: datos fuera del repositorio, `.gitignore` y revisión de `git status`. Empezar por reescribir el historial en silencio es un error: no recupera las copias y puede destruir evidencia sobre el incidente.

</details>

## Errores frecuentes

1. **Versionar por nombre de archivo.** `final_v3` no dice qué cambió ni garantiza que no haya cambiado después.
2. **Un commit gigante al final del mes.** Impide atribuir una variación del resultado a una decisión.
3. **No etiquetar lo enviado.** Es el único momento en que sabes con certeza qué estado produjo el documento.
4. **Confiar en `.gitignore` para lo ya registrado.** Solo afecta a archivos que todavía no se siguen.
5. **Aceptar los cambios de un agente sin leer la diferencia.** El historial quedará ordenado y contendrá decisiones que nadie tomó.

## Laboratorio guiado
En una carpeta nueva, fuera de cualquier proyecto real, reproduce el ejemplo con un cálculo tuyo sobre datos sintéticos. Haz al menos cinco commits, etiqueta uno como «informe», sigue trabajando hasta que el resultado cambie y luego reconstruye el número original con `git worktree`. Entrega la salida de `git log --oneline` y una nota que atribuya el cambio. Cuando uses una IA, pídele que te explique un comando antes de ejecutarlo y registra el aporte humano.

## Autonomía y transferencia
Sin IA: toma un trabajo tuyo de hace más de tres meses e intenta regenerar una cifra o figura que contenga. Escribe qué pudiste recuperar, qué no y qué commit o etiqueta habría hecho la diferencia.

## Producto evaluable
Repositorio de práctica con historial legible, una etiqueta y un informe de reconstrucción de una página.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Granularidad | Un commit con todo | Commits por decisión | Datos, método y formato separados |
| Mensajes | «update» | Qué cambió | Qué cambió y por qué, con referencia al protocolo |
| Hitos | Sin etiquetas | Estado informado etiquetado | Etiqueta con manifiesto de entorno e insumos |
| Reconstrucción | No intentada | Cifra original regenerada | Regenerada por otra persona desde cero |
| Cuidado | Datos sensibles o claves dentro | Exclusiones correctas | Política escrita de qué no entra y por qué |

## Fuentes de apoyo

- Ram, K. (2013). *Git can facilitate greater reproducibility and increased transparency in science*. Source Code for Biology and Medicine, 8. [https://doi.org/10.1186/1751-0473-8-7](https://doi.org/10.1186/1751-0473-8-7) — Casos de uso de Git en el trabajo científico.
- Blischak, J. D., Davenport, E. R. y Wilson, G. (2016). *A quick introduction to version control with Git and GitHub*. PLOS Computational Biology, 12(1). [https://doi.org/10.1371/journal.pcbi.1004668](https://doi.org/10.1371/journal.pcbi.1004668) — Introducción para investigadores; síguela en paralelo al laboratorio.
- Chacon, S. y Straub, B. *Pro Git*. Sitio oficial de Git. [https://git-scm.com/book/en/v2](https://git-scm.com/book/en/v2) — Referencia de la herramienta; lee los dos primeros capítulos (comprobado en diciembre de 2026).

## Para seguir

- [B08C01 — Rúbricas y anclajes](../08-evaluacion/B08C01-rubricas-y-anclajes.md): con un laboratorio reconstruible, la pregunta pasa a ser cómo evaluarlo.
- [B15C02 — Interoperabilidad y versionado](../15-integraciones/B15C02-interoperabilidad-y-versionado.md): versionado cuando intervienen varios sistemas.
- [B27C03 — Empaquetado y depósito preparado](../27-laboratorio-autonomo-de-produccion-cientifica/B27C03-empaquetado-y-deposito-preparado.md): qué se entrega a partir de un estado etiquetado.
- [Solución orientativa de esta clase](../../solutions/B07C06.md): ábrela solo después de haber intentado por tu cuenta la pregunta de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 6 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B07C05 · Visualización honesta](B07C05-visualizacion-honesta.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B08C01 · Rúbricas y anclajes →](../08-evaluacion/B08C01-rubricas-y-anclajes.md) |
<!-- /nav -->
