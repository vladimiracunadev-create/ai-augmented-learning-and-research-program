<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B06C05 · Cómo leer un artículo científico](../06-motor-de-conocimiento/B06C05-como-leer-un-articulo-cientifico.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B07C02 · Estadística descriptiva e incertidumbre →](B07C02-estadistica-descriptiva-e-incertidumbre.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B07C01 — Entorno reproducible

Bloque: Laboratorios · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Preparar un laboratorio verificable.

## Concepto y glosario
Reproducibilidad computacional implica que datos, código y entorno permiten obtener el resultado registrado.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Ejecuta el laboratorio en dos entornos si es posible; registra Python, comando y salida.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Manifiesto de un laboratorio reproducible: insumo con huella, entorno, comando y salida de referencia, y la diferencia entre 22 bytes LF y 25 bytes CRLF](../../assets/diagramas/clases/B07C01.svg)

## Caso de apertura

En marzo, una estudiante entrega un informe cuyo resultado principal es «la brecha media del grupo es 4,2 puntos». En septiembre, su tutor le pide repetir el análisis para incorporarlo a un trabajo mayor. Ella abre la misma carpeta, ejecuta el mismo script y obtiene 4,6. No hay mensaje de error. Desde marzo cambió de computador, actualizó Python, volvió a exportar la planilla desde otra aplicación y corrigió «una tontería» en el código que no anotó.

La decisión difícil es qué informar. Puede reportar 4,6 porque es lo que sale hoy, pero entonces el informe de marzo queda sin respaldo. Puede reportar 4,2 porque ya está escrito, pero entonces firma un número que no sabe producir. O puede detener la entrega y averiguar cuál de los cuatro cambios movió el resultado, sin tener registro de ninguno. Ninguna salida es buena, y las tres se habrían evitado con veinte minutos de trabajo en marzo. Esta clase trata de esos veinte minutos: qué se anota, cómo se comprueba y qué puede prometerse después.

> 💡 **Ejemplo breve.** El laboratorio Python usa CSV sintético y un cálculo determinista sin paquetes externos.

## Conceptos clave en detalle

**Entorno de ejecución.** Conjunto de condiciones fuera de tu código que pueden alterar su salida: intérprete, versiones de bibliotecas, sistema operativo, configuración regional, variables de entorno. *Definición operacional:* la lista de datos que entregarías a otra persona para que ejecute sin preguntarte nada. *Contraejemplo:* «uso Python» no describe un entorno; dos personas pueden cumplirlo con versiones que ordenan, redondean o leen archivos de forma distinta.

**Insumo congelado.** Archivo de datos cuya identidad se puede verificar antes de analizarlo. *Definición operacional:* está guardado sin modificaciones y tiene asociada una huella (por ejemplo, SHA-256) anotada en el registro. *Contraejemplo:* una hoja de cálculo compartida en línea «con los datos finales»: el nombre permanece y el contenido puede cambiar mañana.

**Resultado de referencia.** Salida guardada contra la cual se compara una ejecución futura. *Definición operacional:* un archivo o bloque de texto con la salida completa, su fecha y el comando que la generó, más la tolerancia aceptada en valores de punto flotante. *Contraejemplo:* una captura de pantalla de un gráfico: permite reconocer un parecido, no decidir si dos resultados coinciden.

## Desarrollo

### Tres preguntas que suelen confundirse

Conviene separar tres afirmaciones que el habla cotidiana mezcla bajo «se puede reproducir». El uso de los términos varía entre disciplinas, así que define el tuyo cuando escribas.

| Pregunta | Qué se mantiene | Qué cambia | Qué aprendes si coincide |
|---|---|---|---|
| ¿Puedo repetirlo? | Persona, datos, código, máquina | El momento | Que el procedimiento está completo para ti |
| ¿Puede otra persona reproducirlo? | Datos y código | Persona y máquina | Que la documentación basta |
| ¿Se replica el hallazgo? | La pregunta de investigación | Datos nuevos | Algo sobre el fenómeno |

Esta clase cubre las dos primeras filas. Un laboratorio perfectamente reproducible puede contener un error de método y reproducirlo fielmente mil veces: la reproducibilidad computacional es una condición para poder discutir el resultado, no una prueba de que sea correcto.

### Por dónde se escapa la reproducibilidad

El mecanismo típico es una dependencia implícita: algo que influye en la salida y que nadie declaró. Las fugas más habituales son predecibles:

