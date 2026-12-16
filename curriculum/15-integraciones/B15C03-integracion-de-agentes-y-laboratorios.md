<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B15C02 · Interoperabilidad y versionado](B15C02-interoperabilidad-y-versionado.md) | [Bloque 15](README.md) · [Índice](../INDEX.md) | [B16C01 · Piloto y verificación de instrumentos →](../16-validacion-del-programa/B16C01-piloto-y-verificacion-de-instrumentos.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B15C03 — Integración de agentes y laboratorios

Bloque: Integraciones · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Extender herramientas por adaptadores.

## Concepto y glosario
Un adaptador separa lógica de proveedor; un flujo humano puede funcionar aunque no exista modelo conectado.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Construiste un tutor que entrega pistas para ejercicios de estadística llamando directamente a la API de un proveedor. Funciona. La llamada está en la misma función que carga la rúbrica, registra la evidencia del estudiante y calcula si hubo dominio.

Llega el semestre siguiente con tres noticias: la institución exige que ciertos cursos usen un modelo local (por ejemplo, servido con Ollama), el proveedor anunció el retiro de la versión que usabas y una sede rural quiere el mismo ejercicio sin ningún modelo, con una tutora humana leyendo una guía de pistas.

Puedes copiar la función tres veces y editar cada copia, lo que se termina hoy y triplica cada corrección futura. O puedes separar lo que cambia de lo que no, lo que toma una semana. Y en esa separación hay una pregunta incómoda: ¿quién decide que una respuesta del modelo es aceptable para mostrársela a un estudiante? El caso es ficticio.

> 💡 **Ejemplo breve.** Un tutor manual puede convertirse en cliente Ollama sin cambiar la rúbrica ni el registro de evidencia.

![Arquitectura de un adaptador con validación, reintento acotado y modo manual](../../assets/diagramas/clases/B15C03.svg)

## Conceptos clave en detalle

**Adaptador.** Componente que traduce entre la interfaz que necesita tu sistema y la que ofrece un proveedor concreto. *Definición operacional:* cambiar de proveedor obliga a escribir otro adaptador y a no tocar rúbrica ni registro. *Contraejemplo:* una función llamada `adapter` que además calcula la nota.

**Contrato del puerto.** La interfaz propia, expresada en términos del dominio, que todo adaptador debe cumplir. *Definición operacional:* puede escribirse sin mencionar ningún proveedor, por ejemplo «dado un enunciado y un intento, devolver una pista de hasta 400 caracteres o un fallo tipificado». *Contraejemplo:* un contrato que recibe `temperature` y nombres de modelos de un proveedor.

**Doble de prueba.** Implementación simulada del contrato, determinista y sin red. *Definición operacional:* las pruebas del sistema corren con ella en cualquier equipo y puede producir fallos a voluntad. *Contraejemplo:* probar llamando al servicio real y aceptar lo que venga.

**Fallback.** Comportamiento definido cuando el adaptador no puede cumplir. *Definición operacional:* está escrito, se prueba y deja registro de que ocurrió. *Contraejemplo:* capturar la excepción y mostrar una cadena vacía como si fuera la pista.

**Límite de pasos.** Cota dura al número de llamadas o acciones que un flujo puede realizar por solicitud. *Definición operacional:* la impone código determinista fuera del modelo. *Contraejemplo:* pedir en el prompt «no insistas demasiado».

## Desarrollo

### Dónde se corta

Parnas (1972) propuso descomponer sistemas alrededor de las decisiones de diseño que probablemente cambien, ocultando cada una tras una interfaz. Aplicado aquí, la pregunta es qué cambiará en dos años. Proveedor, modelo, formato de la API, latencia y precio: casi seguro. Rúbrica del ejercicio, qué cuenta como evidencia y quién aprueba: deberían cambiar solo por razones pedagógicas. El corte pasa entre ambos grupos.

```mermaid
flowchart LR
    E[Intento del estudiante] --> S[Servicio de tutoría]
    S --> P{{Puerto: pedir_pista}}
    P --> A1[Adaptador nube]
    P --> A2[Adaptador local]
    P --> A3[Guía humana]
    P --> A4[Doble de prueba]
    A1 & A2 --> V[Validación]
    V --> H{¿Requiere aprobación?}
    S --> R[Registro de evidencia]
```

### Los fallos forman parte del contrato

Un servicio externo puede fallar de maneras que piden respuestas distintas. Conviene tipificarlas:

| Fallo | ¿Reintentar? | Qué ve el estudiante | Qué se registra |
|---|---|---|---|
| Salida que no cumple el formato | Una vez, como máximo | La pista si el reintento cumple; si no, la guía fija | Ambos intentos |
| Salida que revela la solución | No automáticamente | Guía fija | Alerta para revisión docente |
| Cuota agotada | No | Modo manual, avisado | Momento y cuota |
| Versión retirada | No | Modo manual | Error de configuración, aviso al responsable |

Reintentar lo que no es transitorio gasta dinero y retrasa a la persona. Y algunas operaciones no deben reintentarse a ciegas aunque fallen por causas transitorias: si la llamada tenía un efecto externo, repetirla puede duplicarlo.

### El camino manual es un adaptador más

La guía humana no es el plan para cuando todo sale mal; es una implementación de primera clase del mismo contrato. Tratarla así tiene tres consecuencias: obliga a escribir un contrato que no presuponga un modelo, da un grupo de comparación para evaluar si el modelo aporta algo y garantiza que la sede sin conexión reciba el mismo ejercicio y la misma rúbrica. El registro de evidencia debe indicar qué adaptador atendió cada solicitud, o después no se podrá analizar nada por modalidad.

## Ejemplo trabajado paso a paso

Adaptador simulado con validación y reintento acotado. Ejecutable con Python estándar.

1. **Fija el contrato:** la pista tiene entre 1 y 400 caracteres y no contiene la respuesta del ejercicio.
2. **Fija la política:** máximo 2 llamadas; si ninguna cumple, guía fija.
3. **Escribe el código:**

```python
GUIA = "Escribe qué te pide el enunciado y qué datos tienes."

def pedir_pista(generar, respuesta, max_pasos=2):
    for paso in range(1, max_pasos + 1):
        pista = generar(paso).strip()
        if 0 < len(pista) <= 400 and respuesta not in pista:
            return {"pista": pista, "pasos": paso, "modo": "modelo"}
    return {"pista": GUIA, "pasos": max_pasos, "modo": "manual"}

def doble(salidas):
    return lambda paso: salidas[paso - 1]

print(pedir_pista(doble(["¿Qué divide a la suma?"]), "7,5"))
print(pedir_pista(doble(["La media es 7,5", "Cuenta cuántos datos hay"]), "7,5"))
print(pedir_pista(doble(["La media es 7,5", "  "]), "7,5"))
```

4. **Ejecuta el primer caso.** Cumple a la primera: 1 paso, modo `modelo`.
5. **Ejecuta el segundo.** La primera salida contiene «7,5» y se rechaza; la segunda cumple: 2 pasos, modo `modelo`.
6. **Ejecuta el tercero.** Una revela y la otra queda vacía: 2 pasos, modo `manual`, con la guía fija.
7. **Lee el límite del validador.** «La media es siete y medio» pasaría, porque la comprobación es literal. El validador reduce una clase de errores; la revisión docente de una muestra sigue haciendo falta.
8. **Estima el costo del reintento.** Si, hipotéticamente, 15 % de las primeras salidas se rechazara, 1.000 solicitudes generarían 1.150 llamadas con este tope. La cota superior, pase lo que pase, es 2.000.

## Qué sostiene la evidencia y qué no

**Sostiene** que ocultar decisiones volátiles tras interfaces estables facilita cambiarlas, una idea con larga trayectoria en ingeniería de software, y que conceder a cada componente solo los permisos necesarios acota el daño de sus fallos.

**No sostiene** que dos modelos tras el mismo contrato sean intercambiables pedagógicamente: cumplir el formato no implica dar pistas igual de buenas, y cada cambio de modelo requiere reevaluar con casos. Tampoco que ejecutar un modelo en local resuelva por sí solo privacidad o seguridad; depende de qué se registra, quién accede al equipo y qué más se conecta.

## Laboratorio guiado
Construye un adaptador simulado con entrada y salida, pruebas, límite de pasos y aprobación humana.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Describe fallo de red, recuperación y resguardo de datos.

## Producto evaluable
Prueba de integración y diseño de fallback.

## Verificación
- ¿El producto cumple el objetivo «extender herramientas por adaptadores»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Decide qué va en el adaptador y qué fuera: clave de API, rúbrica de dominio, traducción del error 429 a «cuota agotada», regla «máximo tres pistas por ejercicio».

<details><summary>Solución</summary>

En el adaptador: el uso de la clave (leída de configuración, nunca escrita en el código) y la traducción del 429. Fuera: la rúbrica y la regla de tres pistas, que son decisiones pedagógicas y deben valer igual con cualquier proveedor o con la guía humana.

</details>

**Ejercicio 2 (intermedio).** Modifica mentalmente `pedir_pista` con `max_pasos=3` y el doble `["", "La media es 7,5", "Ordena los datos"]` con respuesta `"7,5"`. Predice la salida y di cuál sería con `max_pasos=2`.

<details><summary>Solución</summary>

Con 3: la primera está vacía, la segunda revela, la tercera cumple. Resultado: pista «Ordena los datos», 3 pasos, modo `modelo`. Con 2: se agotan los intentos antes de llegar a la válida y devuelve la guía fija, 2 pasos, modo `manual`. El tope es una decisión entre probabilidad de obtener pista y costo y espera máximos.

</details>

**Ejercicio 3 (avanzado).** Diseña las pruebas que exigirías antes de cambiar el adaptador de nube por uno local, separando lo que puede comprobarse automáticamente de lo que requiere juicio humano.

<details><summary>Solución</summary>

Automáticas: cumplimiento del contrato sobre un conjunto fijo de ejercicios, tope de pasos, comportamiento ante fallos inyectados, ausencia de la respuesta literal, registro del adaptador usado, latencia bajo un umbral acordado. Con juicio humano: calidad de las pistas, evaluada por dos docentes con rúbrica y sin saber qué adaptador produjo cada una; errores conceptuales; adecuación del idioma. Criterio de adopción fijado antes, y posibilidad de volver atrás cambiando configuración.

</details>

## Errores frecuentes

1. **Filtrar el proveedor hacia el dominio.** Si la rúbrica menciona un nombre de modelo, no hay adaptador.
2. **Probar solo el camino feliz.** Lo que distingue un diseño de integración es lo que hace cuando el otro lado falla.
3. **Reintentar sin tope.** Un fallo persistente se convierte en gasto y en espera indefinida.
4. **Caer al modo manual en silencio.** Sin registro, el equipo cree estar evaluando un tutor de IA que la mitad de las veces no intervino.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Separación | Proveedor mezclado con rúbrica | Puerto y adaptador | El modo manual cumple el mismo contrato |
| Pruebas | Contra el servicio real | Doble determinista | Fallos inyectados por tipo |
| Límites | En el prompt | Tope de pasos en código | Cota de costo calculada |
| Fallback | Implícito | Definido y probado | Registrado y analizable por modalidad |

## Fuentes de apoyo

- Parnas, D. L. (1972). *On the criteria to be used in decomposing systems into modules*. Communications of the ACM. [DOI 10.1145/361598.361623](https://doi.org/10.1145/361598.361623) — Sostiene el ocultamiento de decisiones cambiantes tras una interfaz. Lee la comparación de las dos descomposiciones.
- Ollama (consultado en 2026). *API Introduction*. Documentación oficial de Ollama. [Página oficial](https://docs.ollama.com/api) — Contrato de un proveedor local concreto, citado en el caso. Lee la introducción y comprueba la versión vigente.
- Saltzer, J. H. y Schroeder, M. D. (1975). *The protection of information in computer systems*. Proceedings of the IEEE. [DOI 10.1109/proc.1975.9939](https://doi.org/10.1109/proc.1975.9939) — Sostiene conceder al adaptador solo los permisos necesarios. Lee mínimo privilegio y valores por defecto seguros.

## Para seguir

- [B15C02 — Interoperabilidad y versionado](B15C02-interoperabilidad-y-versionado.md): cómo versionar el contrato del puerto.
- [B14C05 — Inyección de instrucciones](../14-etica-seguridad-y-gobernanza/B14C05-inyeccion-de-instrucciones.md): qué cambia cuando el adaptador lee contenido externo.
- [B16C01 — Piloto y verificación de instrumentos](../16-validacion-del-programa/B16C01-piloto-y-verificacion-de-instrumentos.md): probar la integración con personas después de probarla con dobles.
- [Solución orientativa de B15C03](../../solutions/B15C03.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 3 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B15C02 · Interoperabilidad y versionado](B15C02-interoperabilidad-y-versionado.md) | [Bloque 15](README.md) · [Índice](../INDEX.md) | [B16C01 · Piloto y verificación de instrumentos →](../16-validacion-del-programa/B16C01-piloto-y-verificacion-de-instrumentos.md) |
<!-- /nav -->
