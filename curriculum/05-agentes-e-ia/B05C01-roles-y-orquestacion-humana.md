<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C08 · Diseño de encuestas y entrevistas](../04-metodologia-cientifica/B04C08-diseno-de-encuestas-y-entrevistas.md) | [Bloque 05](README.md) · [Índice](../INDEX.md) | [B05C02 · Prompts, contexto y trazabilidad →](B05C02-prompts-contexto-y-trazabilidad.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B05C01 — Roles y orquestación humana

Bloque: Agentes e IA · Tiempo sugerido: 3 horas (adaptable)
Objetivo: Asignar tareas y responsabilidades.

## Concepto y glosario
Un agente usa instrucciones, contexto y herramientas para una tarea; una respuesta no equivale a acción comprobada.

**En palabras sencillas:** explica este concepto a una persona ajena a tu área, evitando tecnicismos sin definir. Anota una definición formal propia y contrástala con una fuente pertinente.

## Caso de apertura

Una investigadora independiente prepara un informe sobre práctica espaciada para docentes de su región. Ha repartido el trabajo entre varios perfiles de IA: uno busca literatura, otro critica, otro verifica y un último, con nombre de «comité», da el visto bueno. A las once de la noche tiene ocho documentos coherentes entre sí y una recomendación final: implantar repasos semanales obligatorios.

Al releer, nota que la cifra central del informe apareció por primera vez en el segundo documento, sin fuente. El crítico la discutió, el especialista la contextualizó, el verificador comprobó que era «consistente con lo anterior» y el comité la aprobó. Nadie la sacó de ninguna parte, y sin embargo llegó al final con cuatro sellos.

Tiene que decidir qué hacer antes de enviar a la mañana siguiente. Puede pedir otra ronda de revisión a los agentes, que es barata y probablemente producirá otro sello. Puede borrar la cifra y debilitar la recomendación. O puede detener el envío y buscar el dato ella misma. El problema no fue que un agente fallara: fue que ningún rol tenía escrita la obligación de bloquear, y que «aprobado» no significaba nada definido.

> 💡 **Ejemplo breve.** Tutor plantea preguntas, verificador revisa fuentes y humano autoriza el avance.

![Secuencia de los ocho perfiles que genera el comando workflow, con revisión humana en cada traspaso](../../assets/diagramas/clases/B05C01.svg)

## Conceptos clave en detalle

**Agente.** Configuración de un modelo con instrucciones, contexto y, a veces, herramientas, orientada a una tarea. *Definición operacional:* puedes enumerar qué recibe, qué puede hacer y qué entrega. *Contraejemplo:* un texto que dice «he revisado la base de datos» cuando el sistema no tenía acceso a ninguna base: es una respuesta con forma de acción.

**Rol.** Función dentro del flujo, con insumos, salida esperada y límites. *Definición operacional:* el rol tiene al menos una cosa que *no* le corresponde hacer. *Contraejemplo:* cinco perfiles con nombres distintos y la misma instrucción «mejora este informe» son un solo rol ejecutado cinco veces.

**Orquestación.** Decisión sobre orden, traspasos, puntos de parada y manejo de fallos entre roles. *Definición operacional:* existe un documento que dice qué ocurre cuando un paso devuelve «no pude comprobarlo». *Contraejemplo:* encadenar salidas copiando y pegando hasta que se acaban los perfiles.

**Puerta humana.** Punto en el que el flujo no avanza sin la decisión registrada de una persona. *Definición operacional:* queda nombre o rol de quien decide, fecha, qué revisó y qué decidió. *Contraejemplo:* una casilla «revisado por humano» marcada por lotes al final del día.

**Responsabilidad.** Obligación de responder por el resultado y sus consecuencias. *Definición operacional:* hay una persona a quien se puede pedir que explique y corrija cada afirmación publicada. *Contraejemplo:* «lo decidió el comité de agentes»; un modelo no puede rendir cuentas.

**Sesgo de automatización.** Tendencia a aceptar la salida de un sistema automático sin el escrutinio que se daría a otra fuente. *Definición operacional:* la proporción de salidas aprobadas sin abrir ningún insumo. *Contraejemplo:* delegar el formateo de una bibliografía y comprobar una muestra es delegación proporcionada, no sesgo.

## Desarrollo

### Qué hace y qué no hace la CLI de este repositorio

El comando `workflow` es deliberadamente modesto. Ejecutado desde la raíz del repositorio,

```bash
python3 run.py workflow "¿Mejora la retención el repaso semanal?" --out mi-expediente
```

crea una carpeta nueva con ocho archivos numerados (`01-tutor`, `02-mentor`, `03-bibliographer`, `04-critic`, `05-specialist`, `06-experimenter`, `07-verifier`, `08-committee`) y un `status.json` con todos los roles en `pending`. No llama a ningún modelo ni a ningún servicio remoto: cada archivo contiene la pregunta, el perfil correspondiente de `agents/` y un espacio para la entrega revisada. El comando se niega a escribir sobre una carpeta que ya existe. La orquestación, por tanto, la haces tú, y esa es la práctica.

### Niveles de automatización por función

Preguntar «¿automatizo esto?» es demasiado grueso. Parasuraman, Sheridan y Wickens (2000) proponen distinguir cuatro tipos de función (adquisición de información, análisis de información, selección de la decisión e implementación de la acción) y graduar la automatización en cada una por separado. Aplicado a un flujo de investigación:

| Función | Ejemplo | Delegación razonable | Puerta humana |
|---|---|---|---|
| Adquirir | Proponer artículos | Alta para candidatos | Abrir cada fuente que se vaya a citar |
| Analizar | Comparar diseños | Media | Releer métodos de los estudios decisivos |
| Decidir | Elegir la recomendación | Baja | La decisión es humana y se firma |
| Actuar | Enviar o publicar | Ninguna por defecto | Autorización expresa |

### El traspaso es el lugar del fallo

La cifra del caso de apertura se volvió creíble en los traspasos: cada rol recibió la salida anterior como si fuera contexto dado. La contramedida es un contrato de traspaso con tres listas: afirmaciones con fuente abierta, afirmaciones sin fuente y preguntas pendientes. Lo que entra sin fuente sale sin fuente, por muchos roles que atraviese.

```mermaid
flowchart TD
    A[Pregunta] --> B[Rol produce entrega]
    B --> C{Afirmaciones con fuente abierta}
    C -->|Sí| D[Puerta humana]
    C -->|No| E[Marcar pendiente]
    E --> D
    D -->|Aprobar| F[Siguiente rol]
    D -->|Devolver| B
    D -->|Detener| G[Registrar motivo y cerrar]
```

### Variantes y límites

El flujo lineal es fácil de auditar y propenso a arrastrar errores. Un flujo con dos ramas que trabajan sin verse detecta mejor algunos fallos, a costa de duplicar esfuerzo, aunque si ambas usan el mismo modelo su independencia es parcial (tema de B05C03). Y hay tareas en las que ocho roles son pura ceremonia: para corregir la ortografía de un párrafo, un paso y una lectura bastan. El número de roles se justifica por los modos de fallo que separa.

## Ejemplo trabajado paso a paso

Expediente **ficticio** con la pregunta del caso, reducido a tres roles para verlo entero.

1. **Bibliógrafo entrega** seis afirmaciones: A1–A6. Adjunta fuente en A1, A2 y A4.
2. **Puerta humana 1.** La persona abre las tres fuentes. A1 y A2 dicen lo atribuido; A4 trata de estudiantes de medicina y la entrega hablaba de secundaria. Estado: 2 sostenidas, 1 fuera de alcance, 3 sin fuente.
3. **Decisión registrada.** Avanzar con A1 y A2; reescribir A4 con su población; A3, A5 y A6 pasan como preguntas pendientes. Tiempo humano: 25 minutos.
4. **Crítico entrega** dos objeciones. Una señala que A2 mide retención a una semana y el informe promete efectos a un curso completo. La otra afirma que «existe un metaanálisis que lo contradice», sin referencia.
5. **Puerta humana 2.** Se acepta la primera objeción, que se puede comprobar leyendo A2. La segunda entra en la lista sin fuente; no modifica el informe.
6. **Verificador entrega** una tabla afirmación–localizador. La persona repite dos filas al azar y coinciden.
7. **Puerta humana 3.** Recomendación final, redactada por la persona: «pilotar repasos semanales en dos cursos y medir a fin de trimestre», en lugar de «implantar». Las tres afirmaciones sin fuente no aparecen en el informe.
8. **Cierre.** El expediente conserva versiones, tres decisiones fechadas y la lista de pendientes. Quien lo audite puede ver por qué la recomendación es más débil que el primer borrador.

## Qué sostiene la evidencia y qué no

**Sostiene con firmeza** que la automatización no es una magnitud única y que conviene decidirla función por función, considerando el efecto sobre la persona que supervisa; es la tesis de Parasuraman, Sheridan y Wickens (2000), formulada en el campo de factores humanos antes de los modelos de lenguaje.

**Sostiene por analogía, con cautela** el traslado de ese marco a agentes basados en modelos de lenguaje. Es un buen instrumento para diseñar, pero no constituye evidencia empírica sobre un flujo concreto.

**No sostiene** que añadir roles aumente por sí mismo la calidad, ni que una puerta humana garantice revisión real. Una persona cansada aprobando veinte entregas seguidas puede ser un sello más. Tampoco sostiene que los perfiles de este repositorio hayan sido validados frente a alternativas: son material de práctica.

## Laboratorio guiado
Usa la CLI workflow y completa manualmente los ocho perfiles en orden, guardando versiones.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Prueba de autonomía
Evalúa si el último resultado está sostenido por evidencia y no por consenso.

## Producto evaluable
Expediente de roles y aprobaciones.

## Verificación
- ¿El producto cumple el objetivo «asignar tareas y responsabilidades»?
- ¿La explicación tiene evidencia y distingue hechos de suposiciones?
- ¿Puedes aplicar el concepto en un caso distinto sin IA?
- ¿Identificaste al menos una limitación y un paso de mejora?

## Profundización
Busca una fuente primaria o un manual técnico pertinente y contrasta su definición con tus notas. Registra autor, fecha, DOI o enlace, sección y estado de verificación. Añade un contraejemplo y una extensión a un problema de tu disciplina. Si estás en ruta avanzada, solicita revisión independiente del producto.

## Ejercicios graduados

**Ejercicio 1 (básico).** Para un rol «resumidor de entrevistas», escribe sus insumos, su salida, dos cosas que no le corresponden y la condición en la que debe detenerse.

<details><summary>Solución</summary>

Insumos: transcripción anonimizada y guía de codificación. Salida: resumen por tema con cita del turno de habla que respalda cada punto. No le corresponde: inferir datos personales del entrevistado ni concluir sobre la población. Debe detenerse si detecta información identificable sin anonimizar o si no encuentra turno que respalde un punto. La condición de parada importa tanto como la salida.

</details>

**Ejercicio 2 (intermedio).** Un flujo tiene cinco pasos encadenados. Supón, de forma simplificada, que cada paso introduce de manera independiente un error con probabilidad 0,10 y que nadie corrige nada. ¿Cuál es la probabilidad de que la salida final contenga al menos un error? ¿Y si después del tercer paso hay una puerta humana que elimina todos los errores anteriores con probabilidad 0,8 (todos o ninguno)?

<details><summary>Solución</summary>

Sin puerta: 1 − 0,9⁵ = 1 − 0,59049 ≈ 41,0 %. Con puerta: tras tres pasos hay algún error con probabilidad 1 − 0,729 = 0,271; después de la puerta queda con probabilidad 0,271·0,2 = 0,0542, es decir, está limpio con 0,9458. Los dos pasos finales dejan la salida limpia con 0,9458·0,81 ≈ 0,7661. Probabilidad de algún error: ≈ 23,4 %. La puerta reduce mucho el riesgo, pero no protege de lo que ocurre después de ella. Los supuestos (independencia, detección de todo o nada) son de juguete.

</details>

**Ejercicio 3 (avanzado).** Rediseña un flujo para una revisión de literatura que debe entregarse en cuatro horas, con solo 45 minutos de atención humana disponibles. Decide cuántas puertas pones, dónde y qué se sacrifica.

<details><summary>Solución</summary>

Una distribución defendible: 10 minutos al inicio para fijar pregunta y criterios de inclusión; 25 minutos tras la búsqueda y extracción para abrir las fuentes de las cinco afirmaciones que cambiarían la conclusión; 10 minutos antes de entregar para redactar la conclusión y la lista de lo no comprobado. Se sacrifica exhaustividad: el entregable se titula «revisión rápida», declara cuántas afirmaciones se verificaron de cuántas y no usa lenguaje de revisión sistemática. Repartir los 45 minutos en ocho puertas de cinco minutos sería peor, porque ninguna alcanzaría para abrir una fuente.

</details>

## Errores frecuentes

- **Confundir nombre de rol con capacidad.** Llamar «verificador» a un perfil no le da acceso a fuentes; sin herramienta ni documento, solo puede evaluar plausibilidad.
- **Aceptar «consistente» como «comprobado».** La consistencia interna es justo lo que produce una cadena que arrastra el mismo error.
- **Poner la puerta humana solo al final.** A esa altura hay mucho texto, poca trazabilidad y un incentivo fuerte a aprobar.
- **No definir la salida «no pude».** Si abstenerse no es una respuesta permitida, el flujo rellenará el hueco con algo verosímil.
- **Sobrescribir entregas.** Sin versiones es imposible saber en qué paso entró una afirmación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Definición de roles | Nombres sin límites | Insumos, salida y prohibiciones por rol | Condición de parada comprobada con un caso |
| Traspasos | Texto copiado | Afirmaciones separadas por estado de fuente | Puede rastrear una afirmación hasta el paso en que entró |
| Puertas humanas | Ninguna o nominal | Decisiones fechadas con lo revisado | Justifica la ubicación según el coste del error |
| Expediente | Solo la versión final | Los ocho archivos con versiones | Otra persona reconstruye la decisión sin preguntar |
| Juicio final | Adopta la salida del último rol | Conclusión propia con pendientes | Explica qué evidencia le haría cambiarla |

## Fuentes de apoyo

- Parasuraman, R., Sheridan, T. B. y Wickens, C. D. (2000). *A model for types and levels of human interaction with automation*. IEEE Transactions on Systems, Man, and Cybernetics - Part A. [DOI](https://doi.org/10.1109/3468.844354) — Sostiene graduar la automatización por función; lee el modelo de cuatro funciones.
- Parasuraman, R. y Riley, V. (1997). *Humans and Automation: Use, Misuse, Disuse, Abuse*. Human Factors. [DOI](https://doi.org/10.1518/001872097778543886) — Respalda el concepto de confianza excesiva en la automatización; lee la sección sobre mal uso.

## Para seguir

- Antes: [B04C03 · Diseño y análisis de investigación](../04-metodologia-cientifica/B04C03-diseno-y-analisis-de-investigacion.md), porque no se puede orquestar lo que no se ha diseñado.
- Después: [B05C02 · Prompts, contexto y trazabilidad](B05C02-prompts-contexto-y-trazabilidad.md) y [B05C03 · Verificación y colaboración crítica](B05C03-verificacion-y-colaboracion-critica.md).
- Perfiles usados por la CLI: [agents/README.md](../../agents/README.md).
- Solución orientativa de la prueba de autonomía: [B05C01](../../solutions/B05C01.md). Ábrela solo después de escribir tu propio intento.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 1 de 5 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B04C08 · Diseño de encuestas y entrevistas](../04-metodologia-cientifica/B04C08-diseno-de-encuestas-y-entrevistas.md) | [Bloque 05](README.md) · [Índice](../INDEX.md) | [B05C02 · Prompts, contexto y trazabilidad →](B05C02-prompts-contexto-y-trazabilidad.md) |
<!-- /nav -->
