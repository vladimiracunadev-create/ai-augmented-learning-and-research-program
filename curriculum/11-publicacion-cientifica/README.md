<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 11 — Publicación científica

**AI-Augmented Learning and Research Program · 44 bloques · 209 clases · 788 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-209-7c5cff?style=flat-square)](../INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[📋 Clases](../INDEX.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Las clases del bloque 11, en orden](../../assets/diagramas/bloques/B11.svg)
<!-- figura:fin -->


[← Bloque 10 · Trayectorias avanzadas](../10-trayectorias-avanzadas/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 12 · Investigación interdisciplinaria →](../12-investigacion-interdisciplinaria/README.md)


## De qué trata

Un resultado que no sale de tu computador no puede ser criticado, usado ni corregido por nadie. Este bloque se ocupa de ese tramo: convertir un trabajo en algo que otras personas puedan entender, comprobar y discutir. Lo aborda en seis frentes: el texto, los materiales que permiten rehacer el análisis, el diálogo con quien revisa, las figuras y tablas, el caso incómodo en que la respuesta es que no funcionó y la presentación en vivo ante un público.

El bloque no enseña a conseguir que te acepten un artículo. Enseña a producir un informe cuyas afirmaciones coincidan con su evidencia, que es una condición anterior y que sirve igual para una revista, un informe institucional o un repositorio público. Ejercitar estas prácticas no equivale a publicar, y nada en el programa acredita ni garantiza aceptación en ningún medio. Las políticas editoriales, incluidas las referidas al uso de IA, cambian: compruébalas en su versión vigente.

## Por qué está en este lugar de la ruta

Viene después de [Trayectorias avanzadas](../10-trayectorias-avanzadas/README.md), donde se delimitan problemas, aportes y criterios de refutación. Sin esa materia prima, un bloque de publicación se vuelve un curso de estilo. Y precede a [Investigación interdisciplinaria](../12-investigacion-interdisciplinaria/README.md), porque comunicar con rigor a lectores de la propia área es el paso previo a hacerlo con personas que no comparten vocabulario ni estándares.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B11C01 — Escritura científica](B11C01-escritura-cientifica.md) | Comunicar método, resultado y límites | 3 | [Solución](../../solutions/B11C01.md) |
| [B11C02 — Replicación y artefactos abiertos](B11C02-replicacion-y-artefactos-abiertos.md) | Preparar una publicación reproducible | 3 | [Solución](../../solutions/B11C02.md) |
| [B11C03 — Revisión por pares y respuesta](B11C03-revision-por-pares-y-respuesta.md) | Incorporar críticas sin ocultar errores | 3 | [Solución](../../solutions/B11C03.md) |
| [B11C04 — Figuras y tablas científicas](B11C04-figuras-y-tablas-cientificas.md) | Componer figuras y tablas que se sostengan sin el texto | 4 | [Solución](../../solutions/B11C04.md) |
| [B11C05 — Resultados nulos y negativos](B11C05-resultados-nulos-y-negativos.md) | Informar lo que no funcionó con el mismo rigor | 4 | [Solución](../../solutions/B11C05.md) |
| [B11C06 — Presentar en un congreso: póster y ponencia](B11C06-presentar-en-un-congreso-poster-y-ponencia.md) | Comunicar una investigación en vivo, en un póster y en diez minutos | 4 | [Solución](../../solutions/B11C06.md) |

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B11C01 — Escritura científica

**Pregunta.** ¿Qué creerá una persona razonable después de leerte, y coincide con lo que tu evidencia autoriza? **Idea central.** Separar resultado de interpretación y calibrar cada verbo con el diseño. El ejemplo trabajado parte de una diferencia de 20 puntos en aprobación que desaparece por completo al separar a los estudiantes por rendimiento previo, y obliga a decidir cómo se escribe eso desde el título.

