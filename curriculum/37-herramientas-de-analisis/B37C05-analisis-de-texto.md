<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C04 · Obtener datos: APIs y web scraping](B37C04-apis-y-web-scraping.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C06 · Mapas y datos espaciales →](B37C06-mapas-y-datos-espaciales.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B37C05 — Análisis de texto

Bloque: Herramientas de análisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Contar palabras y calcular tf-idf, y validar contra lectura humana lo que el conteo dice medir.

## Concepto y glosario
El análisis automático de texto convierte documentos en números para recorrer un volumen que sería caro leer entero; qué significan esos números hay que comprobarlo leyendo. Un **corpus** es el conjunto de textos; un **documento**, la unidad que cuentas (una respuesta, una noticia); una **ficha** o *token*, cada palabra en que lo partes; **palabras vacías**, las que decides no contar («de», «la»).

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Laboratorio guiado
Antes de ejecutar el script, lee las 12 respuestas ficticias y predice cuántas clasificará bien un diccionario de cinco palabras. Ejecútalo y lee cada desacuerdo.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Cuatro etapas del análisis de texto y la tabla de cuatro casillas que compara un diccionario con la lectura humana en 12 respuestas ficticias](../../assets/diagramas/clases/B37C05.svg)

## Caso de apertura

Una tesista de magíster tiene 1.400 respuestas abiertas a «¿Qué te ha costado más de tu tesis?» (encuesta ficticia). Le pide a un asistente de IA palabras clave para detectar problemas con quien dirige, recibe «guía, tutor, tutora, director, directora», cuenta cuántas respuestas contienen alguna y escribe: «El 37% reporta problemas con su profesor guía».

Su comisión le pide leer cien. Encuentra contadas como problema «la guía de la biblioteca no se entiende» y «mi tutor me ayudó mucho», y sin contar «mandé el capítulo en marzo y no recibo comentarios». El script no tenía errores: medía la presencia de cinco palabras. El salto de eso a «reporta problemas» lo dio ella, sin evidencia.

> 💡 **Ejemplo breve.** «Mi tutor me ayudó mucho» y «mi tutor nunca responde» contienen la misma palabra clave. Un conteo las suma; una persona que lee las pone en categorías opuestas.

## Conceptos clave en detalle

**Preprocesamiento.** Lo que le haces al texto antes de contar: minúsculas, tildes, palabras vacías. *Definición operacional:* una lista ordenada de operaciones, en el código y en el capítulo de método. *Contraejemplo:* borrar «no» porque venía en una lista estándar, en un estudio sobre quejas: «no me responde» y «me responde» quedan iguales.

**tf-idf.** Frecuencia del término (*term frequency*) multiplicada por la frecuencia inversa de documento (*inverse document frequency*): sube si la palabra se repite en un texto y baja si está en muchos. *Definición operacional:* la fórmula, o la función y versión que usaste. *Contraejemplo:* leer un valor alto como «tema importante para los participantes»; solo dice que la palabra es frecuente aquí y rara en el resto.

**Método de diccionario.** Clasifica un documento según contenga o no palabras de una lista. *Definición operacional:* lista completa, regla de decisión y fecha en que la congelaste. *Contraejemplo:* agregar palabras hasta que acierte en los mismos textos con los que después informas su acierto.

**Validación contra lectura humana.** Comparar la salida automática con lo que clasifica una persona usando una definición escrita. *Definición operacional:* muestra aleatoria, lectura ciega, tabla de cuatro casillas y desacuerdos leídos. *Contraejemplo:* revisar diez documentos que la máquina marcó y ver que «hacen sentido»; así nunca ves lo que se le escapó.

## Desarrollo

### Primero la pregunta, después la técnica

Las frecuencias dicen de qué palabras está hecho el corpus; tf-idf, qué distingue a unos textos de otros; un diccionario validado, cuántos caen en una categoría que ya definiste. Ninguna dice cómo vive alguien su experiencia: si tienes 25 entrevistas y esa es tu pregunta, empieza por [B32C01 — Codificación de datos cualitativos](../32-investigacion-cualitativa/B32C01-codificacion-de-datos-cualitativos.md). El libro de códigos de esa clase es, además, lo que te permite decir qué es un acierto.

### El preprocesamiento es parte del método

Denny y Spirling (2018) muestran, para técnicas no supervisadas, que las decisiones de preprocesamiento pueden cambiar mucho los resultados, y proponen examinar esa sensibilidad. En español hay trampas propias:

- **La eñe.** La forma habitual de quitar tildes con `unicodedata` quita también la virgulilla: «año» se vuelve «ano». Revisa tu vocabulario después de normalizar.
- **Género y número.** «entrevista» y «entrevistas» son dos fichas; «tutor» y «tutora», también. Un diccionario solo en masculino subcuenta de forma sistemática.
- **Negación e ironía.** «Excelente, tres meses sin respuesta» no es elogio.

