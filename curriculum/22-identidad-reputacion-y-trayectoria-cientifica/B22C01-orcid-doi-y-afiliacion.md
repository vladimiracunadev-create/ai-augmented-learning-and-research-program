<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B21C05 · Revistas y webs científicas: dónde leer y dónde publicar](../21-ecosistema-mundial-de-publicacion-cientifica/B21C05-revistas-y-webs-cientificas.md) | [Bloque 22](README.md) · [Índice](../INDEX.md) | [B22C02 · Portafolio, contribuciones y trayectoria →](B22C02-portafolio-contribuciones-y-trayectoria.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B22C01 — ORCID, DOI y afiliación

Bloque: Identidad, reputación y trayectoria científica. Dedicación orientativa: 4 horas (ampliable según diagnóstico, revisión y práctica).

## Resultado de aprendizaje

Construir identidad científica sin afirmar credenciales falsas. Antes de empezar, explica con tus palabras qué sabes del tema y anota una pregunta pendiente.

## Conceptos y definiciones

ORCID identifica a una persona; DOI identifica un objeto; afiliación identifica una relación institucional real. Un enlace no verifica identidad o calidad por sí solo.

En lenguaje cotidiano, identifica qué problema resuelve cada concepto. En lenguaje técnico, distingue sus condiciones y un contraejemplo. Escribe una definición propia al terminar: no memorizarlas sin entender sus diferencias.

## Ejemplo razonado

Un investigador independiente puede declarar esa condición, enlazar ORCID y GitHub, y depositar datos bajo licencia compatible.

Analiza el ejemplo: ¿qué está probado, qué se supone y qué queda pendiente? Identifica un límite que impida generalizar. Cuando se usen cifras hipotéticas, no las presentes como resultados observados.

![Tres identificadores distintos para persona, objeto y organización y el cálculo del dígito de control de ORCID](../../assets/diagramas/clases/B22C01.svg)

## Caso de apertura

Camilo trabaja en una empresa de logística y por las noches investiga errores de calibración en modelos de predicción de demanda (caso ficticio). En el formulario de envío de un taller, el campo «Institución» es obligatorio. Fue ayudante en una universidad hace seis años y conserva el correo de egresado; su empresa no sabe de este trabajo; los datos que usa son públicos. Un asistente de IA le sugiere: «pon la universidad, da más credibilidad».

Las tres opciones a la vista tienen consecuencias distintas: la universidad no participó, la empresa podría tener derechos o políticas que no ha revisado y dejar el campo vacío no es posible. Camilo necesita decidir qué declara sobre sí mismo, cómo se identifica sin depender de ninguna institución y qué identificadores pone en un trabajo que todavía no tiene ninguno.

## Conceptos clave en detalle

**1. ORCID iD.** Identificador persistente para personas que contribuyen a la investigación, controlado por cada titular. *Definición operacional:* 16 caracteres en cuatro grupos, con dígito de control, que resuelven a un registro. *Contraejemplo:* un nombre de usuario en una red académica comercial.

**2. DOI.** Identificador persistente de un objeto. *Definición operacional:* cadena con prefijo `10.` que resuelve, a través de doi.org, a la página del objeto registrada por el responsable. *Contraejemplo:* un número reservado en un borrador de depósito y aún no publicado no debe citarse como resoluble.

**3. Afiliación.** Relación real con una organización, pertinente para el trabajo. *Definición operacional:* puedes indicar el tipo de vínculo, sus fechas y qué participación tuvo la organización. *Contraejemplo:* haber estudiado allí hace años no convierte un trabajo actual en trabajo de esa institución.

**4. Aserción y fuente de la aserción.** Lo que se afirma y quién lo afirma. *Definición operacional:* para cada dato del perfil puedes decir si lo escribió la persona o lo añadió una organización. *Contraejemplo:* leer «empleo: Universidad X» en un perfil autodeclarado como si X lo hubiera confirmado.

**5. Metadatos de autoría.** Conjunto de campos que acompañan al objeto: nombres, identificadores, afiliaciones, financiamiento, conflictos, licencia, versión. *Definición operacional:* coinciden entre manuscrito, depósito y perfil. *Contraejemplo:* tres grafías del nombre y dos fechas distintas para la misma versión.

## Desarrollo

### Tres preguntas, tres sistemas

«¿Quién eres?», «¿qué es esto?» y «¿con quién estás vinculado?» se responden con infraestructuras diferentes: ORCID para personas (Haak et al., 2012), DOI para objetos y, para organizaciones, registros como ROR (Lammey, 2020). Separarlas evita inferencias inválidas: que una persona tenga iD no dice nada sobre su afiliación, y que un objeto tenga DOI no dice nada sobre su autor más allá de lo declarado.

### El dígito de control

El último carácter de un ORCID iD se calcula con el algoritmo ISO 7064 MOD 11-2 y puede ser `X`. Sirve para detectar errores de tipeo:

```python
def digito(base15):
    t = 0
    for c in base15:
        t = (t + int(c)) * 2
    r = (12 - t % 11) % 11
    return "X" if r == 10 else str(r)

print(digito("000000021825009"))  # 7 -> 0000-0002-1825-0097
print(digito("000000021694233"))  # X -> 0000-0002-1694-233X
```

Un dígito correcto solo dice que la cadena está bien formada. No dice que exista el registro, que pertenezca a esa persona ni que sus obras sean suyas.

### Cómo declarar cuando no hay institución

| Situación | Redacción posible | Qué comprobar antes |
|---|---|---|
| Trabajo por cuenta propia | «Investigador independiente, [ciudad, país]» | Que el canal lo admita |
| Empleado, trabajo ajeno al empleo | Independiente, con declaración de empleo si hay posible conflicto | Contrato y política de la empresa |
| Estudiante, trabajo del programa | Programa e institución reales | Autorización y dirección |
| Colaboración puntual | Afiliación propia y agradecimiento a quien ayudó | Consentimiento para ser nombrado |
| Vínculo pasado relevante | Afiliación de la época, con «dirección actual» aparte | Norma editorial sobre cambios de afiliación |

Las redacciones son orientativas; manda la política del canal. Si un canal exige una afiliación que no tienes, la información útil es esa: quizá no es tu canal, o quizá existe una vía alternativa que puedes preguntar por escrito.

### Límites: identidad no es reputación

Un perfil completo facilita que te encuentren y que no te confundan. No sustituye la lectura del trabajo. También tiene costos: publicar ubicación, correo o historial laboral expone a la persona, y los cambios de nombre merecen un tratamiento que no obligue a revelar su motivo. Decide qué campos son públicos y revisa esa decisión cada cierto tiempo.

## Ejemplo trabajado paso a paso

Construimos la ficha de Camilo. Todos los datos son **ficticios** y ningún identificador se inventa.

1. **Nombre de publicación.** Fija una grafía: «Camilo A. Rojas Vera». Registra variantes usadas antes.
2. **Vínculos reales.** Empleo en logística, sin relación declarada con el trabajo; egreso universitario, sin participación.
3. **Revisión de condiciones.** Lee su contrato: hay una cláusula sobre invenciones relacionadas con el negocio. La predicción de demanda lo es. Antes de enviar consulta por escrito.
4. **Afiliación declarada.** Autorizado, escribe «Investigador independiente» y añade: «El autor trabaja en una empresa de logística, que no financió ni revisó este trabajo ni aportó datos».
5. **Identificador personal.** `ORCID: [pendiente]` hasta crear su registro. No copia uno de ejemplo.
6. **Identificadores de objetos.** `DOI manuscrito: [pendiente]`, `DOI código: [pendiente]`, repositorio con URL real y etiqueta `v0.2.0`.
7. **Prueba de consistencia.** Compara 8 campos (nombre, título, afiliación, fecha, versión, licencia, financiamiento, conflicto) entre manuscrito, README y formulario: 6 coinciden; fecha y licencia difieren. Consistencia inicial 6/8 = 75 %. Corrige ambos antes de enviar.
8. **Plan de actualización.** Cuando se asigne un DOI, lo resuelve, comprueba que abre el objeto correcto y lo añade a los tres lugares.

## Qué sostiene la evidencia y qué no

**Se sostiene:** que existen infraestructuras públicas diseñadas para desambiguar personas, objetos y organizaciones, y que los nombres por sí solos son ambiguos.

**Se sostiene con condiciones:** que usar identificadores mejora la atribución. Mejora cuando editoriales, depósitos y personas los registran correctamente; la cobertura es desigual.

**No se sostiene:** que un ORCID iD, un DOI o una afiliación prestigiosa acrediten competencia, veracidad o calidad.

**Queda abierto:** cómo verificar identidad frente a perfiles y manuscritos fabricados a escala sin crear una barrera mayor para quienes investigan fuera de instituciones reconocidas.

## Ejercicio guiado

Diseña página de portafolio con sección de publicaciones, código, datos, contribuciones, estado y revisión externa. Usa placeholders para identificadores aún inexistentes.

## Laboratorio aplicado

Crea propuesta de metadatos con título, autores reales, afiliación, palabras clave, licencia, fecha, versión y estado.

Registra insumos, acciones, fecha, versión, resultados, fuentes, costo o tiempo cuando corresponda, y la contribución humana. Si no cuentas con datos reales permitidos, trabaja de manera explícita con un caso sintético.

## Autonomía y transferencia

Sin IA, responde: ¿Debe inventarse afiliación para acceder a un servidor?

Crea un ejemplo diferente al de esta clase y explica qué criterio aplicas. Consulta la solución solo después del intento: [solución y autocorrección](../../solutions/B22C01.md).

## Producto de evaluación

Ficha de identidad y perfil.

Evalúa de 0 a 4: comprensión conceptual, calidad de evidencia, aplicación, razonamiento crítico y autonomía. 0 = falta evidencia; 1 = reconoce con ayuda; 2 = aplica en caso conocido; 3 = transfiere con justificación; 4 = defiende, corrige y reproduce. Pide revisión humana independiente si el producto se usará para sostener un aporte científico. El resultado no constituye acreditación oficial.

## Ejercicios graduados

**Ejercicio 1 (básico).** Indica qué identificador corresponde: (a) la versión 2.1 de un dataset; (b) la persona que lo depositó; (c) la universidad que financió la recolección.

<details><summary>Solución</summary>

(a) Un DOI de esa versión, si el depósito lo asigna; conviene distinguirlo del DOI que agrupa todas las versiones cuando el servicio ofrece ambos. (b) Su ORCID iD. (c) Un identificador de organización, como un ROR ID, además de la mención en el campo de financiamiento.

</details>

**Ejercicio 2 (intermedio).** Calcula a mano o con la función de la clase el dígito de control de la base `000000021825008`. ¿Qué demuestra y qué no el resultado?

<details><summary>Solución</summary>

El dígito es 9: se recorre la base sumando cada cifra al acumulado y duplicando, se toma el resto módulo 11 y se calcula (12 − resto) mod 11. Demuestra únicamente qué carácter haría bien formada esa cadena. No demuestra que exista un registro con ese iD ni a quién pertenecería. Cambia un dígito de la base y observa cómo cambia el control: esa es su función.

</details>

**Ejercicio 3 (avanzado).** Te piden auditar el perfil público de un supuesto autor antes de invitarlo a revisar manuscritos: tiene ORCID iD, afiliación a una universidad conocida y 40 obras. Diseña la verificación sin recolectar datos personales innecesarios.

<details><summary>Solución</summary>

(1) Resolver el iD y mirar quién añadió el empleo y las obras. (2) Muestrear cinco obras, resolver sus DOI y comprobar que el nombre y, si figura, el iD aparecen en la publicación. (3) Contactar por una dirección obtenida desde la página institucional o desde un artículo, no desde el perfil. (4) Comprobar ajuste temático leyendo una obra. (5) Registrar solo resultado, fecha y fuentes. No hace falta buscar domicilio, redes personales ni documentos de identidad: la pregunta es si puede revisar estos manuscritos.

</details>

## Errores frecuentes

- **Añadir una afiliación por prestigio.** Atribuye a la institución una participación que no tuvo.
- **Escribir un DOI antes de que resuelva.** Produce referencias rotas que se propagan.
- **Tratar lo autodeclarado como verificado.** Mira siempre la fuente de cada aserción.
- **Olvidar al empleador.** Contratos y políticas pueden condicionar la publicación; se revisa antes, no después.
- **Mantener metadatos divergentes.** Cada copia distinta genera un registro distinto en los agregadores.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Afiliación | Decorativa o ambigua | Veraz y pertinente | Declara conflictos y participación institucional |
| Identificadores | Inventados o confundidos | Cada uno para su objeto | Comprobados con fecha |
| Metadatos | Incompletos | Campos completos | Consistentes entre tres lugares |
| Portafolio | Lista de logros | Separa estados de revisión | Indica fuente de cada aserción |
| Privacidad | No considerada | Campos públicos decididos | Plan de revisión y minimización |

## Fuentes de apoyo

- Haak et al. (2012). *ORCID: a system to uniquely identify researchers*. Learned Publishing. [doi:10.1087/20120404](https://doi.org/10.1087/20120404) — Problema de desambiguación y diseño de ORCID.
- Lammey (2020). *Solutions for identification problems: a look at the Research Organization Registry*. Science Editing. [doi:10.6087/kcse.192](https://doi.org/10.6087/kcse.192) — Identificadores de organizaciones; sostiene la parte de afiliación.
- DOI Foundation. *What is a DOI?*. [Página oficial](https://www.doi.org/the-identifier/what-is-a-doi/) — Qué identifica y cómo resuelve un DOI.
- ORCID. *What is an ORCID iD and how do I use it?*. [Página oficial](https://support.orcid.org/hc/en-us/articles/360006897334-What-is-an-ORCID-iD-and-how-do-I-use-it) — Qué es el identificador y cómo se usa.
- Zenodo. *Reserve a DOI*. [Página oficial](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/) — Cómo se obtiene un DOI para datos, código o documentos antes de publicar el depósito.

## Para seguir

- [B22C02 — Portafolio, contribuciones y trayectoria](B22C02-portafolio-contribuciones-y-trayectoria.md): qué poner detrás de la identidad.
- [B19C01 — Carrera sin afiliación universitaria](../19-investigacion-cientifica-independiente/B19C01-carrera-sin-afiliacion-universitaria.md): el contexto de investigar por cuenta propia.
- [B21C03 — Archivos, buscadores e infraestructura](../21-ecosistema-mundial-de-publicacion-cientifica/B21C03-archivos-buscadores-e-infraestructura.md): los servicios donde viven estos identificadores.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B21C05 · Revistas y webs científicas: dónde leer y dónde publicar](../21-ecosistema-mundial-de-publicacion-cientifica/B21C05-revistas-y-webs-cientificas.md) | [Bloque 22](README.md) · [Índice](../INDEX.md) | [B22C02 · Portafolio, contribuciones y trayectoria →](B22C02-portafolio-contribuciones-y-trayectoria.md) |
<!-- /nav -->
