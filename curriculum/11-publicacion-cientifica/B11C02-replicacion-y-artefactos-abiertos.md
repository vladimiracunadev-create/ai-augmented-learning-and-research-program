<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11C01 · Escritura científica](B11C01-escritura-cientifica.md) | [Bloque 11](README.md) · [Índice](../INDEX.md) | [B11C03 · Revisión por pares y respuesta →](B11C03-revision-por-pares-y-respuesta.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B11C02 — Replicación y artefactos abiertos

Bloque: Publicación científica · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Preparar una publicación reproducible.

## Concepto y glosario
Reproducir cálculos con mismos insumos difiere de replicar un hallazgo con datos nuevos.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Publicaste hace ocho meses un análisis de calificaciones de un curso, con el código en un repositorio público. Hoy una docente de otra ciudad te escribe: ejecutó tu script y obtiene un promedio de 5,1 donde tu artículo dice 5,3. Pregunta, con cortesía, cuál de los dos números está mal.

Revisas. El repositorio descarga los datos desde una hoja compartida que alguien corrigió en marzo. Una dependencia cambió de versión mayor. Y recuerdas haber eliminado a mano tres filas duplicadas antes de ejecutar, algo que no quedó escrito en ninguna parte.

La decisión difícil tiene dos capas. La inmediata: qué le respondes y qué corriges públicamente, sabiendo que no puedes reconstruir con certeza tu propio resultado. La de fondo: qué debería haber contenido el paquete para que esta conversación durara cinco minutos, dado que parte de los datos describe a estudiantes reales y no puede publicarse sin más. Abrir todo no es una opción; no abrir nada deja el resultado sostenido por tu palabra.

> 💡 **Ejemplo breve.** Publicar código sin versión de datos impide reconstruir resultados aunque el repositorio sea público.

![Cadena de reproducción desde los datos de origen hasta las cifras del texto, con el control de cada eslabón](../../assets/diagramas/clases/B11C02.svg)

## Conceptos clave en detalle

**Reproducción computacional.** Definición: obtener los mismos resultados con los mismos datos y el mismo análisis. Definición operacional: otra persona, con el paquete y sin hablar contigo, regenera las tablas dentro de una tolerancia declarada. Contraejemplo: que el script termine sin errores no es reproducir, si nadie comparó la salida con el artículo. El uso de «reproducir» y «replicar» varía entre comunidades; define tus términos.

**Replicación.** Definición: poner a prueba el hallazgo con datos nuevos obtenidos para ese fin. Definición operacional: otra muestra, protocolo suficientemente fiel y un criterio previo de qué contaría como resultado compatible. Contraejemplo: volver a ejecutar tu código sobre tu archivo no replica nada, aunque lo haga un tercero.

**Procedencia.** Definición: historia documentada de cómo un archivo llegó a ser lo que es. Definición operacional: desde el dato de origen hasta cada tabla hay una cadena de pasos ejecutables o registrados. Contraejemplo: un `datos_final_v3.csv` editado a mano.

**Huella de integridad.** Definición: resumen criptográfico del contenido de un archivo, como SHA-256. Definición operacional: se publica junto al paquete y quien lo recibe la recalcula. Contraejemplo: una huella coincidente prueba que el archivo es el mismo, no que sea correcto.

**Entorno declarado.** Definición: versiones de lenguaje, bibliotecas y parámetros de las que depende el resultado. Definición operacional: existe un archivo de bloqueo o equivalente y la semilla de todo proceso aleatorio. Contraejemplo: «requiere Python» en el README.

**Acceso graduado.** Definición: distintos niveles de apertura según derechos y riesgos. Definición operacional: se indica qué es público, qué se entrega bajo solicitud, qué es sintético y qué no puede compartirse, con la razón. Contraejemplo: publicar un archivo con nombres borrados y asumir que ya es anónimo.

## Desarrollo

### Dónde se rompe la cadena

Conviene pensar el resultado como el extremo de una cadena y preguntar por cada eslabón qué podría cambiar sin que te enteres.

```mermaid
flowchart LR
    A[Datos de origen<br/>huella] --> B[Limpieza<br/>script, no manos]
    B --> C[Análisis<br/>semilla y versiones]
    C --> D[Tablas y figuras<br/>generadas]
    D --> E[Cifras del texto<br/>cotejadas]
```

En el caso de apertura fallaron tres eslabones: el origen era mutable, la limpieza fue manual y el entorno no estaba fijado. Sandve y colaboradores formulan reglas que apuntan a esos mismos lugares: registrar cómo se produjo cada resultado, evitar pasos manuales y archivar versiones exactas.

### El paquete mínimo

Un paquete que un tercero puede usar contiene: un README que diga qué se reproduce, en cuánto tiempo y con qué orden; los datos autorizados o un sustituto sintético rotulado; un diccionario de variables; un comando único que genere las tablas; el archivo de versiones; las huellas; una licencia; y los resultados esperados para comparar. Peng propone pensar la reproducibilidad como un espectro, desde solo la publicación hasta código y datos enlazados y ejecutables, lo que ayuda a decidir qué nivel es alcanzable.

### Igual no siempre significa idéntico

Algunos cálculos varían en los últimos decimales entre máquinas, y algunos modelos varían más. Por eso la tolerancia se declara antes: coincidencia exacta para conteos, diferencia máxima para estimaciones en coma flotante, intervalo entre semillas para procesos estocásticos. Cuando el análisis llama a un modelo de IA remoto, el proveedor puede cambiarlo o retirarlo: se archivan entradas, salidas, identificador del modelo y fecha, y se declara que esa etapa es verificable pero quizá no reejecutable.

### Abrir sin exponer

Los principios FAIR piden que los datos sean localizables, accesibles, interoperables y reutilizables. Accesible no equivale a público: unos datos pueden tener metadatos abiertos y acceso controlado. Con información de estudiantes, quitar nombres rara vez basta, porque combinaciones de curso, edad y nota pueden identificar. Las obligaciones concretas dependen de la legislación, el consentimiento y la institución; compruébalas antes de publicar.

### La prueba del tercero

El autor es el peor evaluador de su propio paquete, porque completa de memoria lo que falta. La prueba es entregarlo a otra persona, no responder preguntas durante una hora y registrar dónde se detiene. Cada detención es un defecto del paquete, no de la persona.

## Ejemplo trabajado paso a paso

Archivos **sintéticos**. El código usa solo la biblioteca estándar.

1. **Dos versiones que parecen iguales.** Se diferencian en que un valor está escrito `5.5` en una y `5.50` en la otra.
2. **Código.**

```python
import hashlib

def huella(datos: bytes) -> str:
    return hashlib.sha256(datos).hexdigest()[:12]

v1 = b"id,nota\n1,6.5\n2,4.0\n3,5.5\n"
v2 = b"id,nota\n1,6.5\n2,4.0\n3,5.50\n"
for nombre, d in [("v1", v1), ("v2", v2)]:
    notas = [float(l.split(",")[1]) for l in d.decode().splitlines()[1:]]
    print(nombre, huella(d), round(sum(notas) / len(notas), 3))
```

3. **Salida.** `v1 852b94a714f5 5.333` y `v2 0f982b07577b 5.333`.
4. **Lectura.** Las huellas difieren y el promedio coincide. La huella detecta que el archivo cambió; no dice si el cambio importa.
5. **Segunda comprobación.** Por eso el paquete incluye además el resultado esperado: promedio 5,333 con tolerancia 0,001.
6. **Matriz de decisión.** Huella igual y resultado igual: reproducido. Huella distinta y resultado igual: investigar y documentar el cambio. Huella igual y resultado distinto: sospechar del código o del entorno. Ambos distintos: empezar por los datos.
7. **Respuesta a la docente.** «No podemos reconstruir con certeza la versión de datos usada. Publicamos una versión fijada con huella, un script que incluye la eliminación de duplicados y la cifra que produce. Añadimos una corrección fechada al artículo si difiere de la publicada».

## Qué sostiene la evidencia y qué no

**Sostiene** que la ausencia de código, datos, versiones o pasos dificulta o impide rehacer análisis computacionales; es el problema que motivan las propuestas de Peng y de Sandve y colaboradores.

**Sostiene por definición técnica** que una huella criptográfica permite comprobar la identidad de un archivo con altísima fiabilidad.

**No sostiene** que un resultado reproducible sea correcto. Un error en una fórmula se reproduce perfectamente.

**No sostiene** que una replicación fallida demuestre por sí sola que el hallazgo original era falso. Pueden influir diferencias de población, de implementación o el azar; la conclusión depende del diseño de ambos estudios.

## Laboratorio guiado
Prepara README, datos autorizados, pasos, tests y hashes; pide a otra persona ejecutar.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Explica qué resultado no puede replicarse y por qué.

## Producto evaluable
Paquete reproducible y bitácora.

## Verificación
- ¿El producto cumple el objetivo «preparar una publicación reproducible»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica como reproducción, replicación o ninguna: (a) una revisora ejecuta tu notebook con tus datos y obtiene tus tablas; (b) otro equipo aplica tu cuestionario a 300 personas nuevas; (c) un colega lee tu código y dice que parece correcto.

<details><summary>Solución</summary>

(a) Reproducción computacional. (b) Replicación, en la medida en que el protocolo sea suficientemente fiel y exista un criterio de compatibilidad. (c) Ninguna: es revisión de código, útil pero distinta, porque no produjo resultados que comparar.

</details>

**Ejercicio 2 (intermedio).** Un README dice: «1. Instalar pandas. 2. Poner el Excel en la carpeta. 3. Correr los notebooks. 4. Ajustar los outliers según criterio». Señala cuatro defectos y escribe la corrección de cada uno.

<details><summary>Solución</summary>

Falta la versión: fijarla en un archivo de bloqueo. El Excel no está identificado: indicar origen, nombre y huella. «Los notebooks» no tienen orden: proporcionar un comando que los ejecute en secuencia. «Según criterio» es un paso manual no reproducible: codificar la regla, listar las filas afectadas y reportar el resultado con y sin exclusión. Además convendría incluir la salida esperada.

</details>

**Ejercicio 3 (avanzado).** Quieres publicar un estudio con entrevistas a 12 docentes de colegios pequeños, codificadas con ayuda de un modelo de IA comercial. Diseña el acceso graduado: qué publicas, qué restringes, qué sustituyes y qué declaras no reejecutable.

<details><summary>Solución</summary>

Público: protocolo, guía de entrevista, libro de códigos, instrucciones dadas al modelo y conteos agregados que no permitan identificar. Restringido, si el consentimiento y la institución lo permiten: transcripciones seudonimizadas bajo acuerdo. Sustituido: dos transcripciones inventadas y rotuladas para que se pueda probar el flujo. No reejecutable con garantía: la codificación asistida; se archivan modelo, fecha y salidas, y se informa el acuerdo con codificación humana en una submuestra. Con 12 personas de colegios pequeños, incluso citas breves pueden identificar, de modo que se revisan una a una.

</details>

## Errores frecuentes

1. **Creer que público es reproducible.** Un repositorio visible puede no tener datos, orden ni versiones.
2. **Dejar un paso manual «trivial».** Es el que se olvida primero, porque pareció no merecer registro.
3. **Enlazar datos mutables.** Una URL viva puede cambiar de contenido. Se archiva una versión con huella.
4. **Confundir seudonimizar con anonimizar.** Si existe una clave o una combinación que permite volver a la persona, el riesgo persiste.
5. **Probar el paquete solo en tu máquina.** Ahí están los archivos y configuraciones que olvidaste incluir. Prueba en un entorno limpio y con otra persona.
6. **Omitir la licencia.** Sin permiso explícito, quien encuentra el material puede no saber si tiene derecho a reutilizarlo.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Datos | Enlace vivo o ausentes | Versión fijada con huella | Diccionario y acceso graduado justificado |
| Ejecución | Pasos manuales | Un comando y versiones fijadas | Probado en entorno limpio |
| Comparación | «Debería funcionar» | Salidas esperadas | Tolerancias declaradas por tipo de resultado |
| Prueba externa | Solo el autor | Otra persona lo ejecutó | Bitácora de detenciones y correcciones aplicadas |
| Límites | No se mencionan | Se indica qué no se reproduce | Se distingue no compartible, no reejecutable y no replicado |

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Fuentes de apoyo

- Peng, R. D. (2011). *Reproducible Research in Computational Science*. Science. [DOI](https://doi.org/10.1126/science.1213847) — Sostiene la idea de la reproducibilidad como espectro; lee el artículo completo, es breve.
- Sandve, G. K., Nekrutenko, A., Taylor, J. y Hovig, E. (2013). *Ten Simple Rules for Reproducible Computational Research*. PLoS Computational Biology. [DOI](https://doi.org/10.1371/journal.pcbi.1003285) — Base de la lista de eslabones que se rompen; lee las reglas sobre pasos manuales y versiones.
- Wilkinson, M. D. et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. [DOI](https://doi.org/10.1038/sdata.2016.18) — Sostiene la distinción entre accesible y público; lee la formulación de los principios.

## Para seguir

- [B11C01 — Escritura científica](B11C01-escritura-cientifica.md): dónde se declara en el texto lo que el paquete permite comprobar.
- [B11C05 — Resultados nulos y negativos](B11C05-resultados-nulos-y-negativos.md): qué informar cuando la replicación no encuentra el efecto.
- [B10C01 — Proyecto integrador tipo magíster](../10-trayectorias-avanzadas/B10C01-proyecto-integrador-tipo-magister.md): un producto al que aplicar este empaquetado.
- [Solución orientativa de esta clase](../../solutions/B11C02.md). Ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 6 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B11C01 · Escritura científica](B11C01-escritura-cientifica.md) | [Bloque 11](README.md) · [Índice](../INDEX.md) | [B11C03 · Revisión por pares y respuesta →](B11C03-revision-por-pares-y-respuesta.md) |
<!-- /nav -->