### Cómo se calcula el tf-idf

En su versión simple, el peso de la palabra $w$ en el documento $d$ es

$$\text{veces que } w \text{ aparece en } d \times \ln\frac{N}{\text{documentos que contienen } w}$$

donde $N$ es el total de documentos y $\ln$ el logaritmo natural. Con 12 respuestas, una palabra que está en una sola pesa $\ln 12 \approx 2{,}48$ por aparición; una que está en las 12 pesa $\ln 1 = 0$, por mucho que se repita.

Las bibliotecas usan variantes: scikit-learn, por defecto, suaviza el idf, le suma 1 y normaliza. Declara cuál usaste.

### Cómo se valida

Grimmer y Stewart (2013) insisten en que estos métodos no sustituyen la lectura atenta y requieren validación específica para cada problema. El procedimiento mínimo para una categoría de sí o no:

1. Escribe la definición, con casos límite.
2. Saca una muestra **aleatoria**, con semilla registrada.
3. Clasifica **sin ver** la salida de la máquina. Idealmente dos personas, midiendo su acuerdo.
4. Cruza ambas clasificaciones:

| | Máquina: sí | Máquina: no |
|---|---|---|
| **Persona: sí** | Verdadero positivo (VP) | Falso negativo (FN) |
| **Persona: no** | Falso positivo (FP) | Verdadero negativo (VN) |

5. Calcula la **precisión**, VP / (VP + FP): de lo marcado, cuánto era. Y la **exhaustividad**, VP / (VP + FN): de lo que había, cuánto encontró.
6. Añade un coeficiente que descuente el acuerdo esperable por azar, como la kappa de Cohen (Artstein y Poesio, 2008, revisan estos coeficientes y sus supuestos).
7. **Lee los desacuerdos.** Ahí está la causa.

Si ajustas el diccionario después de leer esa muestra, valida de nuevo en otra.

Todo vale igual si clasifica un modelo de lenguaje. Y antes de pegar respuestas de participantes en un servicio externo, comprueba que puedes hacerlo ([B34C02 — Protección de datos personales en Chile](../34-investigar-con-personas-en-chile/B34C02-proteccion-de-datos-personales-en-chile.md)).

## Ejemplo trabajado paso a paso

1. **Definir antes de contar.** Categoría: la respuesta presenta como dificultad algo que hace o deja de hacer quien dirige la tesis. La primera columna de `datos` es la lectura humana con esa definición.
2. **Ejecutar.** Guarda esto como `texto.py`. Solo usa la biblioteca estándar.

   ```python
   import math
   import re
   import unicodedata
   from collections import Counter

   # Respuestas FICTICIAS. 1 = la lectura humana ve un problema con quien dirige
   datos = [
       (1, "Mi profesora guía tarda semanas en contestar"),
       (1, "No tengo reuniones con mi tutor desde abril"),
       (1, "Me cambiaron de profesor guía a mitad de año"),
       (1, "Mandé el capítulo en marzo y no recibo comentarios"),
       (1, "Cada reunión me piden cambiar la pregunta"),
       (1, "Nadie me dice si mi modelo está bien"),
       (0, "El colegio cambió de director y perdí el permiso"),
       (0, "La guía de la biblioteca no se entiende"),
       (0, "Mi tutor me ayudó, lo difícil fue la estadística"),
       (0, "Transcribir entrevistas, cada entrevista toma un día"),
       (0, "El servidor se cae y pierdo los datos"),
       (0, "Trabajar de día y escribir de noche"),
   ]
   VACIAS = set("a cada de el en la los me mi no se si un y".split())


   def fichas(texto):
       t = unicodedata.normalize("NFD", texto.lower())
       t = "".join(c for c in t if unicodedata.category(c) != "Mn")
       return [w for w in re.findall(r"[a-z]+", t) if w not in VACIAS]


   docs = [fichas(r) for _, r in datos]
   N = len(docs)
   en = Counter(w for d in docs for w in set(d))  # en cuántas respuestas está
   print("más frecuentes:", en.most_common(3))

   print("tf-idf de la respuesta 10:")
   tf = Counter(docs[9])
   for w in ("entrevista", "entrevistas", "cada", "dia"):
       peso = tf[w] * math.log(N / en[w]) if tf[w] else "no se contó"
       print(f"  {w:<12}{peso if isinstance(peso, str) else round(peso, 2)}")

   DICCIONARIO = {"guia", "tutor", "tutora", "director", "directora"}
   humano = [h for h, _ in datos]
   maquina = [int(bool(DICCIONARIO & set(d))) for d in docs]
   c = Counter(zip(humano, maquina))
   vp, fp, fn, vn = c[1, 1], c[0, 1], c[1, 0], c[0, 0]
   print(f"persona: {sum(humano)} de {N}   diccionario: {sum(maquina)} de {N}")
   print(f"VP = {vp}  FP = {fp}  FN = {fn}  VN = {vn}")
   print(f"precisión: {vp / (vp + fp):.2f}   exhaustividad: {vp / (vp + fn):.2f}")
   po = (vp + vn) / N
   pe = (sum(humano) * sum(maquina) + (N - sum(humano)) * (N - sum(maquina))) / N**2
   print(f"acuerdo bruto: {po:.2f}   kappa de Cohen: {(po - pe) / (1 - pe):.2f}")
   for (h, r), m in zip(datos, maquina):
       if h != m:
           print(f"{'FP' if m else 'FN'}  {r}")
   ```