- **Rutas.** El script lee `datos.csv` relativo a la carpeta desde la que se lanza y, desde otra, lee otro archivo con el mismo nombre. El laboratorio de este repositorio lo evita calculando la raíz a partir de la ubicación del propio script con `Path(__file__)`.
- **Codificación y finales de línea.** Un archivo abierto sin indicar `encoding` puede leerse distinto en dos sistemas. Un editor puede convertir `LF` en `CRLF` y cambiar los bytes sin cambiar lo que ves.
- **Azar.** Muestreos, particiones e inicializaciones sin semilla.
- **Pasos manuales.** Una fila borrada «a ojo» en la planilla antes de exportar. Es la fuga más difícil de descubrir porque no deja rastro en el código.

### El manifiesto mínimo

Para un laboratorio de este programa no hacen falta contenedores ni infraestructura. Basta un archivo de texto con siete campos: objetivo en una frase; versión de Python y sistema operativo; dependencias externas (o «ninguna»); huella de cada insumo; comando exacto y carpeta de ejecución; salida de referencia; limitaciones conocidas. Si no puedes llenar uno de los campos, acabas de encontrar el riesgo.

El manifiesto se valida con una prueba simple: copia la carpeta a un directorio nuevo y sigue solo lo escrito. Todo lo que tengas que recordar y no esté anotado se agrega al manifiesto. Ese ensayo encuentra más problemas que releer el documento.

## Ejemplo trabajado paso a paso

Un colega te envía un archivo sintético de tres líneas y te dice que su huella empieza por `a6996467a411`. Tú lo abres, lo ves idéntico y la huella no coincide.

1. **Escribe el contenido esperado.** Las líneas son `id,valor`, `A,12.5` y `B,7.5`, cada una terminada en salto de línea `LF`. En bytes: 9 + 7 + 6 = 22.
2. **Calcula la huella de esa versión** con la biblioteca estándar:

   ```python
   import hashlib
   a = b"id,valor\nA,12.5\nB,7.5\n"
   b = a.replace(b"\n", b"\r\n")
   for x in (a, b):
       print(len(x), hashlib.sha256(x).hexdigest()[:12])
   ```

3. **Lee la salida.** El programa imprime `22 a6996467a411` y `25 35bbf6fc2cfb`.
4. **Diagnostica.** La segunda versión tiene 25 bytes: tres más, uno por cada línea. Es el mismo texto con finales `CRLF`. Si tu archivo pesa 25 bytes, algún programa lo reescribió al guardarlo.
5. **Decide el alcance.** Para un lector de CSV bien escrito, ambos archivos producen las mismas filas, de modo que el resultado numérico no cambia. Pero el insumo ya no es el congelado, y no debes declararlo idéntico.
6. **Corrige y registra.** Recupera el original, verifica `a6996467a411` y anota en el manifiesto: «insumo de 22 bytes, finales LF; abrir sin volver a guardar».

La lección es el orden de trabajo: primero identidad del insumo, después resultado. Si hubieras empezado comparando resultados, habrían coincidido y la alteración habría pasado inadvertida hasta el día en que sí importara.

## Qué sostiene la evidencia y qué no

Está bien fundamentado, como argumento metodológico y como práctica extendida en ciencia computacional, que publicar datos, código y descripción del procedimiento permite a terceros inspeccionar y rehacer análisis que de otro modo solo podrían creerse. Peng (2011) formula la reproducibilidad como un estándar intermedio entre no compartir nada y replicar el estudio completo, y Sandve et al. (2013) proponen reglas concretas que coinciden en gran medida con el manifiesto de esta clase.

No se sigue de ahí que un trabajo reproducible sea válido, que sus datos midan lo que dicen medir ni que el hallazgo vaya a replicarse con otra muestra. Tampoco hay una lista universal de controles suficientes: un análisis con hardware especializado, servicios en línea o modelos de lenguaje remotos tiene fuentes de variación que este laboratorio local no cubre. Y hay límites legítimos: datos personales o con licencia restrictiva pueden impedir compartir el insumo; en ese caso se documenta el procedimiento de acceso y se ofrece un sustituto sintético, rotulado como tal.

## Ejercicios graduados

**Básico.** Un compañero documenta su laboratorio así: «Ejecutar el análisis con los datos de la carpeta. Requiere Python». Escribe cinco preguntas que tendrías que hacerle antes de poder ejecutarlo.

<details><summary>Solución</summary>

Por ejemplo: (1) ¿qué comando exacto y desde qué carpeta?; (2) ¿qué versión de Python?; (3) ¿qué paquetes externos, con qué versiones?; (4) ¿qué archivo de la carpeta es el insumo y cuál es su huella?; (5) ¿qué salida debo obtener para saber que funcionó? Son válidas otras, siempre que su respuesta pueda cambiar el resultado o impedir la ejecución. «¿De qué trata el análisis?» es útil, pero no bloquea la reproducción.

</details>

**Intermedio.** Un script lista los archivos de `entradas/` con `os.listdir`, los concatena y calcula la huella del resultado. En tu máquina la huella es estable; en la de otra persona es distinta, aunque los archivos son idénticos uno a uno. Propón una hipótesis, una prueba y una corrección.