**Qué cuesta.** Renunciar al título vistoso y revisar lo que una herramienta de reescritura cambió sin avisar. **Con qué conecta.** Continúa la formulación del aporte de [B10C02](../10-trayectorias-avanzadas/B10C02-contribucion-de-investigacion-doctoral.md) y establece la estructura que reutilizan las clases que siguen.

### B11C02 — Replicación y artefactos abiertos

**Pregunta.** ¿Podría otra persona obtener tus números sin hablar contigo? **Idea central.** Un resultado es el extremo de una cadena: datos, limpieza, análisis, tablas, texto. Cada eslabón necesita un control, desde una huella criptográfica hasta una tolerancia declarada. La clase distingue reproducir de replicar e incluye un ejemplo ejecutable con la biblioteca estándar de Python.

**Qué cuesta.** Eliminar los pasos manuales que parecían triviales y decidir qué no puede abrirse por proteger a personas. **Con qué conecta.** Sostiene la promesa del apartado de métodos de B11C01 y es condición para que las figuras de B11C04 sean regenerables.

### B11C03 — Revisión por pares y respuesta

**Pregunta.** ¿Qué haces cuando una crítica tiene razón y te cuesta el resultado? **Idea central.** Atomizar el informe, clasificar cada observación por su efecto sobre las conclusiones y responder de manera trazable, incluyendo desacuerdos fundados y puntos que quedan pendientes. El caso central es un clasificador con 91 % de exactitud frente a una línea base que logra 88 % sin hacer nada.

**Qué cuesta.** Separar el tono del contenido y conceder en el artículo lo que se concedió en la carta. **Con qué conecta.** Aplica desde fuera los comparadores justos de B10C02 y conduce a B11C05 cuando el análisis adicional borra el efecto.

### B11C04 — Figuras y tablas científicas

**Pregunta.** Si alguien recibe tu figura sin el artículo, ¿qué entiende y qué concluye mal? **Idea central.** Escribir la comparación objetivo antes de elegir la forma, dejar ver la dispersión y usar el pie como contrato de lectura. El ejemplo presenta dos modalidades con idéntico promedio de 70 puntos: en una aprueban todos y en la otra, la mitad. Un gráfico de barras las haría indistinguibles.

**Qué cuesta.** Abandonar el gráfico por defecto y someter la figura a la prueba de diez segundos con un lector real. **Con qué conecta.** Extiende la calibración de B11C01 al plano visual y depende de la procedencia trabajada en B11C02.

### B11C05 — Resultados nulos y negativos

**Pregunta.** ¿Cuánto se aprendió cuando no se encontró lo que se buscaba? **Idea central.** «No significativo» puede querer decir cosas opuestas. La clase enseña a leer el intervalo frente a un mínimo relevante y a distinguir un resultado no concluyente, un fallo de implementación, un fallo de medición y una evidencia real contra un efecto relevante.

**Qué cuesta.** Escribir «no sabemos todavía» a quien financió el estudio y resistir el subgrupo que lo habría salvado. **Con qué conecta.** Cierra el criterio de refutación abierto en B10C02 y prepara la lectura de estudios imprecisos en [B12C04](../12-investigacion-interdisciplinaria/B12C04-sintesis-de-evidencia-entre-disciplinas.md).

### B11C06 — Presentar en un congreso: póster y ponencia

**Pregunta.** ¿Qué podrá repetir alguien que te escuchó diez minutos o se detuvo dos frente a tu póster? **Idea central.** La evidencia no cambia con el formato; cambian el orden, la cantidad y el canal. El ejemplo convierte el estudio no concluyente de B11C05 en un resumen de envío, un póster y un guion cronometrado, con las mismas cifras y el mismo límite.

**Qué cuesta.** Dejar fuera casi todo, ensayar en voz alta y comprobar un evento antes de pagarlo. **Con qué conecta.** Lleva al público las figuras de B11C04 y el resultado de B11C05, y se apoya en [B21C04](../21-ecosistema-mundial-de-publicacion-cientifica/B21C04-revistas-y-congresos-depredadores.md) para reconocer un congreso depredador.

