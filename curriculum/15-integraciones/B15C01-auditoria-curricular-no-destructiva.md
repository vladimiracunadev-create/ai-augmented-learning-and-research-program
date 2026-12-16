<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B14C05 · Inyección de instrucciones en flujos de investigación](../14-etica-seguridad-y-gobernanza/B14C05-inyeccion-de-instrucciones.md) | [Bloque 15](README.md) · [Índice](../INDEX.md) | [B15C02 · Interoperabilidad y versionado →](B15C02-interoperabilidad-y-versionado.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B15C01 — Auditoría curricular no destructiva

Bloque: Integraciones · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Conectar programas existentes sin duplicar contenido.

## Concepto y glosario
Un mapeo curricular relaciona módulos y competencias, identificando brechas antes de crear clases nuevas.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Te encargan «agregar metodología de investigación» a una academia de ciencia de datos que ya tiene 48 clases, mantenidas por tres personas durante cuatro años. Con un asistente de IA podrías generar esta tarde doce clases nuevas sobre hipótesis, muestreo, validez y reproducibilidad. Se verían bien.

Antes de hacerlo abres el índice. Hay una clase 17 llamada «Validación cruzada», una 31 llamada «Experimentos A/B» y una 44 sobre notebooks reproducibles. Si creas tus doce clases, un estudiante leerá tres explicaciones distintas de lo mismo, con notación diferente, y los mantenedores heredarán el doble de material. Si, en cambio, das por cubierta la validez porque existe una clase con «validación» en el título, dejarás una brecha grande: validación cruzada y validez de un instrumento son cosas distintas.

La decisión difícil es, competencia por competencia, reutilizar, ampliar o crear, con evidencia que un mantenedor pueda discutir antes de que se toque un solo archivo. El caso es ficticio.

> 💡 **Ejemplo breve.** Un programa de IA ya cubre embeddings; se integra trazabilidad y evaluación avanzada sin duplicar fundamentos.

![Matriz de mapeo de seis competencias con estado cubierta, parcial o ausente](../../assets/diagramas/clases/B15C01.svg)

## Conceptos clave en detalle

**Competencia.** Desempeño observable que se quiere que la persona pueda realizar. *Definición operacional:* se escribe con verbo, objeto y condición, por ejemplo «diseñar una partición de datos que evite fuga temporal en una serie diaria». *Contraejemplo:* «muestreo» es un tema; no permite decidir si algo está cubierto.

**Mapeo curricular.** Matriz que vincula cada competencia con el lugar donde se enseña, se practica y se evalúa. *Definición operacional:* cada celda afirmativa cita archivo y sección. *Contraejemplo:* marcar coincidencias comparando solo títulos o por similitud de embeddings, sin abrir las clases.

**Cobertura.** Grado en que el material existente permite lograr la competencia. *Definición operacional:* cuatro estados: cubierta (se enseña, se practica y se evalúa), parcial (falta alguno), ausente, fuera de alcance. *Contraejemplo:* una clase que explica bien el concepto y nunca pide aplicarlo es cobertura parcial.

**Auditoría no destructiva.** Revisión cuyo producto es un informe y una propuesta, sin modificar el objeto auditado. *Definición operacional:* el estado del repositorio destino antes y después de auditar es idéntico. *Contraejemplo:* «aprovechar» de renumerar clases mientras se revisan.

**Ampliación mínima.** El menor cambio que lleva una cobertura de parcial a cubierta. *Definición operacional:* agrega el componente faltante dentro de la unidad existente y conserva sus identificadores. *Contraejemplo:* reescribir una clase entera para añadirle un ejercicio.

## Desarrollo

### Por qué se mira la evaluación

Biggs (1996) formuló la idea de alineamiento constructivo: objetivo, actividades y evaluación deben apuntar al mismo desempeño. Aplicada a una auditoría, da un método rápido para no engañarse con los títulos. Para cada competencia se buscan tres evidencias: dónde se explica, dónde se practica y dónde se comprueba. La mayoría de los falsos «ya está cubierto» tienen la primera y carecen de la tercera. Harden (2001) describe el mapeo curricular precisamente como herramienta para hacer visibles esos vínculos.

### Árbol de decisión

```mermaid
flowchart TD
    A[Competencia candidata] --> B{¿Corresponde al propósito del destino?}
    B -->|No| C[Fuera de alcance: registrar]
    B -->|Sí| D{¿Se enseña en alguna clase?}
    D -->|No| E{¿Cabe en el objetivo de una clase existente?}
    E -->|Sí| F[Ampliar esa clase]
    E -->|No| G[Proponer clase nueva]
    D -->|Sí| H{¿Se practica y se evalúa?}
    H -->|Sí| I[Reutilizar y enlazar]
    H -->|No| F
```

Obsérvese el orden: «proponer clase nueva» es la última salida. Cada clase nueva tiene un costo permanente de mantenimiento que no aparece el día en que se crea.

### Trabajar sin destruir

El procedimiento operativo está en [integrations/README.md](../../integrations/README.md) y hay un contrato mínimo de ejemplo en `integrations/mapping.example.json`, con IDs ficticios. Cuatro prácticas lo sostienen. Primera, registrar el estado inicial: commit de partida y resultado de las pruebas, para no atribuirse después fallos que ya existían. Segunda, leer las convenciones del destino antes que su contenido: idioma, numeración, licencias, instrucciones para colaboradores. Tercera, separar en dos entregas el informe y los cambios, de modo que el mantenedor pueda aprobar, corregir o rechazar la matriz antes de revisar código o texto. Cuarta, escribir también lo que **no** se hará y por qué; esa sección evita que la siguiente persona repita la discusión.

Una IA es útil para proponer candidatos a coincidencia en un corpus grande. No sirve como evidencia de cobertura: cada celda afirmativa la confirma alguien abriendo el archivo.

## Ejemplo trabajado paso a paso

Seis competencias de este programa contra la academia **ficticia** de 48 clases.

1. **Redacta las competencias.** K1 formular una hipótesis refutable; K2 evitar fuga de información en la partición; K3 dimensionar un experimento A/B; K4 evaluar la validez de un instrumento de encuesta; K5 entregar un análisis reproducible; K6 solicitar revisión ética de un estudio con personas.
2. **Busca las tres evidencias.** Resultado ficticio:

| | Se enseña | Se practica | Se evalúa | Estado | Acción |
|---|---|---|---|---|---|
| K1 | clase 31 §2 | no | no | parcial | ampliar 31 |
| K2 | clase 17 §3 | lab 17 | prueba 17 | cubierta | reutilizar |
| K3 | clase 31 §4 | lab 31 | no | parcial | ampliar 31 |
| K4 | no | no | no | ausente | proponer clase |
| K5 | clase 44 | lab 44 | prueba 44 | cubierta | reutilizar |
| K6 | no | no | no | ausente | ampliar 31 con ruta a revisión |

3. **Cuenta estados.** 2 cubiertas, 2 parciales, 2 ausentes. Cobertura completa: 2/6 = 33,3 %.
4. **Cuenta acciones.** 2 reutilizaciones, 3 ampliaciones (todas en la clase 31) y 1 clase nueva. Frente a la propuesta inicial de 12 clases, se crea 1.
5. **Revisa la concentración.** Tres ampliaciones sobre la clase 31 pueden desbordarla. Se estima su duración: hoy 3 horas, con los cambios 5. Se consulta al mantenedor si prefiere dividirla, sin decidirlo por él.
6. **Busca la celda más débil.** K6 se marcó «ausente» con acción «ampliar». Una ruta a revisión ética es un enlace y un aviso; enseñar ética de investigación sería otra cosa. Se escribe así para no prometer cobertura.
7. **Registra la base.** Commit auditado, fecha, pruebas ejecutadas y su resultado, archivos leídos y archivos no leídos.

## Qué sostiene la evidencia y qué no

**Sostiene** que hacer explícitos los vínculos entre objetivos, actividades y evaluación es una práctica establecida en diseño curricular, con literatura propia sobre mapeo y alineamiento.

**No sostiene** que una matriz completa garantice aprendizaje: dice que existe la oportunidad de aprender y de ser evaluado, no que ocurra. Tampoco que los cuatro estados sean los únicos útiles, ni que dos auditores vayan a clasificar igual; conviene que una segunda persona codifique una muestra y discutir los desacuerdos.

## Laboratorio guiado
Aplica integrations/README.md a un repositorio propio en rama separada y registra clases existentes.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Justifica dos decisiones de reutilización y una de ampliación.

## Producto evaluable
Informe previo y matriz de mapeo.

## Verificación
- ¿El producto cumple el objetivo «conectar programas existentes sin duplicar contenido»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Reescribe como competencias auditables los temas «visualización» y «valores atípicos».

<details><summary>Solución</summary>

Por ejemplo: «elegir y justificar un tipo de gráfico para comparar la distribución de una variable entre tres grupos» y «decidir, con un criterio escrito antes de ver el resultado, si un valor atípico se conserva, se corrige o se excluye, e informarlo». Ambas permiten buscar práctica y evaluación; los temas originales no.

</details>

**Ejercicio 2 (intermedio).** De 20 competencias auditadas, 9 están cubiertas, 6 parciales, 3 ausentes y 2 fuera de alcance. Calcula la cobertura completa sobre las que están en alcance y explica por qué importa el denominador.

<details><summary>Solución</summary>

En alcance hay 18. Cobertura completa: 9/18 = 50 %. Sobre las 20 daría 45 %. Si alguien declara «fuera de alcance» todo lo ausente, el porcentaje subiría a 9/15 = 60 % sin haber enseñado nada nuevo; por eso las exclusiones se listan con su razón y se informan junto al porcentaje.

</details>

**Ejercicio 3 (avanzado).** El repositorio destino es para estudiantes de 14 años. Una competencia de este programa es «preregistrar un análisis». Decide qué propones.

<details><summary>Solución</summary>

Copiar la competencia tal cual no corresponde al nivel; declararla fuera de alcance pierde la idea valiosa. Una adaptación: «escribir antes de medir qué espero que ocurra y qué resultado me haría cambiar de opinión», dentro de un experimento escolar existente (ampliación), evaluada con una tarjeta de predicción y otra de resultado. Se registra que es una versión reducida y que no evidencia la competencia original. Si hay recolección de datos de compañeros, se añade la consulta a la escuela sobre permisos.

</details>

## Errores frecuentes

1. **Comparar títulos.** Produce falsos positivos (mismo nombre, otra cosa) y falsos negativos (misma cosa, otro nombre).
2. **Dar por cubierto lo que solo se explica.** Sin práctica ni evaluación, la cobertura es parcial.
3. **Arreglar mientras se audita.** Mezcla hallazgo y cambio, y quita al mantenedor la posibilidad de decidir.
4. **No registrar el punto de partida.** Después es imposible saber si una prueba rota la rompiste tú.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Competencias | Temas | Verbo, objeto y condición | Adaptadas a la población del destino |
| Evidencia | Títulos | Archivo y sección por celda | Segunda codificación de una muestra |
| Decisiones | Crear por defecto | Árbol aplicado y justificado | Estima costo de mantenimiento |
| No destrucción | Cambios durante la auditoría | Informe separado | Estado inicial reproducible |

## Fuentes de apoyo

- Harden, R. M. (2001). *AMEE Guide No. 21: Curriculum mapping: a tool for transparent and authentic teaching and learning*. Medical Teacher. [DOI 10.1080/01421590120036547](https://doi.org/10.1080/01421590120036547) — Sostiene el mapeo curricular como herramienta y describe sus dimensiones. Lee qué se mapea y con qué vínculos.
- Biggs, J. (1996). *Enhancing teaching through constructive alignment*. Higher Education. [DOI 10.1007/BF00138871](https://doi.org/10.1007/BF00138871) — Sostiene que cobertura exige alinear objetivo, actividad y evaluación. Lee la formulación del alineamiento constructivo.

## Para seguir

- [B15C02 — Interoperabilidad y versionado](B15C02-interoperabilidad-y-versionado.md): cómo conservar identificadores cuando la matriz se vuelve cambios.
- [B15C03 — Integración de agentes y laboratorios](B15C03-integracion-de-agentes-y-laboratorios.md): extender el destino con herramientas sin acoplarlo.
- [B16C03 — Auditoría final y evolución](../16-validacion-del-programa/B16C03-auditoria-final-y-evolucion.md): la misma disciplina aplicada a este programa.
- [Solución orientativa de B15C01](../../solutions/B15C01.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B14C05 · Inyección de instrucciones en flujos de investigación](../14-etica-seguridad-y-gobernanza/B14C05-inyeccion-de-instrucciones.md) | [Bloque 15](README.md) · [Índice](../INDEX.md) | [B15C02 · Interoperabilidad y versionado →](B15C02-interoperabilidad-y-versionado.md) |
<!-- /nav -->
