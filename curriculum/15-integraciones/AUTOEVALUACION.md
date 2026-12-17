# Autoevaluación · Bloque 15 · Integraciones

<!-- figura:inicio -->
![Qué clase repasar según la pregunta que falles, bloque 15](../../assets/diagramas/autoevaluaciones/B15.svg)
<!-- figura:fin -->

[← Volver al bloque](README.md) · [Índice de clases](../INDEX.md)

Diez preguntas, unos 15 minutos. Contesta sin mirar las clases y abre cada respuesta solo después de decidir. Si fallas una, el enlace te dice qué repasar.

## 1. Una clase llamada «Validación»

Te piden cubrir «validez de instrumentos» en un curso existente, y en el índice ya hay una clase titulada «Validación cruzada». ¿Qué haces?

- **A.** Marcas la competencia como cubierta
- **B.** Creas un bloque nuevo completo sin abrir esa clase
- **C.** Decides según la similitud de embeddings entre títulos, sin abrir ninguna de las clases
- **D.** Abres la clase y compruebas si enseña, practica y evalúa esa competencia

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** Comparar títulos produce falsos positivos y falsos negativos: validación cruzada y validez de un instrumento son cosas distintas. La cobertura se decide leyendo, con archivo y sección como evidencia.

📖 Repasa: [B15C01 · Auditoría curricular no destructiva](B15C01-auditoria-curricular-no-destructiva.md)

</details>

## 2. Se explica, pero nada más

Una clase explica muy bien el muestreo estratificado, pero no tiene ejercicios ni evaluación sobre él. ¿Qué estado de cobertura le corresponde y cuál es el cambio proporcionado?

- **A.** Parcial: se propone añadir la práctica y la evaluación dentro de esa clase
- **B.** Cubierta: la explicación es lo que define la cobertura, y lo demás es opcional
- **C.** Ausente: se crea una clase nueva que la reemplace
- **D.** Fuera de alcance: se elimina del mapeo

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Cubierta exige enseñar, practicar y evaluar; si falta alguno, es parcial. La ampliación mínima agrega lo faltante en la unidad existente y conserva sus identificadores.

📖 Repasa: [B15C01 · Auditoría curricular no destructiva](B15C01-auditoria-curricular-no-destructiva.md)

</details>

## 3. Ya que estás ahí

Durante una auditoría no destructiva ves que tres clases están mal numeradas. ¿Qué corresponde?

- **A.** Renumerarlas de inmediato, porque es un arreglo trivial
- **B.** Renumerarlas y mencionarlo al final del informe
- **C.** Registrarlo como hallazgo y propuesta, sin modificar el repositorio
- **D.** Omitirlo, porque una auditoría solo trata de contenidos

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** El producto de la auditoría es un informe, y el repositorio debe quedar idéntico. Arreglar mientras se audita mezcla hallazgo y cambio y le quita al mantenedor la decisión.

📖 Repasa: [B15C01 · Auditoría curricular no destructiva](B15C01-auditoria-curricular-no-destructiva.md)

</details>

## 4. De 0–100 a 0–1

Un productor cambia el campo `score` de la escala 0–100 a 0–1. El JSON sigue siendo válido, con los mismos campos, y un panel alerta cuando el valor es menor que 50. ¿Qué tipo de cambio es?

- **A.** Compatible hacia atrás, porque el archivo parsea igual
- **B.** Un cambio semántico incompatible: misma forma, otro significado
- **C.** Una corrección de parche, porque se tocó una sola línea y la estructura quedó igual
- **D.** Un cambio solo documental

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** El consumidor seguirá ejecutándose y dará resultados falsos. «Si parsea, es compatible» es precisamente la creencia que deja pasar las rupturas semánticas.

📖 Repasa: [B15C02 · Interoperabilidad y versionado](B15C02-interoperabilidad-y-versionado.md)

</details>

## 5. Elegir el identificador

¿Cuál es el mejor identificador para una lección que se referenciará desde registros históricos?

- **A.** Un valor asignado una vez, que no cambia al renombrar o mover la lección y nunca se reutiliza
- **B.** El título de la lección en minúsculas
- **C.** Su posición en el índice del curso
- **D.** El ID de una lección retirada que quedó libre, así se evita que crezca la numeración de lecciones

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** Un identificador estable es independiente del nombre visible y de la ubicación. Derivarlo del título convierte una mejora editorial en una migración, y reutilizar uno retirado atribuye la historia al objeto equivocado.

📖 Repasa: [B15C02 · Interoperabilidad y versionado](B15C02-interoperabilidad-y-versionado.md)

</details>

