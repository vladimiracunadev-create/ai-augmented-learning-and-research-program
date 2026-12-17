# Proyecto C · Un manuscrito que resiste una auditoría

<!-- figura:inicio -->
![Mapa de la página: Proyecto C · Un manuscrito que resiste una auditoría](../assets/diagramas/paginas/proyectos--etapa-c.svg)
<!-- figura:fin -->

[← Anterior: Proyecto B](etapa-b.md) · [Índice](README.md) · [Siguiente: Proyecto D →](etapa-d.md)

**Etapa C · Integrar (bloques 10–16) · 30 horas orientativas, unas 5 semanas**

## Qué vas a construir

Un trabajo científico corto, de **2.500 a 4.000 palabras**, y la prueba de que se sostiene: cada afirmación tiene respaldo, los riesgos éticos están revisados, alguien lo atacó y tú respondiste.

Entregas:

1. Un manuscrito con introducción, método, resultados y discusión.
2. Una tabla de afirmaciones y evidencia.
3. Una ficha de ética y privacidad.
4. Una mirada desde otra disciplina, de una página.
5. Una revisión crítica recibida (o simulada) con tu respuesta punto por punto.

No necesitas que el resultado sea novedoso. Necesitas que un lector sepa qué hiciste, qué encontraste y hasta dónde creerte.

## Antes de empezar

- [B11C01 · Escritura científica](../curriculum/11-publicacion-cientifica/B11C01-escritura-cientifica.md)
- [B11C03 · Revisión por pares y respuesta](../curriculum/11-publicacion-cientifica/B11C03-revision-por-pares-y-respuesta.md)
- [B11C04 · Figuras y tablas científicas](../curriculum/11-publicacion-cientifica/B11C04-figuras-y-tablas-cientificas.md)
- [B11C05 · Resultados nulos y negativos](../curriculum/11-publicacion-cientifica/B11C05-resultados-nulos-y-negativos.md)
- [B12C02 · Traducción entre disciplinas](../curriculum/12-investigacion-interdisciplinaria/B12C02-traduccion-entre-disciplinas.md)
- [B14C01 · Integridad, autoría y datos](../curriculum/14-etica-seguridad-y-gobernanza/B14C01-integridad-autoria-y-datos.md)
- [B14C02 · Privacidad, permisos y seguridad](../curriculum/14-etica-seguridad-y-gobernanza/B14C02-privacidad-permisos-y-seguridad.md)
- [B16C03 · Auditoría final y evolución](../curriculum/16-validacion-del-programa/B16C03-auditoria-final-y-evolucion.md)

**Qué reutilizas:** el protocolo, las fuentes, los datos y el informe del [Proyecto B](etapa-b.md). **Si empiezas aquí**, sirve cualquier trabajo tuyo con un método descriptible (un informe de curso, un análisis de datos abiertos) o el [laboratorio de datos sintéticos](../labs/README.md); dedica 6 horas adicionales a reconstruir método y fuentes.

## Pasos

1. **Escribe la tabla de afirmaciones antes que el texto** (3 h). Entre 6 y 12 afirmaciones que quieres hacer, cada una con su evidencia. Si una no tiene evidencia, se borra o se convierte en pregunta. [EVIDENCE.md](../templates/EVIDENCE.md) te da una base.
2. **Prepara figuras y tablas** (4 h). Máximo tres. Cada una debe entenderse leyendo solo su título, ejes y nota.
3. **Redacta método y resultados** (7 h), en ese orden. Incluye desviaciones del plan y resultados que no esperabas. Puedes partir de [MANUSCRIPT.md](../templates/MANUSCRIPT.md).
4. **Redacta introducción y discusión** (6 h). La introducción termina en tu pregunta. La discusión tiene al menos una explicación rival y una sección de límites.
5. **Pide la mirada de otro campo** (2 h). Elige una disciplina vecina y responde por escrito: ¿qué llamaría distinto?, ¿qué variable echaría en falta?, ¿qué estándar de prueba exigiría? Comprueba tus respuestas contra al menos dos fuentes de ese campo.
6. **Completa la ficha de ética** (2 h). Origen y permisos de los datos, riesgo de reidentificación, conflictos de interés y uso de IA. Si hubo participantes, el consentimiento tiene que existir antes de recoger nada; no se regulariza después.
7. **Somételo a revisión** (3 h). Pásalo a una persona dispuesta a criticar. Si no hay nadie, espera cinco días y revísalo tú con la rúbrica. Puedes pedir objeciones adicionales a un asistente de IA con texto que no contenga datos personales, y verificar cada una.
8. **Responde y corrige** (3 h), con [PEER-RESPONSE.md](../templates/PEER-RESPONSE.md). Para cada objeción: aceptada con cambio, aceptada como límite o rechazada con motivo. Conserva la versión anterior.

## Plantilla para copiar