## Al terminar podrás

- Redactar un informe cuyos verbos correspondan a su diseño.
- Preparar un paquete que un tercero ejecute y compare con resultados esperados.
- Responder una revisión punto por punto, incluidos desacuerdos y pendientes.
- Componer figuras y tablas autónomas, con escala íntegra e incertidumbre definida.
- Informar un resultado nulo sin convertirlo en ausencia ni en tendencia.
- Presentar una investigación en un póster y en una ponencia de diez minutos sin afirmar más que en el informe.

## El hilo entre las seis clases

Todas trabajan la misma distancia: la que puede abrirse entre lo que se hizo y lo que el lector creerá que se hizo. En B11C01 la distancia la abre un verbo; en B11C02, un paso no registrado; en B11C03, una métrica elegida para favorecer; en B11C04, un eje o un resumen; en B11C05, la frase con que se describe un intervalo; en B11C06, lo que se recorta para que quepa en diez minutos. En ninguna de ellas hace falta decir algo literalmente falso para engañar, y por eso cada clase termina con una comprobación hecha por otra persona o contra otro artefacto.

## Debates abiertos

**¿Cuánta apertura es exigible?** Abrir datos facilita la comprobación y puede exponer a personas. El acceso graduado es una respuesta, con costos de gestión que no todos los equipos pueden asumir.

**¿Qué debe declararse del uso de IA?** Hay acuerdo amplio en que la responsabilidad es de los autores y mucha menos uniformidad sobre qué grado de asistencia hay que informar y cómo.

**¿Vale la pena publicar todo resultado nulo?** La publicación selectiva distorsiona la literatura; inundarla con estudios imprecisos también tiene costos. El archivo estructurado es una vía intermedia.

## Cómo estudiar el bloque

Trabaja con un solo conjunto de resultados, propio o sintético, y hazlo pasar por las seis clases: escribe el manuscrito breve, empaqueta el análisis, pide una revisión, rehaz la figura principal, redacta la versión del informe que escribirías si el efecto hubiera sido nulo y preséntalo en póster y en diez minutos. El orden numérico funciona; si tienes prisa por un informe concreto, B11C04 y B11C05 pueden adelantarse después de B11C01.

Reserva a una persona para el final. Cuatro de las pruebas del bloque (ejecución por un tercero, opinión independiente, lectura de la figura y ensayo de la ponencia) no pueden hacerse solo.

## Para dar el bloque por cerrado

**Producto.** Un manuscrito breve versionado, con paquete reproducible, una figura y una tabla regenerables, carta de respuesta a una revisión, un apartado o informe de resultados nulos y un paquete de presentación con póster y guion cronometrado.

**Comprobaciones.**

- [ ] Título y resumen no afirman más que los resultados.
- [ ] Otra persona regeneró las cifras principales dentro de la tolerancia declarada.
- [ ] Cada observación de la revisión tiene estado y localización del cambio.
- [ ] La figura principal se entiende sin el texto.
- [ ] Están declarados todos los análisis realizados, incluidos los posteriores y los fallidos.
- [ ] Póster y ponencia dan las mismas cifras y el mismo límite que el manuscrito, y la ponencia cabe en diez minutos.
- [ ] Las referencias fueron abiertas y el uso de IA está declarado.

<!-- pie:inicio -->
---

<div align="center">

**Pregunta · intenta · contrasta · defiende · corrige**

**[Inicio](../../README.md)** · **[Índice](../INDEX.md)** · **[Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](../../docs/GLOSARIO.md)** · **[Fuentes](../../docs/FUENTES.md)** · **[Roadmap](../../docs/ROADMAP.md)** ·
**[Cambios](../../CHANGELOG.md)** · **[Contribuir](../../CONTRIBUTING.md)** · **[Seguridad](../../SECURITY.md)** ·
**[Soporte](../../SUPPORT.md)** · **[Licencias](../../LICENSING_AUDIT.md)**

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 🎓 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
