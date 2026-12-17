# Etapa F · El envío y lo que sigue

<!-- figura:inicio -->
![Mapa de la página: Etapa F · El envío y lo que sigue](../assets/diagramas/paginas/caso--etapa-f.svg)
<!-- figura:fin -->

[← Etapa E](etapa-e.md) · [Índice del caso](README.md) · Siguiente →

Agosto a diciembre de 2026. Falta convertir una ponencia defendida en un artículo enviado, sin hacerle trampa al resultado en el último tramo. Y falta decidir qué viene después.

## Bloque 26 · Metaciencia y transformación del sistema académico

En agosto de 2026, mientras amplía el texto a 4.000 palabras, Ximena encuentra algo. Si mira solo las 30 preguntas de alternativas, la diferencia sube a 5,6 puntos. Por encima de su umbral. Podría escribir que «el efecto se observa en ítems de reconocimiento», mover las preguntas breves a un apéndice y tener un paper bastante más feliz.

No inventaría ni un dato. Cada número sería verdadero.

**La decisión difícil.** Esta es la parte que no esperaba: la tentación no se siente como fraude. Se siente como haber entendido mejor sus datos. Lo que la frena es mecánico. Abre el preregistro del 28 de julio de 2025 y lee la línea del resultado principal: 40 ítems, 20 por condición. Ella la escribió cuando no sabía qué le iba a convenir.

**El error que evita.** Cambiar el resultado principal después de verlo y contar la historia como si esa hubiera sido la pregunta. Tampoco cae en el error opuesto, que sería esconder el hallazgo por pudor: puede informarse, rotulado como lo que es.

Se pregunta además cuántos de los efectos grandes que leyó en abril de 2025 pasaron por una tarde como esta, y cuántos estudios de aula con 1 punto de diferencia están en un cajón. Su resultado modesto, publicado entero, es un dato que a ese sistema le falta.

**Lo que produce.** La separación explícita, en el manuscrito:

```text
4.1 Análisis confirmatorio (preregistrado el 28-07-2025)
Diferencia en la prueba completa de 40 ítems: 4,2 puntos porcentuales
(IC 95 %: 1,1 a 7,3; n = 97). Este es el resultado del estudio.

4.3 Análisis exploratorio (no preregistrado)
Restringiendo a los 30 ítems de alternativas, la diferencia observada
fue de 5,6 puntos. Decidimos hacer esta comparación después de conocer
los datos y es una entre varias posibles. No la interpretamos como
evidencia de un efecto mayor; podría motivar un estudio futuro.
```

Se lo manda a Paula con un mensaje de una línea: «Hoy casi hago trampa». Paula contesta: «Para eso lo registramos».

**Para estudiarlo:** [B26C04 · Prácticas cuestionables de investigación](../curriculum/26-metaciencia-y-transformacion-del-sistema-academico/B26C04-practicas-cuestionables-de-investigacion.md) · [B26C01 · Estudio de la ciencia y reproducibilidad](../curriculum/26-metaciencia-y-transformacion-del-sistema-academico/B26C01-estudio-de-la-ciencia-y-reproducibilidad.md)

**Ahora tú (15 min):** lista cinco decisiones que podrías tomar *después* de ver tus datos y que cambiarían el resultado: exclusiones, subgrupos, cortes, variables. Marca cuáles ya están fijadas por escrito y fija hoy una de las que no.

## Bloque 27 · Laboratorio autónomo de producción científica

Septiembre de 2026. La revista pide materiales y código. Ximena hace la prueba que Tomás llama «la del desconocido»: le entrega el repositorio a Paula, en el computador de Paula, sin ayudarla, con una sola instrucción: «Llega al 4,2».

No llega. El script falla en la línea tres, porque busca un archivo en `C:\Users\Ximena\Escritorio`. Corregido eso, corre y devuelve 4,4. Tardan una tarde en encontrar por qué: en enero, Ximena había corregido a mano, en la planilla, dos puntajes mal digitados. La corrección era legítima y estaba hecha en un solo lugar donde nadie podía verla.