<details><summary>Solución</summary>

Hipótesis: `os.listdir` no garantiza un orden, de modo que la concatenación puede ser distinta. Prueba: imprimir la lista en ambas máquinas y comparar; o invertirla a propósito en la tuya y ver si la huella cambia. Corrección: usar `sorted(os.listdir(...))` y declarar el criterio de orden en el manifiesto. Si tras ordenar persiste la diferencia, las hipótesis siguientes son finales de línea, codificación y archivos ocultos incluidos en el listado.

</details>

**Avanzado.** Tienes un análisis que consulta un servicio web de tipos de cambio y luego calcula un promedio de costos. Diseña una versión reproducible y explica qué afirmación dejas de poder hacer.

<details><summary>Solución</summary>

Separa adquisición y análisis. Un primer paso consulta el servicio y guarda la respuesta cruda con fecha, parámetros y huella, respetando sus condiciones de uso. Un segundo paso, el reproducible, lee solo ese archivo. El manifiesto declara que el primer paso no es repetible de forma exacta. Ganas poder rehacer el promedio; dejas de poder afirmar que el resultado describe los tipos de cambio actuales: describe la instantánea de la fecha registrada. Una solución que vuelve a consultar el servicio «para estar al día» es otro análisis, no una reproducción.

</details>

## Errores frecuentes

1. **Documentar al final.** Para entonces ya olvidaste los pasos manuales, que son justamente los que faltan en el código.
2. **Confundir «corre sin errores» con «reproduce».** Un script puede terminar bien y producir otro número. Sin resultado de referencia no hay comparación.
3. **Editar los datos crudos para arreglar un problema.** Destruye la posibilidad de saber qué se cambió. La limpieza va en código y escribe un archivo nuevo.
4. **Probar solo en la carpeta de trabajo.** Ahí existen archivos intermedios y configuraciones que ocultan dependencias. La prueba válida parte de una copia limpia.
5. **Aceptar el manifiesto que redacta una IA sin ejecutarlo.** Un asistente puede escribir un comando verosímil que nunca corrió. El manifiesto es evidencia solo después de seguirlo tú.

## Prueba de autonomía
Reconstruye el cálculo manual de una fila.

## Producto evaluable
Archivo de entorno, registros y resultado.

## Verificación
- ¿El producto cumple el objetivo «preparar un laboratorio verificable»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Entorno declarado | Menciona solo el lenguaje | Versión, sistema, dependencias y carpeta | Probado en un segundo entorno, con diferencias explicadas |
| Identidad del insumo | Nombre de archivo | Huella anotada y verificada | Comprobación automática antes de analizar |
| Comando y salida | Pasos narrados de memoria | Comando copiable y salida de referencia | Tolerancias definidas antes de comparar |
| Prueba de copia limpia | No realizada | Realizada por el autor | Realizada por otra persona usando solo el manifiesto |
| Limitaciones | Ausentes | Una limitación concreta | Distingue qué es reproducible y qué solo está documentado |

## Fuentes de apoyo

- Peng, R. D. (2011). *Reproducible research in computational science*. Science. [https://doi.org/10.1126/science.1213847](https://doi.org/10.1126/science.1213847) — Sostiene la idea de reproducibilidad como estándar intermedio; lee el texto completo, es breve.
- Sandve, G. K., Nekrutenko, A., Taylor, J. y Hovig, E. (2013). *Ten simple rules for reproducible computational research*. PLoS Computational Biology. [https://doi.org/10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285) — Contrasta sus diez reglas con tu manifiesto mínimo.

## Para seguir

- [B07C02 — Estadística descriptiva e incertidumbre](B07C02-estadistica-descriptiva-e-incertidumbre.md): qué decir de los números que ahora sabes regenerar.
- [B11C02 — Replicación y artefactos abiertos](../11-publicacion-cientifica/B11C02-replicacion-y-artefactos-abiertos.md): el paso de reproducir a compartir y replicar.
- [B27C01 — Protocolo, datos y análisis reproducible](../27-laboratorio-autonomo-de-produccion-cientifica/B27C01-protocolo-datos-y-analisis-reproducible.md): la misma disciplina aplicada a una producción científica completa.
- [Solución orientativa de esta clase](../../solutions/B07C01.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B06C05 · Cómo leer un artículo científico](../06-motor-de-conocimiento/B06C05-como-leer-un-articulo-cientifico.md) | [Bloque 07](README.md) · [Índice](../INDEX.md) | [B07C02 · Estadística descriptiva e incertidumbre →](B07C02-estadistica-descriptiva-e-incertidumbre.md) |
<!-- /nav -->
