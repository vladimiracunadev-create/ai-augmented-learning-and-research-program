# Proyecto F · Mi investigación, reproducible y defendida

<!-- figura:inicio -->
![Mapa de la página: Proyecto F · Mi investigación, reproducible y defendida](../assets/diagramas/paginas/proyectos--etapa-f.svg)
<!-- figura:fin -->

[← Anterior: Proyecto E](etapa-e.md) · [Índice](README.md) · [Siguiente: armar el portafolio →](README.md#cómo-armar-el-portafolio)

**Etapa F · Proyectarse (bloques 26–30) · 40 horas orientativas, unas 7 semanas**

## Qué vas a construir

El cierre del recorrido: **un expediente de investigación que otra persona puede abrir, ejecutar y cuestionar sin que tú estés al lado**, más una ruta para lo que viene.

Entregas:

1. Una auditoría crítica de tu propio trabajo, con criterios de metaciencia.
2. Un paquete reproducible: protocolo, datos o instrucciones para obtenerlos, análisis e informe.
3. Un acta de reproducción: qué pasó al rehacerlo desde cero.
4. Una ficha de autoría, licencias, uso de IA y procedimiento de corrección.
5. Una defensa grabada o escrita y una ruta de evolución a doce meses.

Terminarlo significa que completaste un trabajo de formación con evidencia. No equivale a un grado, una acreditación ni una revisión por pares.

## Antes de empezar

- [B26C04 · Prácticas cuestionables de investigación](../curriculum/26-metaciencia-y-transformacion-del-sistema-academico/B26C04-practicas-cuestionables-de-investigacion.md)
- [B27C01 · Protocolo, datos y análisis reproducible](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C01-protocolo-datos-y-analisis-reproducible.md)
- [B27C03 · Empaquetado y depósito preparado](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C03-empaquetado-y-deposito-preparado.md)
- [B28C02 · Agentes revisores y adversariales](../curriculum/28-agentes-de-investigacion-revision-y-publicacion/B28C02-agentes-revisores-y-adversariales.md)
- [B29C01 · Autoría y roles de contribución](../curriculum/29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C01-autoria-y-roles-de-contribucion.md)
- [B29C02 · Licencias, derechos, privacidad y permisos](../curriculum/29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C02-licencias-derechos-privacidad-y-permisos.md)
- [B29C04 · Retractaciones y corrección del registro](../curriculum/29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/B29C04-retractaciones-y-correccion-del-registro.md)
- [B30C03 · Proyecto final: una investigación y una ruta de evolución](../curriculum/30-nuevos-paradigmas-de-formacion-e-investigacion/B30C03-proyecto-final-una-investigacion-y-una-ruta-de-evolucion.md)

**Qué reutilizas:** datos y análisis del [Proyecto B](etapa-b.md), manuscrito del [C](etapa-c.md), plan del [D](etapa-d.md) y paquete del [E](etapa-e.md). **Si empiezas aquí**, toma un análisis tuyo ya hecho o replica uno ajeno con datos abiertos siguiendo [B27C05](../curriculum/27-laboratorio-autonomo-de-produccion-cientifica/B27C05-replicar-un-paper-ajeno.md); calcula unas 15 horas adicionales.

## Pasos

1. **Audita tu trabajo como si fuera de otro** (6 h). Enumera las decisiones que tomaste después de ver los datos: exclusiones, variables, cortes, análisis descartados. Para cada una, escribe si podría haber fabricado el resultado.
2. **Haz un análisis de sensibilidad** (6 h). Elige las dos decisiones más dudosas, repite el análisis con la alternativa razonable y reporta ambas versiones, cambie o no la conclusión.
3. **Ordena el paquete** (8 h). Un README que diga qué es y cómo se corre, datos originales separados de los derivados, el análisis de principio a fin y las versiones de las herramientas. Git es gratuito y te ayuda con el historial ([B07C06](../curriculum/07-laboratorios/B07C06-control-de-versiones-para-investigacion.md)); una carpeta bien ordenada con fechas también sirve.
4. **Rehazlo desde cero** (5 h). En una carpeta vacía, o en otro computador, sigue solo tu README. Anota cada punto en que tuviste que recordar algo que no estaba escrito. Corrige el README y vuelve a intentarlo.
5. **Cierra autoría, licencias y permisos** (3 h). Quién hizo qué, qué parte hizo o asistió la IA, qué se puede compartir y bajo qué licencia. Lo que tenga datos personales o derechos ajenos queda fuera del paquete público.
6. **Escribe el procedimiento de corrección** (2 h). Si mañana encuentras un error en una cifra central, ¿qué haces, a quién avisas y cómo queda registrado?
7. **Defiende** (6 h). Diez minutos de exposición y diez preguntas, ante una persona o por escrito. Incluye obligatoriamente: «¿cuál es la mejor razón para no creerte?» y «¿qué parte no podrías haber hecho sin IA?». Puedes usar [DEFENSE.md](../templates/DEFENSE.md).
8. **Traza la ruta de evolución** (4 h). Revisa el plan del Proyecto D: qué se mantiene, qué cae, cuál es tu siguiente pregunta y cuál es el primer paso de la próxima semana.

## Plantilla para copiar

```markdown
# Expediente final: <título>

## 0. Cómo abrir esto
- Qué encontrará quien lo lea:
- Cómo reproducir el resultado principal, en N pasos:
- Herramientas y versiones:
- Tiempo aproximado de reproducción:

## 1. Auditoría
| Decisión tomada tras ver datos | ¿Podría fabricar el resultado? | Qué hice al respecto |
|---|---|---|

## 2. Sensibilidad
| Análisis | Resultado | ¿Cambia la conclusión? |
|---|---|---|
| Original | | |
| Alternativa 1 | | |
| Alternativa 2 | | |

## 3. Acta de reproducción
- Fecha, lugar y equipo:
- ¿Obtuve las mismas cifras?:
- Puntos donde me atasqué:
- Correcciones al README:

## 4. Autoría y permisos
- Roles:
- Uso de IA y cómo lo verifiqué:
- Licencia de texto / código / datos:
- Qué no se comparte y por qué:

## 5. Si encuentro un error
- Cómo lo registro:
- A quién aviso:
- Cómo identifico la versión corregida:

## 6. Defensa
- Mejor razón para no creerme:
- Qué no podría haber hecho sin IA:

## 7. Ruta de evolución
- Siguiente pregunta:
- A 1 mes / 6 meses / 12 meses:
- Primer paso, con fecha:
```

## Ejemplo de entrega resuelta a medias

> **Ejemplo ficticio.** Cierra el estudio inventado de los ejemplos anteriores. Todas las cifras son inventadas.

| Decisión tomada tras ver datos | ¿Podría fabricar el resultado? | Qué hice |
|---|---|---|
| Fijé el corte «mañana» antes de las 13:00 | Sí; el corte mueve sesiones de grupo | Repetí con corte a las 12:00 |
| Excluí una semana en que estuve enfermo | *evalúa tú* | |

| Análisis | Diferencia de medianas | ¿Cambia la conclusión? |
|---|---:|---|
| Original (corte 13:00) | 0,7 | No alcanza el umbral de 1 |
| Corte 12:00 | 1,1 | **Sí lo cruza.** La conclusión depende del corte, y así se reporta |
| Con la semana excluida dentro | *calcula tú* | |

**Acta de reproducción:** obtuve las mismas cifras en el segundo intento. En el primero faltaba decir que la hoja usaba coma decimal. Añadí esa línea al README.

## Lista de comprobación

- [ ] Alguien que no soy yo, o yo desde una carpeta vacía, reprodujo el resultado principal.
- [ ] Están listadas las decisiones tomadas después de ver los datos.
- [ ] Reporté los análisis de sensibilidad, incluidos los que me perjudican.
- [ ] El paquete público no contiene datos personales, contraseñas ni material sin permiso.
- [ ] Texto, código y datos tienen licencia o restricción declarada.
- [ ] El uso de IA está descrito junto con su verificación.
- [ ] Existe un procedimiento de corrección.
- [ ] Respondí la pregunta sobre la mejor razón para no creerme.
- [ ] La ruta de evolución tiene un primer paso con fecha.

## Rúbrica

| Criterio | Inicial | Logrado | Sólido |
|---|---|---|---|
| Autocrítica | Límites genéricos | Lista decisiones flexibles y su riesgo | Encontró una decisión que afecta la conclusión y ajustó lo que afirma |
| Reproducibilidad | Solo funciona en su memoria | Se rehace desde cero siguiendo el README | Otra persona lo rehace sin preguntarle nada |
| Responsabilidad | Autoría y licencias sin tratar | Roles, permisos y uso de IA documentados | Incluye procedimiento de corrección probado con un error simulado |
| Defensa y futuro | Resume el informe | Responde objeciones con su evidencia | Deriva la siguiente pregunta de un límite concreto del trabajo |

## Errores frecuentes

- **Empaquetar al final de un tirón.** Haz la primera reproducción desde cero antes de pulir nada.
- **Creer que reproducible significa correcto.** Un análisis equivocado puede reproducirse a la perfección.
- **Ocultar la versión del análisis que cambia la conclusión.** Es probablemente el hallazgo más importante del expediente.
- **Dar a un agente de IA permiso para publicar o subir archivos.** Revisa [B28C03](../curriculum/28-agentes-de-investigacion-revision-y-publicacion/B28C03-seguridad-y-publicacion-supervisada.md): esa acción es tuya.
- **Publicar la carpeta entera** sin mirar qué hay dentro, incluido el historial de Git.

## Si no tienes datos o equipo

Haz una **replicación documental**: elige un artículo de acceso abierto, toma una tabla o figura e intenta rehacerla con lo que los autores publicaron. Si no se puede, el expediente documenta exactamente qué faltó, sin atribuir mala fe. Si no tienes segundo computador, usa otra cuenta de usuario o una carpeta vacía. Si no tienes público para la defensa, grábate y contesta las preguntas 48 horas después.

## Qué guardas al final

Una carpeta `portafolio/f-expediente-final/`. Con ella tienes las seis piezas: vuelve al [índice de proyectos](README.md#cómo-armar-el-portafolio) para montar la portada del portafolio y decidir qué parte muestras.

---

[← Anterior: Proyecto E](etapa-e.md) · [Índice](README.md) · [Siguiente: armar el portafolio →](README.md#cómo-armar-el-portafolio)
