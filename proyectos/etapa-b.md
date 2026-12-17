# Proyecto B · Mi primer estudio pequeño

<!-- figura:inicio -->
![Mapa de la página: Proyecto B · Mi primer estudio pequeño](../assets/diagramas/paginas/proyectos--etapa-b.svg)
<!-- figura:fin -->

[← Anterior: Proyecto A](etapa-a.md) · [Índice](README.md) · [Siguiente: Proyecto C →](etapa-c.md)

**Etapa B · Investigar (bloques 04–09) · 35 horas orientativas, unas 6 semanas**

## Qué vas a construir

Un estudio completo y deliberadamente chico: **una pregunta, unas pocas fuentes leídas de verdad, un conjunto de datos y un análisis que puedas repetir**. El objetivo es recorrer el ciclo entero una vez. Un resultado nulo o poco interesante sirve igual.

Entregas:

1. Un protocolo de dos páginas, fechado antes de mirar los datos.
2. Una matriz de 8–12 fuentes, todas abiertas y comprobadas por ti.
3. Los datos (o la instrucción para obtenerlos), con un diccionario de variables.
4. Un análisis descriptivo con una o dos figuras.
5. Un informe de resultados y límites de 2–3 páginas, y un registro del uso de IA.

## Antes de empezar

- [B04C01 · Preguntas, hipótesis y operacionalización](../curriculum/04-metodologia-cientifica/B04C01-preguntas-hipotesis-y-operacionalizacion.md)
- [B04C04 · Validez y amenazas a la inferencia](../curriculum/04-metodologia-cientifica/B04C04-validez-y-amenazas-a-la-inferencia.md)
- [B05C04 · Alucinaciones y citas fabricadas](../curriculum/05-agentes-e-ia/B05C04-alucinaciones-y-citas-fabricadas.md)
- [B06C01 · Búsqueda bibliográfica y fuentes](../curriculum/06-motor-de-conocimiento/B06C01-busqueda-bibliografica-y-fuentes.md)
- [B06C05 · Cómo leer un artículo científico](../curriculum/06-motor-de-conocimiento/B06C05-como-leer-un-articulo-cientifico.md)
- [B07C02 · Estadística descriptiva e incertidumbre](../curriculum/07-laboratorios/B07C02-estadistica-descriptiva-e-incertidumbre.md)
- [B07C04 · Limpieza y documentación de datos](../curriculum/07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md)
- [B09C03 · Agencia humana y límites de ayuda](../curriculum/09-independencia-cognitiva/B09C03-agencia-humana-y-limites-de-ayuda.md)

**Qué reutilizas:** del [Proyecto A](etapa-a.md), la bitácora y, si te interesa, el tema. **Si empiezas aquí**, abre una bitácora nueva con fecha, tarea, tiempo y decisión tomada; no te falta nada más.

## Pasos

1. **Formula la pregunta** (3 h). Escribe cinco candidatas y quédate con la que puedas responder en seis semanas con datos públicos, propios o simulados. Define población, variables y qué resultado te haría cambiar de opinión.
2. **Busca y lee** (8 h). Documenta buscadores, cadenas y fechas; el [directorio de revistas y webs](../docs/REVISTAS-Y-WEBS.md) te orienta. De cada fuente anota qué encontró, cómo y con qué límite. Puedes partir de [LITERATURE.md](../templates/LITERATURE.md).
3. **Escribe y congela el protocolo** (3 h), con [PROTOCOL.md](../templates/PROTOCOL.md) como guía. Incluye el análisis previsto y dos amenazas a la inferencia. Ponle fecha y no lo sobrescribas: los cambios se añaden al final.
4. **Consigue los datos** (4 h). Opciones seguras: un conjunto abierto cuya licencia permita tu uso, registros sobre ti mismo o mediciones de objetos, textos o fenómenos. No recojas datos personales de terceros sin consentimiento informado.
5. **Límpialos y documenta** (4 h). Conserva el archivo original intacto. Cada exclusión o transformación queda escrita con su motivo y el número de filas afectadas.
6. **Analiza** (6 h). Una hoja de cálculo libre, como LibreOffice Calc, es suficiente. Haz primero lo que prometió el protocolo y rotula aparte todo lo que se te ocurrió después.
7. **Escribe resultados y límites** (4 h). Para cada afirmación, señala la tabla, figura o fuente que la sostiene.
8. **Defiéndelo sin ayuda** (3 h). Explícalo en voz alta en cinco minutos, grábate y contesta por escrito cinco preguntas difíciles, con [DEFENSE.md](../templates/DEFENSE.md) como apoyo. Completa la declaración de uso de IA con [AI-DISCLOSURE.md](../templates/AI-DISCLOSURE.md).

## Plantilla para copiar