**La decisión difícil.** Lo rápido sería entregar la planilla ya corregida y decir que esos son los datos. Lo correcto es que la corrección exista como un paso: archivo crudo intacto, un archivo de enmiendas con fecha y motivo, y un script que aplica una cosa sobre la otra.

**El error que evita.** Subir los datos individuales para que la reproducción sea «completa». El consentimiento no lo permite. Publica código, materiales y un conjunto sintético con la misma estructura para que cualquiera pueda ejecutar el flujo, y declara cómo solicitar una verificación con los datos reales.

**Lo que produce.** Un README de reproducción que Paula logra seguir sola el 26 de septiembre:

```text
Para reproducir
1. uv sync
2. uv run python analisis/01_limpiar.py --entrada datos/sinteticos.csv
3. uv run python analisis/02_comparar.py

Con los datos reales (acceso restringido) el paso 3 debe devolver:
  n = 97 · diferencia = 4,2 pp · IC 95 % [1,1; 7,3]
Con los sintéticos, los números serán otros. Sirven para comprobar
que el flujo corre; no dicen nada sobre química.

Enmiendas a la digitación: analisis/enmiendas.csv
  2 registros, detectados el 08-01-2026 al cotejar con hojas en papel.
Desviaciones del protocolo: protocolo/desviaciones.md (D-01).
```

Antes de cerrar, coteja cada cifra del manuscrito contra la salida del script y cada referencia contra la fuente abierta. Encuentra un 1,0 donde debía decir 1,1.

**Para estudiarlo:** [B27C01 · Protocolo, datos y análisis reproducible](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C01-protocolo-datos-y-analisis-reproducible.md) · [B27C02 · Laboratorio de citas y fuentes verificables](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C02-laboratorio-de-citas-y-fuentes-verificables.md) · [B27C04 · Notebooks y pipelines reproducibles](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C04-notebooks-y-pipelines-reproducibles.md)

**Ahora tú (20 min):** pídele a alguien que reproduzca un solo número de tu trabajo (o hazlo tú en otro computador) usando únicamente lo que está escrito. No ayudes. Anota cada vez que tuvo que preguntarte algo: eso es lo que falta en tu README.

## Bloque 28 · Agentes de investigación, revisión y publicación

Octubre de 2026. Ximena ya sabe lo que cuesta una revisora dura y prefiere tenerla antes. Configura tres pasadas con asistentes de IA sobre el manuscrito, cada una con un encargo acotado: uno busca cifras que no coincidan entre resumen, texto y tablas; otro hace de revisor metodológico hostil; el tercero lista toda afirmación que no tenga fuente o dato detrás.

**Lo que funciona.** El primero encuentra que la discusión dice «96 estudiantes» en un párrafo. El tercero marca una frase sobre motivación de los alumnos que no se apoya en nada: era una impresión de Ximena que se coló. La borra.

**El error que evita.** El revisor hostil entrega once objeciones. Una es excelente: el manuscrito no comparaba a quienes rindieron con quienes faltaron, aunque el punto 6.3 del protocolo lo prometía. Otra exige citar un metaanálisis con autores, año y revista. Ximena lo busca. No existe. Si hubiera aplicado las once sugerencias en bloque, habría metido una referencia inventada en un artículo cuyo valor entero es ser confiable.

**La decisión difícil.** Un asistente le ofrece llenar por ella el formulario de la revista y enviar. Tiene acceso a su navegador, sería cómodo. Decide que ninguna acción irreversible la ejecuta un agente: enviar un manuscrito es firmar, y firma ella.

**Lo que produce.** La bitácora de revisión, con cada hallazgo y su destino:

| Hallazgo | Origen | Cómo lo verifiqué | Decisión |
|---|---|---|---|
| «96 estudiantes» en discusión | Agente de cifras | Tabla 1: 97 | Corregido |
| Frase sobre motivación sin evidencia | Agente de afirmaciones | No hay dato | Eliminada |
| Falta comparar ausentes y presentes | Revisor hostil | Protocolo, punto 6.3 | Agregada: los 21 ausentes tenían menor nota en el primer semestre (4,6 frente a 5,1) |
| Citar cierto metaanálisis | Revisor hostil | Búsqueda en tres bases: no existe | Rechazada |
| Enviar automáticamente | Asistente | -- | Rechazada |

La tercera fila importa: faltaron más los estudiantes con notas bajas. El resultado describe peor, justamente, a quienes más interesaba ayudar, y ahora el paper lo dice.

**Para estudiarlo:** [B28C02 · Agentes revisores y adversariales](../curriculum/28-agentes-de-investigacion-revision-y-publicacion/B28C02-agentes-revisores-y-adversariales.md) · [B28C03 · Seguridad y publicación supervisada](../curriculum/28-agentes-de-investigacion-revision-y-publicacion/B28C03-seguridad-y-publicacion-supervisada.md) · [B28C04 · Evaluación de agentes de investigación](../curriculum/28-agentes-de-investigacion-revision-y-publicacion/B28C04-evaluacion-de-agentes-de-investigacion.md)

**Ahora tú (15 min):** dale un texto tuyo a un asistente con el encargo «lista toda afirmación que no tenga evidencia detrás». Verifica cada hallazgo antes de tocar nada y arma la tabla de cuatro columnas. Cuenta cuántos aceptaste.

## Bloque 29 · Ética, propiedad intelectual y autoría científica con IA

Noviembre de 2026. Antes de enviar hay una conversación que Ximena venía postergando: quiénes firman.

Rodrigo ejecutó el estudio en dos secciones, corrigió la mitad de la validación de ítems y revisó el texto. Es autor. Paula dedicó horas reales, revisó el análisis y reprodujo el resultado, pero cuando Ximena le ofrece firmar, contesta que no participó en concebir ni escribir el trabajo y no quiere responder por partes que no conoce; acepta figurar en agradecimientos con su contribución descrita. Tomás, lo mismo. Carmen autorizó y custodió códigos, lo que no la hace autora.

**La decisión difícil.** El director del liceo insinúa que sería un lindo gesto que su nombre apareciera. No puso una hora en el estudio y decide sobre el horario de Ximena del próximo año. Ella le contesta por escrito, con la tabla de contribuciones adjunta, que la revista exige que cada firmante pueda responder por el trabajo, y le ofrece agradecer al liceo. Pasa una semana incómoda.

**El error que evita.** Omitir el uso de IA porque «fue poco» o, al revés, ponerla como colaboradora. Saca el registro que abrió en marzo de 2025 y escribe la declaración desde ahí, en veinte minutos.

**Lo que produce.** La página final del manuscrito:

```text
Contribuciones
Ximena Araya: conceptualización, metodología, investigación (2.º A y C),
análisis formal, software, redacción del borrador original.
Rodrigo Pizarro: investigación (2.º B y D), validación de instrumentos,
revisión y edición.

Agradecimientos
A Paula Neira, por la revisión del análisis y la reproducción del
resultado; a Tomás Lagos, por su asesoría; a Carmen Vidal y al liceo.
Todos autorizaron esta mención.

Uso de IA
Se usaron asistentes de IA para proponer términos de búsqueda, borradores
de ítems, código de análisis y revisión crítica del texto. Todo fue
verificado por los autores, que responden por el contenido. No se
ingresaron datos de estudiantes en servicios de IA.

Conflictos de interés: los autores eran profesores de los participantes.
Financiamiento: ninguno externo.
```