3. **Leer la salida.** `uv run --no-project python texto.py` imprimió, al escribir la clase:

   ```text
   más frecuentes: [('guia', 3), ('tutor', 2), ('dia', 2)]
   tf-idf de la respuesta 10:
     entrevista  2.48
     entrevistas 2.48
     cada        no se contó
     dia         1.79
   persona: 6 de 12   diccionario: 6 de 12
   VP = 3  FP = 3  FN = 3  VN = 3
   precisión: 0.50   exhaustividad: 0.50
   acuerdo bruto: 0.50   kappa de Cohen: 0.00
   FN  Mandé el capítulo en marzo y no recibo comentarios
   FN  Cada reunión me piden cambiar la pregunta
   FN  Nadie me dice si mi modelo está bien
   FP  El colegio cambió de director y perdí el permiso
   FP  La guía de la biblioteca no se entiende
   FP  Mi tutor me ayudó, lo difícil fue la estadística
   ```

4. **Frecuencias y tf-idf.** Una de las tres «guia» es la de la biblioteca. «dia» pesa menos que «entrevista» porque está en dos respuestas, y «entrevista» y «entrevistas» se contaron por separado.
5. **El total engaña.** La persona contó 6 y el diccionario contó 6. Si solo compararas porcentajes, dirías que el método es perfecto.
6. **Las casillas no.** De esas 6, coinciden 3: los falsos positivos se cancelaron con los falsos negativos. La kappa es 0, el acuerdo que daría el azar con esas proporciones.
7. **Los desacuerdos explican.** Los falsos positivos son otra acepción (director de colegio, guía de biblioteca) o un elogio. Los falsos negativos describen la conducta sin nombrar a la persona, algo que una lista de palabras difícilmente resuelve.
8. **Redactar.** «Un diccionario de cinco términos no identificó adecuadamente las dificultades con la dirección de tesis (12 respuestas ficticias; precisión 0,50; exhaustividad 0,50; κ = 0,00), pese a reproducir la proporción obtenida por lectura. La categoría se codificó manualmente».

## Qué sostiene la evidencia y qué no

Spärck Jones (1972) propuso ponderar los términos según su frecuencia en la colección y mostró mejoras de recuperación en tres colecciones de prueba. Que se requiere validar cada aplicación lo argumentan Grimmer y Stewart (2013).

No hay un umbral universal de kappa que vuelva válido un método, y la lectura humana también tiene error. El ejemplo no dice nada de los diccionarios en general: se escribió para que fallara.

## Ejercicios graduados

**Básico.** En un corpus ficticio de 1.000 documentos, «tesis» está en los 1.000 y aparece 6 veces en el documento A; «plagio» está en 10 y aparece 2 veces en A. Calcula el tf-idf de ambas en A.

<details><summary>Solución</summary>

«tesis»: 6 × ln(1000/1000) = 0. «plagio»: 2 × ln(1000/10) ≈ 9,21. La palabra tres veces más frecuente no pesa nada, porque no distingue a A de ningún otro documento.

</details>

**Intermedio.** En 200 respuestas ficticias, una persona marcó 40 como «problemas económicos»; la máquina marcó 80; coinciden en 36. Calcula precisión y exhaustividad. ¿Sirve para elegir qué leer a fondo? ¿Y para informar un porcentaje?

<details><summary>Solución</summary>

Precisión: 36/80 = 0,45. Exhaustividad: 36/40 = 0,90. Para elegir qué leer puede servir: recupera 9 de cada 10 casos y te deja leer 80 en vez de 200. Para informar un porcentaje no: daría 40% donde la lectura encontró 20%.

</details>

**Avanzado.** Agrega `"comentarios"`, `"reunion"`, `"reuniones"` y `"nadie"` al diccionario y ejecuta. ¿Puedes informar la nueva exhaustividad como el acierto de tu método?