```markdown
# <Título que dice qué se hizo y sobre qué>

Versión: ___ · Fecha: ___ · Estado: borrador, sin revisión editorial

## Resumen (150–250 palabras)
## 1. Introducción
## 2. Método
## 3. Resultados
## 4. Discusión
### Explicaciones rivales
### Límites
## Referencias
## Declaraciones
- Datos y materiales:
- Conflictos de interés:
- Uso de IA:

---

# Anexo 1 · Afirmaciones y evidencia
| N.º | Afirmación | Evidencia (tabla, figura, fuente) | Fuerza | ¿Qué la tumbaría? |
|---:|---|---|---|---|

# Anexo 2 · Ética y privacidad
- Origen de los datos:
- Licencia o consentimiento:
- ¿Puede identificarse a alguien combinando columnas?:
- Qué no voy a publicar y por qué:

# Anexo 3 · Mirada desde <disciplina>
- Lo llamaría:
- Echaría en falta:
- Exigiría:
- Fuentes consultadas:

# Anexo 4 · Respuesta a la revisión
| Objeción | Decisión | Cambio realizado o motivo | Dónde |
|---|---|---|---|
```

## Ejemplo de entrega resuelta a medias

> **Ejemplo ficticio.** Continúa el estudio inventado del Proyecto B; ninguna cifra es real.

**Título:** Horario de estudio y ejercicios resueltos por hora: un registro personal de ocho semanas.

| N.º | Afirmación | Evidencia | Fuerza | ¿Qué la tumbaría? |
|---:|---|---|---|---|
| 1 | La mediana fue mayor por la mañana | Tabla 1: 6,1 frente a 5,4 | Descriptiva | Un error de registro del horario |
| 2 | La diferencia no alcanzó el umbral fijado | Protocolo del 10 de abril y Tabla 1 | Directa | Nada dentro de este estudio |
| 3 | Estudiar de mañana mejora el rendimiento | **Ninguna suficiente** | Se elimina | Se reescribe como pregunta para un diseño con horario asignado al azar |

| Objeción | Decisión | Cambio o motivo | Dónde |
|---|---|---|---|
| «La dificultad subió con las semanas» | Aceptada con cambio | Añado el resultado separado por mitades del periodo | Resultados, Tabla 2 |
| «Con una persona no se puede concluir nada» | *decide tú y justifica* | | |

## Lista de comprobación

- [ ] Toda afirmación del resumen aparece sostenida en resultados.
- [ ] El método permite repetir lo que hice.
- [ ] Figuras y tablas se entienden sin el texto.
- [ ] Hay al menos una explicación rival desarrollada.
- [ ] Los resultados desfavorables siguen en el manuscrito.
- [ ] Comprobé cada referencia en su fuente.
- [ ] Ningún dato permite identificar a terceros.
- [ ] Respondí todas las objeciones, incluidas las que rechazo.
- [ ] Declaré el uso de IA.

## Rúbrica

| Criterio | Inicial | Logrado | Sólido |
|---|---|---|---|
| Argumento | El lector no puede decir cuál es la pregunta | Pregunta, método y conclusión se corresponden | Un lector ajeno resume el aporte en dos frases y coincide contigo |
| Evidencia | Hay afirmaciones sin respaldo | Cada afirmación central remite a su evidencia | La fuerza del verbo cambia según la fuerza de la evidencia |
| Ética | Se menciona de pasada | Ficha completa con permisos y riesgos | Identifica un riesgo concreto y muestra qué se modificó para reducirlo |
| Respuesta crítica | Corrige solo forma | Responde cada objeción con decisión y lugar | Al menos una objeción cambió una conclusión o motivó un análisis nuevo |

## Errores frecuentes

- **Empezar por la introducción** y ajustar después los resultados para que encajen.
- **Escribir una discusión que repite los resultados** con adjetivos.
- **Usar la mirada interdisciplinaria como adorno.** Si no cambia ni una pregunta, elige otro campo.
- **Suponer que quitar los nombres anonimiza.** Edad, comuna y ocupación juntas pueden bastar para identificar a alguien.
- **Dejar que la IA reescriba hasta no reconocer tus afirmaciones.** Revisa la tabla de afirmaciones después de cada pasada.

## Si no tienes datos o equipo

Escribe un **artículo de revisión breve**: toma 12–15 fuentes sobre una pregunta, sintetízalas con un criterio explícito de inclusión y trata la búsqueda como tu método; [B12C04](../curriculum/12-investigacion-interdisciplinaria/B12C04-sintesis-de-evidencia-entre-disciplinas.md) te ayuda. No la llames revisión sistemática si no cumpliste ese procedimiento. Si nadie puede revisarte, usa la revisión en diferido del paso 7 y declárala como autorrevisión.

## Qué guardas para después

Una carpeta `portafolio/c-manuscrito/` con la versión revisada, la anterior y los cuatro anexos. El [Proyecto E](etapa-e.md) lo convertirá en un paquete de envío; el [Proyecto D](etapa-d.md) lo usará para decidir qué camino formativo te conviene.

---

[← Anterior: Proyecto B](etapa-b.md) · [Índice](README.md) · [Siguiente: Proyecto D →](etapa-d.md)
