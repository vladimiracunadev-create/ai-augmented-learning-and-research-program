<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B14C02 · Privacidad, permisos y seguridad](B14C02-privacidad-permisos-y-seguridad.md) | [Bloque 14](README.md) · [Índice](../INDEX.md) | [B14C04 · Investigación con participantes →](B14C04-investigacion-con-participantes.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B14C03 — Inclusión, acceso y costos

Bloque: Ética, seguridad y gobernanza · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Adaptar el programa a condiciones diversas.

## Concepto y glosario
Accesibilidad elimina obstáculos de uso; equidad requiere reconocer distintos recursos y necesidades.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Una biblioteca municipal quiere ofrecer este programa a 40 personas durante un semestre. La primera propuesta asume notebook propio, conexión estable y una suscripción a un asistente de IA. En la reunión de inscripción aparecen: un señor que usa lector de pantalla, seis personas que solo tienen teléfono con datos prepago, dos madres que pueden estudiar de diez a once de la noche y una persona sorda cuya primera lengua es la lengua de señas.

El presupuesto es fijo. Se puede gastar en suscripciones para todos, y entonces no queda para préstamo de equipos ni para horas de tutoría. Se puede diseñar una ruta mínima sin IA, y entonces alguien dirá que se les está dando una versión de segunda. O se puede preguntar a cada persona qué necesita, con el riesgo de prometer adaptaciones que después no se sostienen.

La decisión difícil es qué se garantiza a todos, qué se adapta a pedido y qué se declara honestamente como no disponible todavía. Las personas y cifras de esta clase son ficticias.

> 💡 **Ejemplo breve.** Una ruta local con Python evita dependencias pagadas, pero necesita alternativa para quien no programa.

![Desglose del costo ficticio por estudiante en tres modalidades de acceso](../../assets/diagramas/clases/B14C03.svg)

## Conceptos clave en detalle

**Barrera.** Condición del material, la herramienta o la organización que impide o encarece participar a alguien que podría lograr el objetivo. *Definición operacional:* puedes describir quién, en qué paso y por qué se detiene. *Contraejemplo:* la dificultad propia de aprender a formular una hipótesis no es una barrera: es el contenido.

**Accesibilidad.** Propiedad de poder percibir, operar y comprender el material por vías distintas. *Definición operacional:* se comprueba contra criterios verificables, como los de WCAG 2.2 para contenido web, y con personas usuarias reales. *Contraejemplo:* un PDF escaneado «disponible para todos» es ilegible para un lector de pantalla.

**Equidad.** Distribución de apoyos atendiendo a diferencias en recursos y necesidades. *Definición operacional:* se mide mirando resultados y abandono por situación de partida, además de la oferta. *Contraejemplo:* dar a todos la misma suscripción trata igual y no ayuda a quien no tiene conexión.

**Equivalencia de evidencia.** Condición por la cual dos modalidades permiten demostrar la misma competencia. *Definición operacional:* se evalúan con la misma rúbrica y el mismo nivel de exigencia en lo que es objetivo de aprendizaje. *Contraejemplo:* permitir que quien no programa «comente» un análisis que otros deben ejecutar, si ejecutar era la competencia.

**Costo total de participación.** Todo lo que cuesta completar la ruta, incluido lo que paga la persona. *Definición operacional:* suma dinero directo, equipos, conectividad y horas, por persona que termina. *Contraejemplo:* «es gratis porque el repositorio es abierto» omite datos móviles, equipo y tiempo.

## Desarrollo

### Encontrar barreras recorriendo la tarea

Las barreras se descubren mejor siguiendo una tarea concreta de principio a fin que leyendo una lista abstracta. Toma una clase y recórrela así: ¿cómo llega la persona al material?, ¿puede leerlo?, ¿puede hacer el ejercicio?, ¿puede entregar?, ¿puede recibir la corrección? Repite el recorrido con restricciones distintas: sin ratón, sin sonido, sin conexión, en pantalla de seis pulgadas, en bloques de 20 minutos. Cada detención es una fila del plan de adaptación.

### Qué cambia y qué se conserva

El criterio central es separar la competencia del vehículo. Si el objetivo es estimar una media y explicar su límite, Python es vehículo y puede reemplazarse por lápiz y calculadora con diez datos. Si el objetivo es escribir un script reproducible, Python es parte del objetivo.

| Elemento | ¿Se puede sustituir? | Alternativa | Límite de la alternativa |
|---|---|---|---|
| Video explicativo | Sí | Texto con la misma información, subtítulos | El texto no sustituye por sí solo a lengua de señas |
| Gráfico SVG | Sí | Descripción textual y tabla de datos | Describir bien cuesta trabajo y puede sesgar la lectura |
| Laboratorio en Python | Depende del objetivo | Versión manual con pocos datos | No evidencia competencia de programación |
| Tutor de IA en la nube | Sí | Pares, tutoría humana, modelo local, guía de preguntas | Cambia tiempos de respuesta o exige equipo |
| Sesión sincrónica | Sí | Entrega asincrónica con retroalimentación escrita | Se pierde conversación |

### Presupuestar por persona que termina

El costo por persona inscrita favorece modalidades baratas que expulsan a la gente. Conviene calcular dos cifras: costo por inscrita y costo por persona que completa. Los precios de servicios de IA, equipos y conectividad cambian y dependen del país: el presupuesto debe llevar fecha, fuente del precio y un escenario en que suba.

```mermaid
flowchart TD
    A[Objetivo de la clase] --> B{¿El vehículo es parte del objetivo?}
    B -->|No| C[Ofrecer vehículo alternativo, misma rúbrica]
    B -->|Sí| D[Dar apoyo para usar ese vehículo]
    D --> E{¿Sigue habiendo barrera?}
    E -->|Sí| F[Declarar la limitación y buscar ruta externa]
    E -->|No| G[Comprobar con personas usuarias]
    C --> G
```

## Ejemplo trabajado paso a paso

Presupuesto **ficticio**, en unidades monetarias (u), para 40 personas. No son precios reales.

1. **Modalidad A, suscripción para todos.** 40 personas × 5 meses × 20 u = 4.000 u.
2. **Modalidad B, ruta offline.** Cuadernillos impresos a 15 u por persona (600 u) y 60 horas de tutoría a 25 u (1.500 u). Total: 2.100 u.
3. **Modalidad C, mixta.** Cuadernillos para todos (600 u), 40 horas de tutoría (1.000 u), 8 equipos en préstamo amortizados a 100 u el semestre (800 u) y 10 bolsas de datos móviles a 60 u (600 u). Total: 3.000 u.
4. **Costo por inscrita.** A: 100 u. B: 52,5 u. C: 75 u.
5. **Supón terminación.** En un escenario hipotético terminan 20 con A, 28 con B y 34 con C.
6. **Costo por persona que termina.** A: 4.000/20 = 200 u. B: 2.100/28 = 75 u. C: 3.000/34 ≈ 88,2 u.
7. **Sensibilidad.** Si en C terminan 28 en vez de 34, su costo sube a 3.000/28 ≈ 107,1 u. Las tasas de terminación son supuestos y deben rotularse como tales; son también lo primero que un piloto debería medir.
8. **Decide y declara.** Se elige C. El plan anota qué no cubre: no hay interpretación en lengua de señas presupuestada, se gestionará con la oficina municipal correspondiente y, hasta que exista, se informa a la persona antes de que se inscriba.

## Qué sostiene la evidencia y qué no

**Sostiene** que existen criterios técnicos verificables para muchas barreras del contenido digital (WCAG 2.2) y marcos de diseño que proponen ofrecer múltiples vías de acceso y expresión (CAST). Ambos son puntos de partida utilizables hoy.

**No sostiene** que cumplir una lista de criterios garantice que una persona concreta pueda estudiar: eso se comprueba con ella. Tampoco permite afirmar, sin medición propia, que una modalidad adaptada produzca el mismo aprendizaje que la original, ni que la modalidad más barata por inscrito sea la más barata por resultado.

## Laboratorio guiado
Diseña modalidad textual, offline, con ejercicios manuales y opciones de asistencia; mide costo estimado.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Explica dos decisiones de accesibilidad y sus límites.

## Producto evaluable
Plan de adaptación y presupuesto.

## Verificación
- ¿El producto cumple el objetivo «adaptar el programa a condiciones diversas»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Una clase pide: «mira el gráfico y di qué grupo mejoró más», con una imagen de tres líneas diferenciadas solo por color. Identifica dos barreras y propón arreglos.

<details><summary>Solución</summary>

Primera: quien no distingue esos colores no puede seguir las líneas; se arregla con etiquetas directas y trazos distintos. Segunda: quien usa lector de pantalla no recibe nada; se arregla con texto alternativo y una tabla con los valores. La descripción debe dar los datos sin dar la respuesta («el grupo B mejoró más»), o el ejercicio desaparece.

</details>

**Ejercicio 2 (intermedio).** Dos ofertas ficticias para 25 personas: X cuesta 1.500 u y terminan 10; Y cuesta 2.400 u y terminan 20. Calcula costo por inscrita y por persona que termina. ¿Con cuántas terminaciones X igualaría a Y?

<details><summary>Solución</summary>

Por inscrita: X = 60 u, Y = 96 u. Por persona que termina: X = 150 u, Y = 120 u. X parece más barata y cuesta más por resultado. Para igualar 120 u por terminación, X necesitaría 1.500/120 = 12,5, es decir, 13 personas para quedar por debajo.

</details>

**Ejercicio 3 (avanzado).** Debes adaptar [B13C01](../13-analitica-de-aprendizaje/B13C01-metricas-de-progreso.md) para alguien que no programa y estudia solo con teléfono. Diseña la actividad equivalente y di qué competencia queda sin evidenciar.

<details><summary>Solución</summary>

Actividad: entregar en texto una tabla de seis filas sintéticas legible en vertical; pedir que calcule a mano ganancia, brecha y pérdida diferida, escriba tres fichas de diccionario y redacte una conclusión de 120 palabras con un límite. Misma rúbrica en diccionario, jerarquía y conclusión. Queda sin evidenciar la ejecución de un comando y la lectura de su salida; se registra como pendiente y se ofrece completarla en un equipo de préstamo, sin bloquear el resto.

</details>

## Errores frecuentes

1. **Diseñar para la persona promedio y adaptar al final.** Lo tardío es más caro y suele quedar como anexo de peor calidad.
2. **Bajar la exigencia en vez de cambiar el vehículo.** Produce una credencial interna que no significa lo mismo.
3. **Presupuestar solo licencias.** Conectividad, equipos y horas humanas suelen decidir quién termina.
4. **Declarar accesible sin probar.** Un validador automático detecta una parte de los problemas; el recorrido con personas usuarias encuentra otros.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Diagnóstico de barreras | Lista genérica | Quién, en qué paso y por qué | Contrastado con personas usuarias |
| Equivalencia | Versión más fácil | Misma rúbrica, otro vehículo | Declara qué queda sin evidenciar |
| Presupuesto | Solo precio de herramientas | Costo total con supuestos | Costo por terminación y sensibilidad |
| Límites | Se omiten | Se declaran | Se comunican antes de inscribir |

## Fuentes de apoyo

- W3C (2023, con revisiones). *Web Content Accessibility Guidelines (WCAG) 2.2*. W3C Recommendation. [Página oficial](https://www.w3.org/TR/WCAG22/) — Criterios verificables de accesibilidad de contenido web. Lee los criterios 1.1.1 y 1.4.3.
- CAST (consultado en 2026). *Universal Design for Learning Guidelines*. CAST. [Página oficial](https://udlguidelines.cast.org/) — Marco para ofrecer varias vías de acceso, acción y expresión. Lee el esquema general y contrástalo con tu plan.

## Para seguir

- [B14C02 — Privacidad, permisos y seguridad](B14C02-privacidad-permisos-y-seguridad.md): las adaptaciones suelen revelar información personal que hay que proteger.
- [B13C04 — Datos faltantes y abandono](../13-analitica-de-aprendizaje/B13C04-datos-faltantes-y-abandono.md): cómo ver si las barreras están expulsando a un grupo.
- [B16C04 — Medir si el programa enseña](../16-validacion-del-programa/B16C04-medir-si-el-programa-ensena.md): evaluar resultados sin dejar fuera a quien usa otra modalidad.
- [Solución orientativa de B14C03](../../solutions/B14C03.md): ábrela solo después de haber escrito tu propio intento de la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 3 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B14C02 · Privacidad, permisos y seguridad](B14C02-privacidad-permisos-y-seguridad.md) | [Bloque 14](README.md) · [Índice](../INDEX.md) | [B14C04 · Investigación con participantes →](B14C04-investigacion-con-participantes.md) |
<!-- /nav -->
