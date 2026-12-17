<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C03 · SQL para investigar](B37C03-sql-para-investigar.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C05 · Análisis de texto →](B37C05-analisis-de-texto.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B37C04 — Obtener datos: APIs y web scraping

Bloque: Herramientas de análisis · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Obtener datos públicos con una API o, si corresponde, con scraping, respetando reglas y límites del sitio y dejando una descarga completa, comprobada y documentada.

## Concepto y glosario
Una **API** es una puerta que un servicio abre para que los programas le pidan datos: envías una dirección con parámetros y recibes una respuesta estructurada. El **web scraping** es extraer datos de páginas hechas para que las lea una persona, localizándolos dentro de su HTML.

Glosario mínimo: **petición** (cada solicitud que envía tu programa), **JSON** (formato de texto con pares de nombre y valor), **términos de uso** (las condiciones de un sitio), **selector** (la expresión que señala un elemento del HTML, como `li.tesis`).

**En palabras sencillas:** explica a alguien ajeno a tu área la diferencia entre pedirle a una biblioteca su catálogo en un archivo y fotografiar los estantes uno por uno.

## Laboratorio guiado
Antes de ejecutar el ejemplo de la API, predice cuántas peticiones hará para traer unos 90 registros de a 40. Ejecútalo dos veces y explica por qué la segunda no toca la red.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

![Secuencia de decisión para obtener datos: descarga oficial, luego API, y solo después scraping permitido; al final, guardar el crudo y comprobar que la descarga cuadra](../../assets/diagramas/clases/B37C04.svg)

## Caso de apertura

Matías, doctorando ficticio en bibliometría, le pide a una IA «un script que baje todos los artículos» que una revista publicó en un año. El script corre y entrega 40 filas. La revista había publicado más del doble: la API respondía por páginas y el script leyó solo la primera. Para arreglarlo, la IA le propone un bucle sin pausas sobre el buscador de la editorial, una ruta que el `robots.txt` del sitio pedía no recorrer.

Son los dos riesgos de esta clase: obtener **menos de lo que crees** y obtenerlo **como no debías**.

> 💡 **Ejemplo breve.** Una API declara `total-results: 93` y te entrega páginas de 40. Si tu tabla tiene 40 filas, te faltan 53 y ningún mensaje de error te lo dirá. Comparar lo descargado con lo declarado es una línea de código.

## Conceptos clave en detalle

**Paginación.** Entrega por tandas, con un número de página o un **cursor** que el servidor te da para pedir la siguiente. *Definición operacional:* iteras hasta completar y compruebas que lo descargado coincide con lo declarado. *Contraejemplo:* tomar la primera respuesta por el universo.

**Límite de frecuencia.** Tope de peticiones que el servicio acepta. *Definición operacional:* lo lees en la documentación, te mantienes por debajo y, ante una respuesta `429` (demasiadas peticiones), te detienes y esperas. *Contraejemplo:* seguir desde otra dirección IP.

**Protocolo de exclusión de robots.** Convención, especificada en el RFC 9309, por la que un sitio publica en `/robots.txt` qué rutas pide que los programas no recorran. *Definición operacional:* lo lees antes de escribir el scraper. *Contraejemplo:* «no lo prohíbe, luego estoy autorizado»; el propio RFC dice que sus reglas no son una forma de autorización de acceso.

**Crudo de una descarga.** La respuesta tal como llegó. *Definición operacional:* la guardas con su fecha y construyes la tabla desde esa copia. *Contraejemplo:* volver a consultar la fuente cada vez que ajustas un gráfico.

## Desarrollo

### El orden de preferencia

Antes de escribir código, baja por esta escalera y detente en el primer peldaño que sirva:

1. **¿Hay un archivo para descargar?** Portales de datos abiertos, repositorios, volcados oficiales.
2. **¿Hay una API?** Lee acceso, límites y términos.
3. **¿Puedes pedir los datos?** Un correo a quien los custodia puede ahorrarte semanas.
4. **¿El scraping está permitido y es proporcionado?** Recién aquí.
5. **Si la respuesta es no**, cambia de fuente o de pregunta. Un inicio de sesión, un CAPTCHA o un bloqueo no se rodean.

### Leer la documentación de una API

Crossref, que registra los DOI de gran parte de las revistas académicas, ofrece una API REST sin registro previo (Hendricks et al., 2020). Su página de acceso, consultada en diciembre de 2026, indica para la modalidad pública 5 peticiones por segundo en búsquedas de un DOI, 1 por segundo en consultas con filtros y una petición a la vez, y pide guardar en caché las respuestas. Hay otra modalidad, *polite*, con límites más altos a cambio de un correo de contacto. El ejemplo usa la pública y no envía ningún dato personal; si decides identificarte, que no sea porque un script generado puso tu correo por ti.

### Términos, derechos y personas

Que algo se vea en un navegador no dice que puedas copiarlo ni reutilizarlo. Krotov, Johnson y Silva (2020) revisan la literatura legal y ética sobre scraping. Cuatro preguntas que no puedes saltarte en una tesis:

- ¿Qué dicen los **términos de uso** sobre acceso automatizado? Guarda una copia con fecha.
- ¿Hay **derechos de autor**? Extraer títulos y años no es lo mismo que acumular textos completos.
- ¿Hay **datos personales**? Perfiles y comentarios lo son aunque estén a la vista: [B34C02](../34-investigar-con-personas-en-chile/B34C02-proteccion-de-datos-personales-en-chile.md) y tu comité de ética ([B34C01](../34-investigar-con-personas-en-chile/B34C01-comites-de-etica.md)) **antes** de recolectar.
- ¿Qué **carga** impones? El repositorio de una universidad pequeña no es un buscador comercial.



### Qué se informa en el método

Fuente, parámetros o selectores, fechas, registros declarados y obtenidos, exclusiones y dónde está el código. Desde el crudo en adelante, la procedencia se lleva como en [B07C04](../07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md).

## Ejemplo trabajado paso a paso

Dos partes: una API real, con lo publicado por *Quantitative Science Studies* en 2020, y un scraping sobre una página ficticia guardada en tu computador, sin tocar ningún sitio ajeno.

### Parte A: la API

1. **Escribir la estrategia.** Artículos de revista con ISSN 2641-3337 y fecha de publicación en 2020, solo DOI y título, de a 40, con cursor, 2 segundos entre peticiones.
2. **Ejecutar.** Guarda esto como `crossref.py`. Solo usa la biblioteca estándar.

   ```python
   import csv
   import json
   import time
   import urllib.parse
   import urllib.request
   from datetime import date
   from pathlib import Path

   BASE = "https://api.crossref.org/works"
   AGENTE = "clase-metodos-investigacion/0.1"  # genérico: sin nombre ni correo
   PARAMETROS = {
       "filter": "issn:2641-3337,type:journal-article,"
                 "from-pub-date:2020-01-01,until-pub-date:2020-12-31",
       "select": "DOI,title",
       "rows": 40,
   }
   MAX_PAGINAS = 8  # tope: un error de programación no debe pedir sin fin
   PAUSA = 2  # segundos; el límite público con filtros es 1 por segundo


   def pedir(parametros):
       url = BASE + "?" + urllib.parse.urlencode(parametros)
       peticion = urllib.request.Request(url, headers={"User-Agent": AGENTE})
       with urllib.request.urlopen(peticion, timeout=30) as respuesta:
           return json.load(respuesta)["message"]


   crudo = Path("crudo")
   crudo.mkdir(exist_ok=True)
   registros, cursor = [], "*"
   for pagina in range(1, MAX_PAGINAS + 1):
       archivo = crudo / f"pagina-{pagina:02}.json"
       if archivo.exists():  # caché: no se vuelve a pedir lo que ya tienes
           mensaje, origen = json.loads(archivo.read_text(encoding="utf-8")), "disco"
       else:
           mensaje, origen = pedir(PARAMETROS | {"cursor": cursor}), "red"
           archivo.write_text(json.dumps(mensaje, ensure_ascii=False), encoding="utf-8")
           time.sleep(PAUSA)
       items = mensaje["items"]
       print(f"página {pagina}: {len(items):2} registros ({origen})")
       if not items:
           break
       registros += items
       total, cursor = mensaje["total-results"], mensaje["next-cursor"]
       if len(registros) >= total:
           break

   dois = {r["DOI"].lower() for r in registros}
   print("fecha de ejecución:", date.today())
   print("declarados por la API:", total)
   print("descargados:", len(registros), "| DOI únicos:", len(dois))
   print("sin título:", sum(1 for r in registros if not r.get("title")))
   assert len(registros) == len(dois) == total, "la descarga no cuadra"

   with open("articulos.csv", "w", newline="", encoding="utf-8") as f:
       escritor = csv.writer(f)
       escritor.writerow(["doi", "titulo"])
       for r in sorted(registros, key=lambda r: r["DOI"].lower()):
           escritor.writerow([r["DOI"].lower(), " ".join(r.get("title") or [""])])
   print("escrito: articulos.csv")
   ```

3. **Leer la salida.** Ejecutado el 16 de diciembre de 2026, imprimió:

   ```text
   página 1: 40 registros (red)
   página 2: 40 registros (red)
   página 3: 13 registros (red)
   fecha de ejecución: 2026-12-16
   declarados por la API: 93
   descargados: 93 | DOI únicos: 93
   sin título: 0
   escrito: articulos.csv
   ```

   Si lo corres tú, el total puede ser otro. Una segunda ejecución dice `(disco)`: no hace ninguna petición.
4. **Interpretar.** Puedes afirmar que Crossref tenía ese día 93 registros con esos filtros. Que sean exactamente «los artículos de la revista en 2020» es otra afirmación, y se coteja contra los índices de sus números.

### Parte B: el scraping, en local

5. **Crear la página y las reglas.** Guarda estos dos archivos, ambos ficticios. Primero `robots-ejemplo.txt`:

   ```text
   User-agent: *
   Disallow: /buscar
   Disallow: /usuarios/
   Crawl-delay: 10
   ```

   Y luego `repositorio.html`:

   ```html
   <!doctype html>
   <html lang="es"><meta charset="utf-8"><title>Repositorio ficticio</title>
   <ul>
     <li class="tesis"><a href="/tesis/101">Deserción en primer año</a>
       <span class="grado">Magíster</span><span class="paginas">142 p.</span></li>
     <li class="tesis"><a href="/tesis/102">Lectura digital en liceos rurales</a>
       <span class="grado">Doctorado</span><span class="paginas">311 p.</span></li>
     <li class="tesis"><a href="/tesis/103">Evaluación formativa</a>
       <span class="grado">Magíster</span></li>
     <li class="tesis destacada"><a href="/tesis/104">Formación de mentores</a>
       <span class="grado">Magíster</span><span class="paginas">98 p.</span></li>
     <li class="aviso"><a href="/ayuda">¿Cómo depositar tu tesis?</a></li>
   </ul>
   </html>
   ```

   `Crawl-delay` es una línea que algunos sitios usan para pedir una pausa; no forma parte de las reglas que especifica el RFC 9309.
6. **Escribir el scraper.** Guárdalo como `raspar.py`. Usa Beautiful Soup, una biblioteca para recorrer HTML, que `uv` obtiene con `--with`.

   ```python
   from pathlib import Path
   from urllib.robotparser import RobotFileParser

   from bs4 import BeautifulSoup

   reglas = RobotFileParser()
   reglas.parse(Path("robots-ejemplo.txt").read_text().splitlines())
   for ruta in ["/tesis/101", "/buscar?q=lectura", "/usuarios/7"]:
       print(f"{ruta:18} permitido: {reglas.can_fetch('*', ruta)}")
   print("pausa pedida:", reglas.crawl_delay("*"), "segundos")

   html = Path("repositorio.html").read_text(encoding="utf-8")
   sopa = BeautifulSoup(html, "html.parser")
   filas = []
   for item in sopa.select("li.tesis"):
       grado = item.select_one(".grado")
       paginas = item.select_one(".paginas")
       filas.append({
           "ruta": item.select_one("a")["href"],
           "grado": grado.get_text(strip=True) if grado else None,
           "paginas": int(paginas.get_text().split()[0]) if paginas else None,
       })

   for fila in filas:
       print(fila)
   print("elementos li:", len(sopa.select("li")), "| tesis:", len(filas))
   print("para revisar a mano:", [f["ruta"] for f in filas if None in f.values()])
   assert len(filas) == 4, "cambió la página o el selector: detenerse"
   ```

7. **Ejecutar.** `uv run --no-project --with beautifulsoup4 python raspar.py` imprimió:

   ```text
   /tesis/101         permitido: True
   /buscar?q=lectura  permitido: False
   /usuarios/7        permitido: False
   pausa pedida: 10 segundos
   {'ruta': '/tesis/101', 'grado': 'Magíster', 'paginas': 142}
   {'ruta': '/tesis/102', 'grado': 'Doctorado', 'paginas': 311}
   {'ruta': '/tesis/103', 'grado': 'Magíster', 'paginas': None}
   {'ruta': '/tesis/104', 'grado': 'Magíster', 'paginas': 98}
   elementos li: 5 | tesis: 4
   para revisar a mano: ['/tesis/103']
   ```

8. **Interpretar.** El selector dejó fuera el aviso y tomó la tesis «destacada». La 103 no informa páginas: queda ausente y en la lista de revisión, no convertida en cero. `urllib.robotparser` solo contesta qué dicen las reglas; obedecerlas le toca a tu programa.

## Qué sostiene la evidencia y qué no

Qué es `robots.txt` está fijado en el RFC 9309 (Koster et al., 2022), y los límites citados son los que publica Crossref a la fecha indicada. Krotov y colaboradores (2020) aportan preguntas legales y éticas; no una regla que decida tu caso bajo la ley chilena.

No se sigue que los datos de una API sean completos o correctos: Crossref contiene lo que sus miembros depositan. Tampoco que lo encontrado en la web represente a una población.

## Ejercicios graduados

**Básico.** Una API responde `{"total": 1234, "items": [...]}` con 100 elementos por página. ¿Cuántas peticiones necesitas para traer todo y cuántos elementos trae la última?

<details><summary>Solución</summary>

Trece: doce páginas de 100 y una última con 34. Al terminar compruebas que tienes 1.234 elementos **y** 1.234 identificadores únicos: con solo la primera condición, una página repetida y otra perdida pasarían inadvertidas.

</details>

**Intermedio.** En `raspar.py`, el sitio cambia la clase `tesis` por `documento`. Predice qué hace el script con y sin la línea del `assert`, y di cuál de los dos comportamientos prefieres.

<details><summary>Solución</summary>

`sopa.select("li.tesis")` devuelve una lista vacía. Sin el `assert`, el script termina sin error, informa `tesis: 0` y una lista de revisión vacía, que parece buena noticia; si escribiera un CSV, sobrescribiría tus datos con un archivo sin filas. Con el `assert`, se detiene con «cambió la página o el selector». Es preferible fallar con ruido que entregar en silencio una tabla falsa.

</details>

**Avanzado.** Quieres estudiar cómo hablan de la prueba de admisión universitaria quienes comentan en un foro público. El foro tiene 40.000 hilos, sus términos prohíben el acceso automatizado y muchos usuarios escriben con su nombre. Un asistente de IA te ofrece un script que rota direcciones IP «para evitar bloqueos». Redacta qué harías.

<details><summary>Solución</summary>

No ejecutar el script: rotar direcciones es eludir un control del sitio y contraviene sus términos. Ir más despacio tampoco lo arregla, porque el problema es el permiso. Alternativas: pedir autorización o un extracto, usar un conjunto de datos ya publicado con licencia compatible o cambiar de método (entrevistas, encuesta con consentimiento). En cualquiera son datos personales: comité de ética, minimización y cuidado con las citas textuales, que se pueden buscar y reidentifican a su autor.

</details>

## Errores frecuentes

1. **Quedarse con la primera página.** Compara lo descargado con lo declarado.
2. **No guardar el crudo ni la fecha.** Después no podrás explicar por qué tu cifra ya no se reproduce.
3. **Pedir sin pausa ni tope.** Puede cargar un servidor ajeno y bloquearte a ti o a tu universidad.
4. **Ejecutar el scraper de una IA sin leerlo.** Revisa a dónde pide, cuántas veces y qué envía sobre ti.

## Prueba de autonomía
Tu tesis necesita la lista de artículos publicados en 2024 por una revista chilena de tu área, con DOI, título y número de autores. Sin IA, escribe el plan de obtención: qué fuente probarías primero y por qué, qué documentos leerías antes de pedir nada, qué parámetros, pausa y tope usarías, qué guardarías, tres comprobaciones con su resultado esperado y qué harías si recibes un `429`.

## Producto evaluable
Un script que obtenga menos de 500 registros de una API pública sin datos personales, con el crudo guardado, la tabla derivada y una nota de media página: fuente, parámetros, fecha, límites, registros declarados y obtenidos y una limitación.

## Verificación
- ¿El producto cumple el objetivo «obtener datos respetando reglas y límites y dejando una descarga completa, comprobada y documentada»?
- ¿Leíste los límites y términos en la fuente misma, con fecha?
- ¿Puedes planificar la obtención desde otra fuente sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Toma diez DOI de `articulos.csv` y compara el título registrado con el de la página de la revista. Luego busca el `robots.txt` del repositorio de tu universidad y traduce sus reglas a frases. Registra fuentes, fechas y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Elección de la vía | Scraping por defecto | Revisa descarga y API antes | Justifica la vía con términos y documentación citados |
| Completitud | No compara con nada | Cuadra descargados con declarados | Coteja además contra una segunda fuente |
| Trato al servicio | Sin pausa ni tope | Pausa, tope y caché | Maneja el `429` deteniéndose y lo documenta |
| Procedencia | Solo la tabla final | Crudo, código y fecha | Otra persona regenera la tabla desde el crudo |
| Ética | Ignora personas y derechos | Identifica datos personales y términos | Obtiene autorización o rediseña cuando corresponde |

## Fuentes de apoyo

- Hendricks, G., Tkaczyk, D., Lin, J. y Feeney, P. (2020). *Crossref: The sustainable source of community-owned scholarly metadata*. Quantitative Science Studies, 1(1). [https://doi.org/10.1162/qss_a_00022](https://doi.org/10.1162/qss_a_00022) — Qué metadatos tiene Crossref y por qué vías se obtienen.
- Crossref. *REST API: access and authentication*. [https://www.crossref.org/documentation/retrieve-metadata/rest-api/access-and-authentication/](https://www.crossref.org/documentation/retrieve-metadata/rest-api/access-and-authentication/) — Modalidades de acceso, límites y buenas prácticas (consultada el 16 de diciembre de 2026).
- Koster, M., Illyes, G., Zeller, H. y Sassman, L. (2022). *Robots Exclusion Protocol* (RFC 9309). [https://doi.org/10.17487/RFC9309](https://doi.org/10.17487/RFC9309) — La especificación de `robots.txt`; breve y legible.
- Krotov, V., Johnson, L. y Silva, L. (2020). *Legality and ethics of web scraping*. Communications of the Association for Information Systems, 47. [https://doi.org/10.17705/1CAIS.04724](https://doi.org/10.17705/1CAIS.04724) — Preguntas legales y éticas antes de recolectar.
- Python Software Foundation. *urllib.robotparser: parser for robots.txt*. [https://docs.python.org/3/library/urllib.robotparser.html](https://docs.python.org/3/library/urllib.robotparser.html) — El módulo usado en la parte B.

## Para seguir

- [B37C03 — SQL para investigar](B37C03-sql-para-investigar.md): cuando los datos descargados son varias tablas.
- [B37C05 — Análisis de texto](B37C05-analisis-de-texto.md): qué hacer con títulos, resúmenes u otros textos obtenidos.
- [B06C01 — Búsqueda bibliográfica y fuentes](../06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md): la búsqueda de literatura sin programar.
- [B14C02 — Privacidad, permisos y seguridad](../14-etica-seguridad-y-gobernanza/B14C02-privacidad-permisos-y-seguridad.md): el marco general de cuidado.
- [Solución orientativa de esta clase](../../solutions/B37C04.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 7 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B37C03 · SQL para investigar](B37C03-sql-para-investigar.md) | [Bloque 37](README.md) · [Índice](../INDEX.md) | [B37C05 · Análisis de texto →](B37C05-analisis-de-texto.md) |
<!-- /nav -->