<details><summary>Solución</summary>

Sube a 1,00 (con precisión 0,67 y kappa 0,50), porque esas palabras se sacaron de leer los falsos negativos. No puedes informarla: elegiste la regla mirando las respuestas con las que la evalúas. «Nadie contestó mi encuesta» sería un falso positivo mañana. Congela la lista y valídala en otra muestra aleatoria.

</details>

## Errores frecuentes

1. **Nombrar la medición con el nombre del constructo.** «Porcentaje que contiene *tutor*» se vuelve «porcentaje con problemas de tutoría» en algún punto entre el script y el resumen.
2. **Validar solo lo que la máquina marcó.** Así estimas la precisión y nunca la exhaustividad.
3. **Comparar totales en vez de casos.** Dos errores opuestos pueden producir el porcentaje correcto.
4. **Presentar una nube de palabras.** No permite comparar magnitudes (ver [B07C05 — Visualización honesta](../07-laboratorios/B07C05-visualizacion-honesta.md)).

## Prueba de autonomía
Una tesis ficticia analiza 3.000 noticias de prensa regional y afirma: «El encuadre de seguridad predomina en la cobertura sobre migración (58% de las noticias), medido con un diccionario de 12 términos que incluye *control*, *frontera* y *policía*». Sin IA, escribe tres formas concretas en que esa cifra podría estar mal, diseña la validación que pedirías y redacta la frase que sí podría escribirse hoy, antes de validar.

## Producto evaluable
Informe de dos páginas sobre un corpus propio o ficticio de al menos 40 documentos: pregunta, preprocesamiento, frecuencias o tf-idf, una categoría validada contra lectura humana ciega y tres desacuerdos comentados. Se entrega con el script.

## Verificación
- ¿El producto cumple el objetivo «contar palabras y calcular tf-idf, y validar contra lectura humana»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Preprocesamiento | No se informa | Operaciones declaradas | Muestra qué cambia al variar una decisión |
| tf-idf | Números sin fórmula | Fórmula o función declarada | Explica qué no autoriza a decir |
| Validación | No leyó documentos | Muestra aleatoria, lectura ciega, cuatro casillas | Dos personas codifican e informa su acuerdo |
| Análisis del error | Solo un porcentaje de acierto | Precisión y exhaustividad | Clasifica los desacuerdos por causa |
| Alcance | Nombra el conteo como el constructo | Ajusta la afirmación a lo validado | Distingue para qué uso sirve el método |

## Fuentes de apoyo

- Grimmer, J. y Stewart, B. M. (2013). *Text as data: the promise and pitfalls of automatic content analysis methods for political texts*. Political Analysis, 21(3). [https://doi.org/10.1093/pan/mps028](https://doi.org/10.1093/pan/mps028) — Mapa de métodos, con la validación en el centro.
- Denny, M. J. y Spirling, A. (2018). *Text preprocessing for unsupervised learning: why it matters, when it misleads, and what to do about it*. Political Analysis, 26(2). [https://doi.org/10.1017/pan.2017.44](https://doi.org/10.1017/pan.2017.44) — Por qué poner a prueba el preprocesamiento.
- Spärck Jones, K. (1972). *A statistical interpretation of term specificity and its application in retrieval*. Journal of Documentation, 28(1). [https://doi.org/10.1108/eb026526](https://doi.org/10.1108/eb026526) — Origen de la ponderación por rareza en la colección.
- Artstein, R. y Poesio, M. (2008). *Inter-coder agreement for computational linguistics*. Computational Linguistics, 34(4). [https://doi.org/10.1162/coli.07-034-R2](https://doi.org/10.1162/coli.07-034-R2) — Qué supone cada coeficiente de acuerdo.
- scikit-learn. *Feature extraction*. Documentación oficial. [https://scikit-learn.org/stable/modules/feature_extraction.html](https://scikit-learn.org/stable/modules/feature_extraction.html) — Cómo calcula tf-idf una biblioteca de uso común.

## Para seguir

- [B32C01 — Codificación de datos cualitativos](../32-investigacion-cualitativa/B32C01-codificacion-de-datos-cualitativos.md): cómo se construye la lectura humana contra la que validas.
- [B37C04 — Obtener datos: APIs y web scraping](B37C04-apis-y-web-scraping.md): de dónde sale un corpus.
- [B37C07 — Informes reproducibles con Quarto](B37C07-informes-reproducibles-con-quarto.md): para que las cifras del informe salgan del script.
- [Solución orientativa de esta clase](../../solutions/B37C05.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C04 · Obtener datos: APIs y web scraping](B37C04-apis-y-web-scraping.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C06 · Mapas y datos espaciales →](B37C06-mapas-y-datos-espaciales.md) |
<!-- /nav -->