**Para estudiarlo:** [B29C01 · Autoría y roles de contribución](../curriculum/29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C01-autoria-y-roles-de-contribucion.md) · [B29C02 · Licencias, derechos, privacidad y permisos](../curriculum/29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C02-licencias-derechos-privacidad-y-permisos.md) · [B29C03 · Fraude científico, conflicto y corrección](../curriculum/29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C03-fraude-cientifico-conflicto-y-correccion.md)

**Ahora tú (15 min):** haz la lista de todas las personas y herramientas que han tocado tu proyecto. Para cada una: qué hizo, si es autor, agradecimiento o declaración, y si le has preguntado. Escribe tu párrafo de uso de IA.

## Bloque 30 · Nuevos paradigmas de formación e investigación

El viernes 4 de diciembre de 2026, a las 19:42, con Rodrigo sentado al lado y una bebida en vasos de plástico, Ximena aprieta «Enviar». Llega un acuse de recibo automático. Eso es todo lo que ha pasado. Puede ser rechazado sin ir a revisión, volver con cambios mayores o tardar ocho meses. Nadie le debe una aceptación.

Han pasado dos años y veinte días desde la página de tres columnas.

**La decisión difícil.** Qué hacer mientras tanto. La tentación es lanzarse a algo cinco veces más grande para aprovechar el impulso. Vuelve a la lista de «para después» y a las cosas que el propio estudio le dejó abiertas, y elige la que corrige su peor debilidad: repetirlo con suficientes secciones.

**El error que evita.** Cerrar contándose que demostró que las pruebas semanales funcionan. Lo que tiene es más preciso: en cuatro cursos de un liceo, sus estudiantes acertaron 4,2 puntos más en lo que practicaron, con un diseño que no permite descartar otras explicaciones, a un costo que ya conoce y con materiales que otro puede usar.

**Lo que produce.** La última página de la carpeta, su ruta de evolución:

```text
RUTA · 04-12-2026

Pendiente                  Qué aportaría          Con quién         Si sale mal
1. Réplica en 2027 con     Unidad de asignación   3 liceos; el      Se publica igual,
   16 secciones            suficiente             profesor de       con la estimación
                                                  Linares ya dijo   que salga
                                                  que sí
2. Segunda fecha domi-     Datos de quienes hoy   Orientación,      Se informa a quién
   ciliada a la clase      faltan, sobre todo     comité de ética   no alcanza
   para ausentes           con notas bajas
3. Ansiedad ante pruebas   Saber si hay un costo  Psicóloga; no     No se hace
                           que no estoy viendo    sin ella
4. Magíster                Formación y tiempo     Decidir en        Sigo investigando
                                                  marzo de 2027     desde el aula

Si la revista rechaza: leer los informes, corregir lo justo
y enviar a otra. Máximo un mes.
Si aparece un error después de publicar: avisar a la revista
antes de que me lo pregunten.
```

El lunes 7 tiene 2.º B a primera hora. Empieza la clase con seis preguntas, ocho minutos, sin nota. Esta vez a todos, en todos los temas.

**Para estudiarlo:** [B30C03 · Proyecto final: una investigación y una ruta de evolución](../curriculum/30-nuevos-paradigmas-de-formacion-e-investigacion/B30C03-proyecto-final-una-investigacion-y-una-ruta-de-evolucion.md) · [B30C02 · Investigación continua y capital intelectual](../curriculum/30-nuevos-paradigmas-de-formacion-e-investigacion/B30C02-investigacion-continua-y-capital-intelectual.md) · [B30C01 · Aprendizaje aumentado y polimatía responsable](../curriculum/30-nuevos-paradigmas-de-formacion-e-investigacion/B30C01-aprendizaje-aumentado-y-polimatia-responsable.md)

**Ahora tú (20 min):** escribe la ruta de evolución de tu propio proyecto: tres pendientes, cada uno con qué aportaría, con quién y qué harás si sale mal. Termina con la frase más fuerte que tu evidencia de hoy te permite decir, y ni una palabra más.

---

[← Etapa E](etapa-e.md) · [Índice del caso](README.md) · Siguiente →
