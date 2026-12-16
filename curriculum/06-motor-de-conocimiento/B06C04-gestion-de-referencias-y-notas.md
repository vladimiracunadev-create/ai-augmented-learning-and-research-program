<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B06C03 · Grafos y gestión de contradicciones](B06C03-grafos-y-gestion-de-contradicciones.md) | [Bloque 06](README.md) · [Índice](../INDEX.md) | [B06C05 · Cómo leer un artículo científico →](B06C05-como-leer-un-articulo-cientifico.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B06C04 — Gestión de referencias y notas

Bloque: Motor de conocimiento · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Mantener trazable el camino de la fuente al manuscrito.

## Concepto y glosario
Gestionar referencias es mantener un registro único de las obras usadas, con sus metadatos y una clave estable. Gestionar notas es conservar qué se leyó en cada obra, dónde y qué se pensó al respecto. La trazabilidad une ambas cosas con las frases del manuscrito.

**En palabras sencillas:** cuando alguien señale una frase de tu texto y pregunte «¿de dónde sale esto?», deberías poder abrir la página exacta en menos de un minuto.

![Camino de registro, nota, síntesis y manuscrito con auditoría inversa y las tres alertas del comprobador de ejemplo](../../assets/diagramas/clases/B06C04.svg)

## Caso de apertura

Una doctoranda recibe los comentarios de revisión de su primer artículo ocho meses después de enviarlo. El revisor 2 escribe: «la página citada no contiene la afirmación del segundo párrafo». Ella abre sus materiales: un documento de notas de 60 páginas, tres carpetas de PDF llamados `final`, `final2` y `descargas`, y una bibliografía escrita a mano.

Encuentra la frase en sus notas, sin comillas. No sabe si la escribió el autor, si es una paráfrasis suya o si se la devolvió un asistente al que pidió resumir el artículo. Las tres posibilidades tienen consecuencias distintas: cita correcta con página errónea, posible plagio por falta de comillas o atribución inventada.

Tiene diez días para responder. Puede reconstruir a mano esa frase y confiar en que sea la única, o dedicar tres de los diez días a montar el sistema que debió tener y auditar con él todo el manuscrito. La clase trata de ese sistema, en su versión más pequeña que funciona.

## Conceptos clave en detalle

**Registro bibliográfico.** Base única con una entrada por obra: autores, título, año, lugar de publicación, DOI o URL. *Definición operacional:* la bibliografía del manuscrito se genera desde él y no se escribe a mano. *Contraejemplo:* copiar referencias de un artículo a otro, con sus errores incluidos.

**Clave de cita.** Identificador corto y estable de una entrada, por ejemplo `rojas2021`. *Definición operacional:* el texto cita por clave y cada clave resuelve a exactamente una entrada. *Contraejemplo:* «(Rojas, el de las pistas)» en un borrador.

**Nota de fuente.** Registro de lo que una obra dice, con localizador. *Definición operacional:* cada nota distingue cita literal entre comillas, paráfrasis y comentario propio. *Contraejemplo:* un párrafo donde las tres cosas están fundidas.

**Nota de síntesis.** Idea propia que conecta varias obras. *Definición operacional:* enlaza a las notas de fuente de las que depende. *Contraejemplo:* una afirmación general sin ninguna nota debajo, que con los meses parece un hecho leído en algún sitio.

**Estado de lectura.** Grado en que la obra fue examinada: no leída, solo resumen, secciones concretas o completa. *Definición operacional:* es un campo de la entrada con fecha. *Contraejemplo:* suponer que todo lo que está en la biblioteca ha sido leído.

**Procedencia de la nota.** Quién o qué produjo el texto de la nota. *Definición operacional:* un campo distingue lectura propia, salida de IA sin comprobar y salida de IA contrastada con el original. *Contraejemplo:* pegar un resumen generado en la ficha del artículo, donde a los seis meses parecerá tu lectura.

## Desarrollo

### El camino mínimo

```mermaid
flowchart LR
    A[Obra localizada] --> B[Entrada con clave y DOI]
    B --> C[Nota de fuente con pagina]
    C --> D[Nota de sintesis]
    D --> E[Frase del manuscrito con clave]
    E --> F[Bibliografia generada]
    E -. auditoria inversa .-> C
```

Hacia adelante es un flujo de escritura; hacia atrás es un procedimiento de auditoría. Un sistema está bien montado cuando la flecha punteada se puede recorrer para cualquier frase.

### Anatomía de una nota de fuente

Basta un archivo de texto por obra, nombrado con la clave:

```text
clave: rojas2021            (ejemplo ficticio)
estado: secciones 3 y 4 leídas, 2026-03-10
p. 14  CITA     "la ventaja desapareció en la prueba diferida"
p. 14  PARAFR   El efecto se observa a la semana y no al mes.
p. 15  CONDIC   Solo estudiantes de primer año.
--     MIO      Podría explicarse por familiaridad con el formato.
--     IA-SIN   Resumen generado. No usar hasta contrastar.
```

Cinco etiquetas resuelven casi todos los incidentes del caso de apertura: se sabe qué puede ir entre comillas, qué hay que atribuir, qué limita la afirmación, qué es propio y qué no puede salir todavía. La etiqueta `CONDIC` merece existir por sí sola, porque las condiciones son lo primero que se pierde al reescribir.

### Herramientas: elegir por lo que puedes sacar

Zotero es un gestor bibliográfico gratuito y ampliamente usado; hay alternativas comerciales y flujos basados solo en archivos `.bib` y Markdown. Funciones, precios y políticas cambian, así que comprueba la documentación vigente. El criterio duradero es otro: ¿puedes exportar todo, incluidas tus notas, en un formato abierto, y seguir trabajando si la herramienta desaparece? Los principios FAIR (Wilkinson et al., 2016) se formularon para datos científicos, y su insistencia en identificadores, metadatos y formatos que permitan reutilizar es un buen criterio también para tu propio archivo.

### No solo artículos

| Objeto | Qué registrar además de autor y título | Por qué |
|---|---|---|
| Artículo | DOI, versión leída | El preprint y la versión final pueden diferir |
| Conjunto de datos | Identificador, versión, fecha de descarga | Los datos se actualizan |
| Software | Versión exacta, identificador o repositorio | Otra versión puede dar otro resultado |
| Página web | URL, fecha de acceso, copia si es lícito | Cambia o desaparece |
| Conversación con IA | Herramienta, modelo, fecha, uso dado | Es parte del método; no es fuente de hechos |

Para software existen principios de citación consensuados (Smith, Katz y Niemeyer, 2016), y para datos, una hoja de ruta dirigida a editoriales (Cousijn et al., 2018). Ambos tratan esos objetos como contribuciones citables por derecho propio.

### Automatizar lo comprobable

Una máquina no puede decidir si la página sostiene tu frase. Sí puede decir, en un segundo, qué claves citas sin entrada, qué entradas no citas y qué obras citadas no has leído. Es el ejemplo trabajado.

## Ejemplo trabajado paso a paso

Manuscrito y registro **ficticios**.

1. **Manuscrito.** Tres frases citan `rojas2021`, `soto2019`, `vega2023` y `lara2020`, con sintaxis `[@clave]`.
2. **Registro.** Hay cuatro entradas con estado: `rojas2021` leída, `soto2019` solo resumen, `lara2020` leída, `mora2018` leída.
3. **Preguntas.** ¿Qué cito sin registro? ¿Qué tengo sin citar? ¿Qué cito sin haber leído?
4. **Código.**

```python
import re
manuscrito = """La práctica ayuda [@rojas2021]. El efecto se atenúa a los
30 días [@soto2019; @vega2023]. Otros discrepan [@lara2020]."""
registro = {"rojas2021": "leída", "soto2019": "solo resumen",
            "lara2020": "leída", "mora2018": "leída"}
citadas = set(re.findall(r"@([\w-]+)", manuscrito))
print("sin registro:", sorted(citadas - registro.keys()))
print("sin citar:   ", sorted(registro.keys() - citadas))
print("sin leer:    ", sorted(k for k in citadas & registro.keys() if registro[k] != "leída"))
```

5. **Salida.** Sin registro: `['vega2023']`. Sin citar: `['mora2018']`. Sin leer: `['soto2019']`.
6. **Actuar.** `vega2023` es la alerta más grave: hay que localizar la obra o retirar la cita y revisar la frase. `soto2019` sostiene una afirmación temporal que exige leer métodos antes de enviar. `mora2018` puede quedarse en la biblioteca; no tiene que aparecer en la bibliografía.
7. **Recorrido inverso.** Para la frase de los 30 días se abre la nota de `soto2019` y se busca una línea `CITA` o `PARAFR` con página. No existe. La frase pasa a estado pendiente.
8. **Cierre.** La comprobación se repite antes de cada envío y el resultado se guarda con fecha.

## Qué sostiene la evidencia y qué no

**Sostiene por consenso de buenas prácticas** que identificadores persistentes, metadatos y versiones explícitas facilitan localizar y reutilizar obras, datos y software (Wilkinson et al., 2016; Smith, Katz y Niemeyer, 2016; Cousijn et al., 2018).

**Sostiene por razonamiento directo** que separar cita literal, paráfrasis y texto propio en el momento de anotar reduce la posibilidad de confundirlos después.

**No sostiene** que un método concreto de notas, ni una herramienta concreta, mejore la calidad de una investigación; esta clase no cita ensayos que lo comparen. Tampoco sostiene que una bibliografía generada automáticamente esté bien: hereda los errores de los metadatos importados.

## Laboratorio guiado
Trabaja con cinco fuentes reales de un tema tuyo.

1. Crea sus entradas y contrasta título, autores y DOI con el registro del DOI o la página editorial.
2. Escribe una nota de fuente por obra con las cinco etiquetas y estado de lectura.
3. Escribe una nota de síntesis que dependa de al menos dos.
4. Redacta un párrafo de 120 palabras citando por clave y ejecuta el comprobador de la clase adaptado a tu registro.
5. Haz la auditoría inversa de dos frases cronometrándola. Si usaste IA para resumir, comprueba que ese texto quedó marcado.

## Autonomía y transferencia
Sin IA: recibes un informe de equipo de 15 páginas, con bibliografía escrita a mano, que debes actualizar y firmar dentro de un mes. Diseña el plan para volverlo trazable: qué haces primero, qué campos mínimos exiges y qué afirmaciones no firmarías mientras tanto.

## Producto evaluable
Paquete trazable: registro exportado en formato abierto, cinco notas de fuente, una de síntesis, un párrafo con claves y el resultado fechado de la comprobación.

## Verificación
- ¿Cada clave del texto resuelve a una entrada?
- ¿Se distingue cita literal de paráfrasis y de texto de IA?
- ¿Las condiciones de cada resultado sobrevivieron a la redacción?
- ¿Otra persona puede ir de una frase a la página en menos de un minuto?

## Ejercicios graduados

**Ejercicio 1 (básico).** Etiqueta cada línea de una ficha: (a) la muestra fue de 48 docentes de primaria, página 6, dicho con tus palabras; (b) «los participantes abandonaron en la tercera semana», página 9, copiado; (c) esto contradice lo que encontré en otra obra.

<details><summary>Solución</summary>

(a) `PARAFR`, p. 6; si «docentes de primaria» limita el resultado, además una línea `CONDIC`. (b) `CITA`, p. 9, con comillas. (c) `MIO`, idealmente con la clave de la otra obra, lo que la convierte en candidata a nota de síntesis.

</details>

**Ejercicio 2 (intermedio).** Tu comprobador informa: 34 claves citadas, 31 con entrada; de esas 31, 22 leídas en las secciones pertinentes, 6 solo en resumen y 3 no leídas. ¿Qué porcentaje de las claves citadas está listo para enviar y en qué orden atiendes el resto?

<details><summary>Solución</summary>

Listas: 22 de 34, un 64,7 %. Pendientes: 12. Orden: primero las 3 sin entrada, porque puede que la obra no exista; después las 3 no leídas; por último las 6 de solo resumen, priorizando las que sostienen cifras o afirmaciones causales. «Leída» sigue sin garantizar que la frase sea fiel: eso lo comprueba la auditoría inversa.

</details>

**Ejercicio 3 (avanzado).** Diseña la política de notas para un grupo de cuatro personas que comparte una biblioteca y usa asistentes de IA. Máximo seis reglas, cada una con la forma de comprobar que se cumple.

<details><summary>Solución</summary>

(1) Ninguna cita sin clave: lo comprueba el script antes de cada entrega. (2) Toda `CITA` lleva página: búsqueda de líneas `CITA` sin `p.`. (3) Texto de IA entra como `IA-SIN` y solo cambia de etiqueta con nombre y fecha de quien contrastó: revisión de cambios. (4) Estado de lectura con fecha: campo obligatorio. (5) Metadatos contrastados con el registro del DOI al dar de alta: muestra aleatoria mensual de diez entradas. (6) Exportación completa en formato abierto cada mes: abrirla en otra máquina. Una regla sin comprobación asociada se elimina o se reformula.

</details>

## Errores frecuentes

- **Anotar sin comillas.** Meses después es imposible saber de quién es la frase, y el riesgo va del error al plagio involuntario.
- **Perder las condiciones.** «En primer año, a la semana» se convierte en «mejora el aprendizaje» en tres reescrituras.
- **Confiar en los metadatos importados.** Los importadores se equivocan en autores, años y tipos de documento; hay que mirar la entrada.
- **Mezclar resúmenes de IA con lecturas propias.** El texto generado adquiere por proximidad una autoridad que no tiene.
- **Elegir herramienta por sus funciones de entrada.** Lo que decide a largo plazo es qué puedes exportar.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Registro | Bibliografía manual | Entradas con clave y DOI o URL | Metadatos contrastados y versiones anotadas |
| Notas | Texto fundido | Cita, paráfrasis y propio separados | Condiciones y procedencia de IA marcadas |
| Trazabilidad | Frase sin camino | Frase → clave → página | Auditoría inversa cronometrada |
| Comprobación | Ninguna | Script o lista ejecutada | Integrada antes de cada envío, con fecha |
| Portabilidad | Encerrado en una app | Exportación abierta | Exportación probada en otro entorno |

## Fuentes de apoyo

- Wilkinson, M. D. et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. [DOI](https://doi.org/10.1038/sdata.2016.18) — Respalda el criterio de identificadores, metadatos y reutilización; lee el recuadro de principios.
- Smith, A. M., Katz, D. S. y Niemeyer, K. E. (2016). *Software citation principles*. PeerJ Computer Science. [DOI](https://doi.org/10.7717/peerj-cs.86) — Respalda registrar versión e identificador del software; lee los principios.
- Cousijn, H. et al. (2018). *A data citation roadmap for scientific publishers*. Scientific Data. [DOI](https://doi.org/10.1038/sdata.2018.259) — Respalda la citación de conjuntos de datos; lee las recomendaciones sobre qué elementos debe llevar la cita.
- Zotero. *Zotero Documentation*. [Página oficial](https://www.zotero.org/support/) — Referencia práctica para el laboratorio si usas esa herramienta; lee lo relativo a colecciones, notas y exportación.

## Para seguir

- Antes: [B06C01 · Búsqueda bibliográfica y fuentes](B06C01-busqueda-bibliografica-y-fuentes.md), [B06C03 · Grafos y gestión de contradicciones](B06C03-grafos-y-gestion-de-contradicciones.md) y [B05C04 · Alucinaciones y citas fabricadas](../05-agentes-e-ia/B05C04-alucinaciones-y-citas-fabricadas.md).
- Después: [B07C01 · Entorno reproducible](../07-laboratorios/B07C01-entorno-reproducible.md), que extiende la trazabilidad a código y datos.
- Solución orientativa: [B06C04](../../solutions/B06C04.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B06C03 · Grafos y gestión de contradicciones](B06C03-grafos-y-gestion-de-contradicciones.md) | [Bloque 06](README.md) · [Índice](../INDEX.md) | [B06C05 · Cómo leer un artículo científico →](B06C05-como-leer-un-articulo-cientifico.md) |
<!-- /nav -->
