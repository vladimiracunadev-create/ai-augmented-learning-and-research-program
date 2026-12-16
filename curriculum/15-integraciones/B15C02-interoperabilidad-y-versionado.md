<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B15C01 · Auditoría curricular no destructiva](B15C01-auditoria-curricular-no-destructiva.md) | [Bloque 15](README.md) · [Índice](../INDEX.md) | [B15C03 · Integración de agentes y laboratorios →](B15C03-integracion-de-agentes-y-laboratorios.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B15C02 — Interoperabilidad y versionado

Bloque: Integraciones · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Compartir evidencia con identificadores estables.

## Concepto y glosario
Un contrato de datos fija campos y semántica; el versionado permite evolución compatible.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Un equipo exporta cada noche las evidencias de aprendizaje de su curso a un panel que usan los tutores. Cada registro tiene un campo `score` de 0 a 100. Alguien, ordenando el código, decide que es más limpio expresarlo de 0 a 1. Cambia una línea, las pruebas pasan y el archivo sigue siendo JSON válido con los mismos campos.

A la mañana siguiente, el panel marca a los 60 estudiantes «en riesgo»: su regla era alertar bajo 50. Tres tutores escribieron a familias antes de que alguien notara el problema.

Nadie borró nada y ningún programa se cayó. Esa es la clase de ruptura difícil: la que conserva la forma y cambia el significado. La decisión que este caso obliga a tomar es qué promete exactamente un productor de datos, cómo se enteran sus consumidores de que la promesa cambió y qué prueba habría detenido ese cambio el día anterior. El caso es ficticio.

> 💡 **Ejemplo breve.** Un ID de lección no debe cambiar al renombrar el archivo; una nueva competencia necesita un nuevo identificador.

![Cambios compatibles e incompatibles en un contrato de datos de evidencias](../../assets/diagramas/clases/B15C02.svg)

## Conceptos clave en detalle

**Contrato de datos.** Conjunto de compromisos sobre un intercambio: campos, tipos, unidades, valores permitidos y significado. *Definición operacional:* puede escribirse como documento más pruebas que fallan si se incumple. *Contraejemplo:* «el archivo que sale hoy» es un ejemplo de salida; no dice qué puede cambiar mañana.

**Identificador estable.** Valor que designa siempre al mismo objeto, con independencia de nombre visible o ubicación. *Definición operacional:* tras renombrar o mover el objeto, una referencia antigua sigue resolviendo a él, y el valor no se reutiliza. *Contraejemplo:* usar la posición en una lista como ID.

**Compatibilidad hacia atrás.** Propiedad de un cambio por la cual los consumidores existentes siguen funcionando correctamente sin modificarse. *Definición operacional:* se comprueba ejecutando al consumidor antiguo, o sus pruebas de contrato, contra la salida nueva. *Contraejemplo:* el cambio de escala del caso: el consumidor «funciona» y da resultados falsos.

**Cambio semántico.** Modificación del significado de un campo sin modificación visible de su estructura. *Definición operacional:* dos valores idénticos en forma requieren interpretaciones distintas antes y después. *Contraejemplo:* corregir una errata en la descripción documental sin alterar qué se emite.

**Versión.** Etiqueta que comunica a terceros qué clase de cambio hubo. *Definición operacional:* sigue una regla publicada; en versionado semántico, MAYOR para cambios incompatibles, MENOR para funcionalidad compatible y PARCHE para correcciones compatibles, con la salvedad de que en 0.y.z no se promete estabilidad. *Contraejemplo:* incrementar un número cada viernes.

## Desarrollo

### Qué es seguro cambiar

La pregunta útil es siempre «¿qué supone quien lee esto?». Con un registro de evidencia `{"id", "lesson_id", "score", "date"}`:

| Cambio | ¿Compatible? | Condición o razón |
|---|---|---|
| Agregar campo opcional `reviewer` | Normalmente sí | Los consumidores deben ignorar campos desconocidos |
| Reordenar claves del objeto | Sí | En JSON el orden de miembros no debería portar significado |
| Quitar `date` | No | Alguien puede leerlo |
| `score` de entero a texto `"81"` | No | Cambia el tipo |
| `score` de 0–100 a 0–1 | No | Cambio semántico |
| Nuevo valor en un campo enumerado | Depende | Rompe a quien asumió una lista cerrada |

La primera fila contiene una condición que se olvida: agregar un campo solo es seguro si los lectores toleran lo desconocido. Un validador estricto del lado consumidor puede convertirlo en ruptura.

### Identidad frente a presentación

Este programa usa IDs como `B15C02` en su catálogo, además de títulos y rutas. Los tres cumplen funciones distintas: el ID identifica, el título se muestra, la ruta ubica. Mezclarlos produce el patrón clásico: alguien mejora un título y se rompen los enlaces que se habían construido a partir de él. La regla de la clase original es la correcta: renombrar conserva el ID; una competencia nueva recibe un ID nuevo, aunque ocupe el hueco de otra. Los principios FAIR (Wilkinson et al., 2016) ponen los identificadores persistentes y los metadatos en la base de la reutilización de datos científicos por la misma razón.

### Evolucionar con consumidores vivos

Cuando un cambio incompatible es necesario, se hace en fases. Primero se **expande**: se agrega `score_ratio` junto a `score`. Después se **migra**: cada consumidor pasa al campo nuevo y lo confirma. Por último se **contrae**: se retira el campo antiguo en una versión mayor y con aviso. En ningún momento un mismo nombre significa dos cosas.

```mermaid
sequenceDiagram
    participant P as Productor
    participant C as Consumidor
    P->>C: v1: score (0-100)
    P->>C: v1.1: score (0-100) + score_ratio (0-1)
    C-->>P: migrado a score_ratio
    P->>C: v2: solo score_ratio
```

## Ejemplo trabajado paso a paso

Escribiremos una prueba de contrato que habría detenido el caso de apertura. Datos **sintéticos**.

1. **Enuncia las promesas.** `score` existe, es un entero entre 0 y 100, y una evidencia conocida como buena vale 81.
2. **Identifica por qué no basta el rango.** 0,81 está entre 0 y 100. Una comprobación de rango sobre decimales lo dejaría pasar.
3. **Elige un testigo.** Un registro fijo cuyo valor correcto se conoce. El testigo ancla la escala.
4. **Escribe la prueba** con biblioteca estándar:

```python
import json

def violaciones(texto):
    fallas = []
    for r in json.loads(texto):
        s = r.get("score")
        if type(s) is not int or not 0 <= s <= 100:
            fallas.append(f"{r.get('id')}: score inválido {s!r}")
        if r.get("id") == "testigo" and s != 81:
            fallas.append(f"testigo: se esperaba 81 y llegó {s!r}")
    return fallas

antes = '[{"id": "testigo", "score": 81}]'
ampliado = '[{"id": "testigo", "score": 81, "reviewer": "r1"}]'
roto = '[{"id": "testigo", "score": 0.81}]'
for nombre, caso in [("antes", antes), ("ampliado", ampliado), ("roto", roto)]:
    print(nombre, violaciones(caso))
```

5. **Ejecútala.** `antes` y `ampliado` devuelven lista vacía; `roto` devuelve dos violaciones: tipo y testigo.
6. **Lee el segundo resultado.** El campo nuevo `reviewer` pasó: la prueba protege lo prometido sin congelar lo demás.
7. **Ubica la prueba.** Corre en el productor antes de publicar. Correrla solo en el consumidor avisa cuando el dato malo ya salió.
8. **Escribe el manifiesto.** Junto a los datos: versión del contrato, fecha, descripción y unidad de cada campo, y cómo reportar una ruptura.

## Qué sostiene la evidencia y qué no

**Sostiene** que existen convenciones públicas y utilizables para comunicar compatibilidad (Semantic Versioning 2.0.0) y para la sintaxis del intercambio (RFC 8259, que además documenta puntos donde implementaciones de JSON divergen, como nombres duplicados o números grandes).

**No sostiene** que un número de versión pruebe compatibilidad: comunica una intención del autor, que puede equivocarse. Tampoco que un esquema capture el significado; unidades, escalas y definiciones requieren documentación y testigos. Y ninguna prueba de contrato cubre suposiciones de consumidores que nadie conoce.

## Laboratorio guiado
Mapea dos clases mediante el JSON de catálogo y diseña una prueba de compatibilidad.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Explica qué cambio rompería un consumidor del catálogo.

## Producto evaluable
Manifiesto y pruebas.

## Verificación
- ¿El producto cumple el objetivo «compartir evidencia con identificadores estables»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Clasifica como identificador, presentación o ubicación: `B15C02`, «Interoperabilidad y versionado», `curriculum/15-integraciones/B15C02-interoperabilidad-y-versionado.md`. Indica cuál usarías como clave en una tabla de avance.

<details><summary>Solución</summary>

Identificador, presentación y ubicación, en ese orden. La clave de la tabla de avance debe ser `B15C02`: sobrevive a una mejora del título y a una reorganización de carpetas.

</details>

**Ejercicio 2 (intermedio).** Un productor emite `"status"` con valores `"pending"` y `"done"`. Quiere añadir `"expired"`. Un consumidor hace: si es `done` muestra verde, en otro caso muestra «por entregar». ¿Es compatible?

<details><summary>Solución</summary>

Estructuralmente sí y funcionalmente no: las tareas vencidas aparecerán como «por entregar». Conviene avisar antes, documentar si la enumeración es abierta, pedir a los consumidores un caso por defecto explícito («estado desconocido») y añadir una prueba con `expired`. Es un ejemplo de por qué «solo agregué un valor» no cierra la discusión.

</details>

**Ejercicio 3 (avanzado).** Debes cambiar `date`, hoy `"16/12/2026"`, a formato ISO `"2026-12-16"`. Hay tres consumidores. Escribe el plan por fases y el criterio para pasar de una a otra.

<details><summary>Solución</summary>

Fase 1: agregar `date_iso` sin tocar `date`; criterio de salida, prueba que verifica que ambos representan el mismo día en todos los registros. Fase 2: migrar consumidores uno a uno; criterio, confirmación de los tres y sus pruebas en verde. Fase 3: anunciar fecha de retiro y observar que nadie lee `date`; criterio, plazo cumplido sin lecturas conocidas. Fase 4: retirar `date` en versión mayor. Reusar el nombre `date` con el formato nuevo en un solo paso sería el error: `05/06` es ambiguo y algún lector podría interpretarlo sin fallar.

</details>

## Errores frecuentes

1. **Creer que si parsea, es compatible.** Las rupturas semánticas parsean perfectamente.
2. **Reutilizar un ID retirado.** Los datos históricos quedan atribuidos al objeto nuevo.
3. **Probar solo el caso feliz.** Una prueba de contrato que nunca se ha visto fallar puede no estar comprobando nada.
4. **Derivar identificadores de títulos.** Convierte una mejora editorial en una migración.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Manifiesto | Lista de campos | Tipos, unidades y significado | Indica qué puede cambiar sin aviso |
| Identificadores | Ligados a nombre o ruta | Estables | Política de retiro sin reutilización |
| Pruebas | Solo sintaxis | Caso compatible y caso roto | Testigo semántico |
| Evolución | Cambio directo | Versión y aviso | Plan expandir, migrar, contraer |

## Fuentes de apoyo

- Preston-Werner, T. (consultado en 2026). *Semantic Versioning 2.0.0*. semver.org. [Página oficial](https://semver.org/) — Define qué comunica cada componente de la versión, incluido el régimen 0.y.z. Lee los puntos 4 a 8.
- Bray, T. (ed.) (2017). *RFC 8259: The JavaScript Object Notation (JSON) Data Interchange Format*. RFC Editor. [Página oficial](https://www.rfc-editor.org/rfc/rfc8259) — Define la sintaxis de JSON y sus puntos de interoperabilidad. Lee objetos, nombres duplicados y números.
- Wilkinson, M. D. et al. (2016). *The FAIR Guiding Principles for scientific data management and stewardship*. Scientific Data. [DOI 10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18) — Sostiene la importancia de identificadores persistentes y metadatos. Lee la tabla de principios.

## Para seguir

- [B15C01 — Auditoría curricular no destructiva](B15C01-auditoria-curricular-no-destructiva.md): la matriz de mapeo depende de estos identificadores.
- [B15C03 — Integración de agentes y laboratorios](B15C03-integracion-de-agentes-y-laboratorios.md): un adaptador es consumidor y productor de contratos.
- [B13C01 — Métricas de progreso](../13-analitica-de-aprendizaje/B13C01-metricas-de-progreso.md): el diccionario de métricas es la parte semántica de un contrato.
- [Solución orientativa de B15C02](../../solutions/B15C02.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 2 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B15C01 · Auditoría curricular no destructiva](B15C01-auditoria-curricular-no-destructiva.md) | [Bloque 15](README.md) · [Índice](../INDEX.md) | [B15C03 · Integración de agentes y laboratorios →](B15C03-integracion-de-agentes-y-laboratorios.md) |
<!-- /nav -->
