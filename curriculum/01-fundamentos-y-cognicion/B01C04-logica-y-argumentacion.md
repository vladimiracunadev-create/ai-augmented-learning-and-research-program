<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B01C03 · Pensamiento crítico y creatividad](B01C03-pensamiento-critico-y-creatividad.md) | [Bloque 01](README.md) · [Índice](../INDEX.md) | [B01C05 · Carga cognitiva y atención →](B01C05-carga-cognitiva-y-atencion.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B01C04 — Lógica y argumentación

Bloque: Fundamentos y cognición · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Reconstruir un argumento y detectar inferencias inválidas.

## Concepto y glosario
Un argumento es un conjunto de premisas ofrecidas para sostener una conclusión. Es válido si es imposible que las premisas sean verdaderas y la conclusión falsa; es sólido si, además de válido, sus premisas son verdaderas. Validez y verdad se comprueban por separado.

**En palabras sencillas:** un argumento es un puente. Puedes preguntar si el puente llega a la otra orilla (validez) y, aparte, si los pilares están apoyados en suelo firme (verdad de las premisas).

![Tabla visual de las cuatro inferencias condicionales y su validez](../../assets/diagramas/clases/B01C04.svg)

## Caso de apertura
Después de una caída del servicio de pagos (caso ficticio), un asistente de IA redacta el informe para la dirección. El párrafo central dice: «Cuando el certificado vence, las conexiones fallan. Anoche las conexiones fallaron. Por tanto, el certificado venció. Recomendamos automatizar su renovación».

El texto es claro, la primera frase es verdadera, la segunda también y la recomendación es sensata en abstracto. La jefa de operaciones debe firmarlo en veinte minutos. Algo le molesta y no sabe decir qué: las conexiones también fallan cuando se agota el grupo de conexiones a la base de datos, cuando cae el proveedor o cuando alguien cambia una regla del cortafuegos.

Tiene que decidir si firma. Si lo hace y la causa era otra, el incidente se repetirá con un informe que lo declara resuelto. Si lo devuelve diciendo «no me convence», nadie sabrá qué corregir. Lo que necesita es poder señalar la línea exacta, nombrar el fallo y decir qué premisa o qué comprobación falta.

## Conceptos clave en detalle

**Premisa y conclusión.** La conclusión es lo que se quiere hacer aceptar; las premisas, lo que se ofrece a cambio. *Definición operacional:* la conclusión admite delante un «por tanto» y cada premisa un «porque». *Contraejemplo:* «llovió, luego fuimos al cine» puede ser una secuencia narrada; no hay intención de probar nada.

**Validez.** Propiedad de la forma: ninguna situación hace verdaderas las premisas y falsa la conclusión. *Definición operacional:* intentas construir un contraejemplo con esa misma forma y no existe. *Contraejemplo:* «si soy pez, respiro; respiro; luego soy pez» tiene premisas plausibles y es inválido.

**Solidez.** Validez más premisas verdaderas. *Definición operacional:* has comprobado la forma y, por separado, cada premisa en el mundo. *Contraejemplo:* «todos los servidores están en Santiago; este es un servidor; luego está en Santiago» es válido y puede no ser sólido.

**Premisa tácita.** Supuesto que el argumento necesita y no enuncia. *Definición operacional:* al añadirla, un argumento inválido se vuelve válido, y puedes discutirla por sí misma. *Contraejemplo:* «el autor escribe en español» es cierto y no es premisa tácita, porque la conclusión no depende de ello.

**Falacia formal.** Error debido a la estructura, con independencia del tema. *Definición operacional:* puedes sustituir los contenidos por otros y obtener premisas verdaderas con conclusión falsa. *Contraejemplo:* un argumento válido con una premisa falsa está equivocado sin ser falacia formal.

**Argumento inductivo o por defecto.** Argumento cuyas premisas hacen probable la conclusión sin garantizarla. *Definición operacional:* añadir información nueva puede retirarla legítimamente. *Contraejemplo:* un silogismo deductivo válido sigue siéndolo por muchas premisas que le agregues.

## Desarrollo

### Reconstruir antes de juzgar
El procedimiento tiene cinco pasos: localiza la conclusión; numera las premisas explícitas en frases simples; elimina lo que no trabaja (énfasis, anécdotas); añade las premisas tácitas mínimas, en la versión más razonable para quien argumenta; y solo entonces evalúa forma y verdad. Saltarse la reconstrucción lleva a refutar una caricatura.

### Cuatro formas condicionales
Buena parte de los errores cotidianos cabe en una tabla. Sea la regla «si P, entonces Q».

| Forma | Segunda premisa | Conclusión | ¿Válida? | Contraejemplo con «si llueve, la calle se moja» |
|---|---|---|---|---|
| Modus ponens | P | Q | Sí | — |
| Modus tollens | no Q | no P | Sí | — |
| Afirmación del consecuente | Q | P | No | La calle está mojada porque la lavaron |
| Negación del antecedente | no P | no Q | No | No llueve y la calle se moja con un riego |

Se puede comprobar por fuerza bruta. Este programa recorre los cuatro mundos posibles y busca uno en que las premisas se cumplan y la conclusión no:

```python
from itertools import product
si = lambda p, q: (not p) or q
formas = {
    "modus ponens": (lambda p, q: p, lambda p, q: q),
    "modus tollens": (lambda p, q: not q, lambda p, q: not p),
    "afirmar consecuente": (lambda p, q: q, lambda p, q: p),
    "negar antecedente": (lambda p, q: not p, lambda p, q: not q),
}
for nombre, (premisa, concl) in formas.items():
    contra = [(p, q) for p, q in product([True, False], repeat=2)
              if si(p, q) and premisa(p, q) and not concl(p, q)]
    print(nombre, "válida" if not contra else f"inválida {contra}")
```

Imprime `válida` para las dos primeras e `inválida [(False, True)]` para las dos últimas: el mundo en que P es falso y Q verdadero rompe ambas.

### Por qué nos equivocamos
No es falta de inteligencia. En la tarea de selección de Wason (1968), la mayoría de los participantes no elegía los casos capaces de falsar una regla condicional abstracta. Y Evans, Barston y Pollard (1983) mostraron que la credibilidad de la conclusión influye en que un silogismo se acepte, incluso contra su validez. De ahí una técnica sencilla: sustituye el contenido por letras o por un tema que te sea indiferente antes de juzgar la forma.

### Límites de la lógica
La mayoría de los argumentos de trabajo son inductivos. Tachar de inválido «este parche resolvió los últimos quince casos, probablemente resuelva el siguiente» es aplicar el estándar equivocado; lo que corresponde preguntar es cuán representativos son los quince. Tampoco basta nombrar una falacia para refutar una conclusión: de un argumento malo no se sigue que la conclusión sea falsa. El certificado pudo haber vencido.

## Ejemplo trabajado paso a paso
El informe del caso, **ficticio**.

1. **Conclusión.** C: el certificado venció.
2. **Premisas explícitas.** P1: si el certificado vence, las conexiones fallan. P2: anoche las conexiones fallaron.
3. **Forma.** Con V = vence y F = fallan: V → F; F; por tanto V. Afirmación del consecuente.
4. **Contraejemplo con la misma forma.** Si se corta la luz, la web cae; la web cayó; luego se cortó la luz.
5. **Premisa tácita que lo haría válido.** P3: las conexiones fallan *solo si* el certificado vence. Con P3 el argumento es válido.
6. **Evaluación de P3.** Es falsa: hay al menos tres causas alternativas conocidas. El argumento puede hacerse válido o tener premisas verdaderas, pero no ambas cosas.
7. **Comprobación que decide.** Leer la fecha de expiración del certificado activo anoche cuesta un minuto. Si expiraba en marzo del año siguiente, por modus tollens sobre «si la causa fue la expiración, la fecha es anterior al incidente», se descarta.
8. **Redacción firmable.** «Anoche fallaron las conexiones. El vencimiento del certificado es una causa posible entre cuatro; verificaremos fecha de expiración, uso del grupo de conexiones, estado del proveedor y cambios en el cortafuegos antes de atribuir el incidente».
9. **Separa la recomendación.** Automatizar la renovación puede ser buena idea por sí misma. Se propone aparte, sin presentarla como solución de este incidente.

## Laboratorio guiado
Toma tres párrafos argumentativos reales: uno de un informe de trabajo, uno de una columna de opinión y uno generado por un asistente de IA sobre tu área. Para cada uno entrega conclusión, premisas numeradas, premisas tácitas, forma, veredicto de validez y la premisa que más necesita comprobación. Hazlo primero sin IA; después pídele a un asistente que reconstruya uno y anota en qué difieren. Registra una limitación de tu reconstrucción.

## Autonomía y transferencia
Sin IA: un compañero afirma «los equipos que documentan bien entregan a tiempo, así que si obligamos a documentar, entregaremos a tiempo». Reconstruye el argumento, identifica todo lo que falla y reescríbelo en una versión que podrías defender.

## Producto evaluable
Ficha de tres argumentos reconstruidos, con contraejemplo construido para cada inferencia inválida.

## Verificación
- ¿Otra persona reconocería su propio argumento en tu reconstrucción?
- ¿Separaste validez de verdad de las premisas?
- ¿Cada veredicto de invalidez tiene un contraejemplo?
- ¿Identificaste cuándo el argumento era inductivo?

## Qué sostiene la evidencia y qué no
**Se sostiene** con carácter de resultado lógico la validez o invalidez de las cuatro formas condicionales en lógica proposicional clásica. Se sostiene empíricamente que las personas cometen errores sistemáticos con condicionales y que el contenido afecta a sus juicios.

**Está en discusión** cómo interpretar esos errores. Mercier y Sperber (2011), por ejemplo, proponen que razonar sirve sobre todo para argumentar ante otros; la tesis ha recibido adhesiones y críticas.

**No se sostiene** que aprender nombres de falacias mejore por sí solo las decisiones, ni que la lógica proposicional baste para evaluar argumentos causales o probabilísticos.

## Ejercicios graduados

**1. Básico.** ¿Válido o inválido? «Si el test cubre la función, detectará este error. El test no detectó ningún error. Luego la función no tiene errores».

<details><summary>Solución</summary>

Inválido. La regla habla de *este* error y la conclusión, de *cualquier* error. A lo sumo, por modus tollens y suponiendo que el error estuviera presente, se seguiría que el test no cubre la función. Que no se detecten errores es compatible con que existan otros.
</details>

**2. Intermedio.** Encuentra la premisa tácita: «El modelo cita tres artículos, por tanto su respuesta está respaldada». Evalúala.

<details><summary>Solución</summary>

Tácita: «toda respuesta que cita tres artículos está respaldada». Hace válido el argumento y es falsa: los artículos pueden no existir, existir y decir otra cosa, o decir eso con evidencia débil. Una versión defendible: «si los tres existen, son pertinentes y sostienen la afirmación con un diseño adecuado, la respuesta tiene respaldo». Esa versión convierte la conclusión en una lista de comprobaciones.
</details>

**3. Avanzado.** «Ningún proyecto revisado por pares internos tuvo incidentes graves este año. El proyecto Z tuvo un incidente grave. Luego Z no fue revisado. Luego quien aprobó su salida incumplió el procedimiento». Evalúa cada paso.

<details><summary>Solución</summary>

El primer «luego» es válido si la primera premisa es verdadera tal como está enunciada: modus tollens sobre un universal. Su solidez depende de cómo se contaron los incidentes y de si «revisado» se registró antes o después de conocerlos. El segundo «luego» es inválido sin premisas adicionales: hace falta que el procedimiento exigiera revisar Z, que la salida dependiera de una aprobación y que no existiera una excepción autorizada. El paso débil es el que atribuye responsabilidad a una persona, que además es el de mayor costo si es falso.
</details>

## Errores frecuentes
- **Juzgar la forma por la conclusión.** Si la conclusión agrada, el argumento parece válido.
- **Leer «si» como «solo si».** Es el origen de la mayor parte de las afirmaciones del consecuente.
- **Reconstruir en la versión más débil.** Se gana una discusión contra algo que nadie sostuvo.
- **Concluir que es falso porque está mal argumentado.** Invalidez y falsedad son cosas distintas.
- **Exigir deducción a un argumento inductivo.** Lleva a rechazar toda evidencia empírica.
- **Añadir premisas tácitas generosas sin marcarlas.** Acabas aprobando tu argumento y no el del autor.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Reconstrucción | Parafrasea el texto | Premisas numeradas y conclusión | Versión caritativa con tácitas marcadas |
| Validez | Por intuición | Veredicto correcto | Contraejemplo con la misma forma |
| Solidez | Confundida con validez | Evalúa cada premisa | Propone la comprobación más barata |
| Reescritura | Ausente | Versión defendible | Separa conclusión, hipótesis y recomendación |

## Fuentes de apoyo
- Wason, P. C. (1968). *Reasoning about a rule*. Quarterly Journal of Experimental Psychology, 20(3), 273–281. [DOI](https://doi.org/10.1080/14640746808400161) — Sostiene la dificultad con reglas condicionales; lee la descripción de la tarea.
- Evans, J. St. B. T., Barston, J. L. y Pollard, P. (1983). *On the conflict between logic and belief in syllogistic reasoning*. Memory & Cognition, 11(3), 295–306. [DOI](https://doi.org/10.3758/BF03196976) — Sostiene el sesgo de creencia; lee el primer experimento.
- Mercier, H. y Sperber, D. (2011). *Why do humans reason? Arguments for an argumentative theory*. Behavioral and Brain Sciences, 34(2), 57–74. [DOI](https://doi.org/10.1017/S0140525X10000968) — Una interpretación debatida de para qué razonamos; lee también los comentarios críticos.

## Para seguir
- [B01C01 — Epistemología y conocimiento](B01C01-epistemologia-y-conocimiento.md): el supuesto puente, en su versión informal.
- [B01C03 — Pensamiento crítico y creatividad](B01C03-pensamiento-critico-y-creatividad.md): qué hacer cuando quedan varias explicaciones abiertas.
- [B08C02 — Defensa oral y revisión](../08-evaluacion/B08C02-defensa-oral-y-revision.md): argumentar bajo preguntas.
- [Solución orientativa de la pregunta de autonomía](../../solutions/B01C04.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 4 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B01C03 · Pensamiento crítico y creatividad](B01C03-pensamiento-critico-y-creatividad.md) | [Bloque 01](README.md) · [Índice](../INDEX.md) | [B01C05 · Carga cognitiva y atención →](B01C05-carga-cognitiva-y-atencion.md) |
<!-- /nav -->