## 6. ¿Qué número sube?

Un paquete está en la versión 2.3.1 y sigue versionado semántico. Vas a eliminar un campo que los consumidores actuales leen. ¿Qué tipo de incremento corresponde?

- **A.** Parche
- **B.** Menor
- **C.** Ninguno, si lo anuncias por correo
- **D.** Mayor

<details>
<summary>Ver respuesta</summary>

**Correcta: D.** MAYOR es para cambios incompatibles, MENOR para funcionalidad compatible y PARCHE para correcciones compatibles. Avisar es necesario, pero no sustituye lo que la versión debe comunicar.

📖 Repasa: [B15C02 · Interoperabilidad y versionado](B15C02-interoperabilidad-y-versionado.md)

</details>

## 7. Cambia el proveedor

Tu tutor llama a la API de un proveedor desde la misma función que carga la rúbrica y calcula el dominio. Ahora debe funcionar también con un modelo local. ¿Qué diseño sigue la clase?

- **A.** Copiar la función y editar una copia para cada proveedor
- **B.** Añadir a la rúbrica el nombre del modelo y sus parámetros, para que quede todo en un solo lugar
- **C.** Definir un puerto en términos del dominio y escribir un adaptador por proveedor
- **D.** Elegir un único proveedor y prohibir los demás

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** El contrato del puerto no menciona proveedores, y cambiar de uno a otro obliga a escribir otro adaptador sin tocar rúbrica ni registro. Copiar termina hoy y multiplica cada corrección futura.

📖 Repasa: [B15C03 · Integración de agentes y laboratorios](B15C03-integracion-de-agentes-y-laboratorios.md)

</details>

## 8. El modelo no responde

El adaptador agota el tiempo de espera y el sistema pasa a una guía manual de pistas. ¿Qué es imprescindible?

- **A.** Reintentar indefinidamente antes de caer a la guía
- **B.** Que el fallback esté definido, probado y deje registro de que ocurrió
- **C.** Ocultar el cambio para que las métricas del tutor sean continuas
- **D.** Mostrar una cadena vacía como pista

<details>
<summary>Ver respuesta</summary>

**Correcta: B.** Sin registro, el equipo puede creer que evalúa un tutor de IA que la mitad de las veces no intervino. Reintentar sin tope convierte un fallo persistente en gasto y en espera.

📖 Repasa: [B15C03 · Integración de agentes y laboratorios](B15C03-integracion-de-agentes-y-laboratorios.md)

</details>

## 9. Cortar el bucle

Un agente puede volver a llamar al modelo cuando no le gusta su propia respuesta. ¿Cómo se acota el número de llamadas?

- **A.** Escribiendo en el prompt «no insistas demasiado»
- **B.** Pidiéndole al modelo que cuente sus intentos y se detenga, informando cada vez cuántos lleva
- **C.** Con un límite impuesto por código determinista, fuera del modelo
- **D.** Revisando la factura a fin de mes

<details>
<summary>Ver respuesta</summary>

**Correcta: C.** Un límite de pasos es una cota dura que no depende de que el modelo coopere. Pedírselo al propio modelo es tentador, pero deja el control dentro de lo que se quería controlar.

📖 Repasa: [B15C03 · Integración de agentes y laboratorios](B15C03-integracion-de-agentes-y-laboratorios.md)

</details>

## 10. Probar sin red

Quieres comprobar qué hace tu sistema cuando el proveedor devuelve un error. ¿Qué te lo permite de forma repetible en cualquier equipo?

- **A.** Un doble de prueba determinista que implemente el contrato y falle a voluntad
- **B.** Llamar al servicio real hasta que ocurra un error
- **C.** Probar solo el camino feliz y vigilar en producción
- **D.** Preguntarle al modelo cómo se comportaría ante un fallo, y documentar lo que conteste

<details>
<summary>Ver respuesta</summary>

**Correcta: A.** El doble de prueba cumple el mismo contrato sin red y produce el fallo cuando lo necesitas. Esperar a que el servicio real falle no es una prueba repetible.

📖 Repasa: [B15C03 · Integración de agentes y laboratorios](B15C03-integracion-de-agentes-y-laboratorios.md)

</details>

## Cómo leer tu resultado

| Aciertos | Qué hacer |
|:--:|---|
| 9–10 | Pasa al bloque 16 y aplica auditoría, contrato y adaptador a un repositorio tuyo. |
| 6–8 | Repasa las clases falladas y escribe la prueba o la matriz que habría evitado cada error. |
| 0–5 | Vuelve a las tres clases en orden y rehaz sus laboratorios antes de integrar nada en un proyecto ajeno. |