```markdown
# Estudio: <título provisional>

## Protocolo (fechado el ____, antes de mirar los datos)
- Pregunta:
- Hipótesis o expectativa:
- Qué resultado me haría abandonarla:
- Unidad de análisis y población:
- Variables y cómo se miden:
- Origen de los datos, licencia o consentimiento:
- Análisis previsto:
- Dos amenazas a la inferencia:

## Fuentes
| Referencia | DOI o URL | Leí (todo / secciones) | Qué aporta | Límite | Comprobada el |
|---|---|---|---|---|---|

## Diccionario de datos
| Variable | Significado | Unidad | Valores posibles | Faltantes |
|---|---|---|---|---|

## Decisiones de limpieza
| Fecha | Decisión | Motivo | Filas afectadas |
|---|---|---|---:|

## Resultados
- Previstos en el protocolo:
- Exploratorios (pensados después):

## Límites y siguiente paso

## Desviaciones del protocolo

## Uso de IA
```

## Ejemplo de entrega resuelta a medias

> **Ejemplo ficticio.** El estudio, los datos y los resultados son inventados. No hay referencias reales porque no describe una búsqueda real.

**Pregunta:** en mis propios registros de ocho semanas, ¿resuelvo más ejercicios correctos por hora en sesiones de mañana que de noche?

**Expectativa:** más por la mañana. Abandono la idea si la diferencia de medianas es menor de 1 ejercicio por hora o si va en sentido contrario.

**Amenazas:** (1) elijo cuándo estudiar, así que puedo estudiar de mañana cuando ya estoy descansado; (2) los ejercicios se vuelven más difíciles con las semanas.

| Fecha | Decisión | Motivo | Filas afectadas |
|---|---|---|---:|
| 12 de mayo | Excluir sesiones de menos de 15 min | La tasa por hora se dispara con denominadores pequeños | 3 de 41 |

**Resultado previsto:** mediana de 6,1 ejercicios por hora en 20 sesiones de mañana y 5,4 en 18 de noche. La diferencia (0,7) no alcanza el umbral fijado.

**Límites:** *completa tú. ¿Qué puedes decir sobre otras personas?, ¿qué diseño reduciría la amenaza 1?*

## Lista de comprobación

- [ ] El protocolo tiene fecha anterior al análisis.
- [ ] Abrí cada fuente citada y comprobé autor, título y DOI o URL.
- [ ] El archivo de datos original está intacto.
- [ ] Tengo derecho a usar los datos y no expongo a ninguna persona.
- [ ] Otra persona podría rehacer mi análisis con lo que entrego.
- [ ] Lo exploratorio está rotulado como tal.
- [ ] Ninguna frase afirma causalidad que el diseño no permita.
- [ ] Puedo explicar el estudio sin leer y sin IA.

## Rúbrica

| Criterio | Inicial | Logrado | Sólido |
|---|---|---|---|
| Pregunta | Tema amplio o imposible de contradecir | Variables definidas y contestable con los datos | Incluye de antemano el resultado que haría cambiar de opinión |
| Fuentes | Citas sin abrir o sin localizador | 8 o más fuentes comprobadas | La matriz contrasta fuentes que discrepan |
| Trazabilidad | Solo se ve el resultado final | Datos, diccionario y decisiones documentadas | Una tercera persona reproduce una cifra siguiendo el material |
| Inferencia | Conclusiones más fuertes que el diseño | Límites explícitos | Cada límite viene con un diseño que lo reduciría |

## Errores frecuentes

- **Mirar los datos y después escribir la hipótesis.** Si ya pasó, no lo escondas: llama exploratorio al estudio.
- **Aceptar referencias propuestas por un modelo.** Ninguna entra en la matriz hasta que la abras.
- **Elegir una pregunta causal con datos observacionales** y redactarla con «provoca».
- **Limpiar sobre el archivo original.** Luego no hay forma de auditar qué hiciste.
- **Alargar la recolección hasta que salga algo.** Fija en el protocolo cuándo paras.

## Si no tienes datos o equipo

Tienes tres rutas. **Datos sintéticos:** usa el [laboratorio del repositorio](../labs/README.md) y declara que ningún hallazgo dice algo sobre el mundo. **Simulación:** genera los datos tú, con reglas escritas, siguiendo [B07C03](../curriculum/07-laboratorios/B07C03-simulacion-y-experimentos-controlados.md). **Documentos:** codifica 30 textos públicos (resúmenes, noticias, normas) con un libro de códigos propio. Si no tienes quien te pregunte en la defensa, escribe las objeciones, espera dos días y respóndelas en frío.

## Qué guardas para después

Una carpeta `portafolio/b-primer-estudio/` con protocolo, fuentes, datos, análisis e informe. El informe es la materia prima del [Proyecto C](etapa-c.md), donde lo convertirás en un trabajo escrito y auditado.

---

[← Anterior: Proyecto A](etapa-a.md) · [Índice](README.md) · [Siguiente: Proyecto C →](etapa-c.md)
