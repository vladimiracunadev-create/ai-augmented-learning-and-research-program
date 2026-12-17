<!-- cabecera:inicio -->
<div align="center">

# 🔬 Estándares de evidencia

**AI-Augmented Learning and Research Program · 44 bloques · 209 clases · 788 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-209-7c5cff?style=flat-square)](../curriculum/INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[📋 Clases](../curriculum/INDEX.md) ·
[🧭 Rutas](RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](README.md) ·
[📚 Fuentes](FUENTES.md) ·
[❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

[← README principal](../README.md) · [Metodología](METODOLOGIA.md) · [Fuentes](FUENTES.md)

Qué exige el programa antes de dar algo por sostenido, tanto en sus propios materiales como en los trabajos de quien estudia.

## Índice

- [La idea, desde cero](#la-idea-desde-cero)
- [Cuatro estados de una afirmación](#cuatro-estados-de-una-afirmación)
- [Jerarquía práctica de fuentes](#jerarquía-práctica-de-fuentes)
- [El diseño pone techo al verbo](#el-diseño-pone-techo-al-verbo)
- [Qué se exige a una referencia](#qué-se-exige-a-una-referencia)
- [Qué se exige a un resultado propio](#qué-se-exige-a-un-resultado-propio)
- [Cuánta evidencia es suficiente](#cuánta-evidencia-es-suficiente)
- [Ejemplo trabajado: auditar un párrafo](#ejemplo-trabajado-auditar-un-párrafo)
- [Qué se exige a los materiales de este repositorio](#qué-se-exige-a-los-materiales-de-este-repositorio)
- [Lo que ningún control automático garantiza](#lo-que-ningún-control-automático-garantiza)
- [Errores frecuentes](#errores-frecuentes)
- [Lista de control](#lista-de-control)
- [Fuentes verificadas](#fuentes-verificadas)

## La idea, desde cero

Lee estas dos frases:

> A. «Estudiar con tarjetas de preguntas mejora las notas».
> B. «En mi curso, las 14 personas que usaron tarjetas sacaron en promedio 0,6 puntos más en el control 2 que las 11 que no las usaron; cada quien eligió si usarlas». (Datos ficticios.)

A suena más importante y B vale más. En B sabes quiénes, cuántos, qué se midió y cuál es el problema: eligieron ellos, así que quizá ya eran mejores estudiantes. **Un estándar de evidencia es la disciplina de escribir B cuando lo que tienes es B**, y de no ascender a A sin haber hecho el trabajo que A requiere.

Toda afirmación que pase por este programa debe poder contestar cuatro preguntas: ¿qué se afirma exactamente?, ¿cómo se sabe?, ¿dónde se puede mirar?, ¿qué la haría falsa?

## Cuatro estados de una afirmación

| Estado | Significa | Cómo se escribe | Ejemplo | Qué la hace subir |
|---|---|---|---|---|
| Verificada | Alguien abrió la fuente o rehízo el cálculo y coincide | Afirmación + fuente + localizador | «El grupo `ia_directa` tiene 3 filas (`synthetic_learning.csv`, S04–S06)» | Ya está arriba; puede bajar si aparece un error |
| Atribuida | Una fuente identificable lo dice; no se ha cotejado el fondo | «Según…» | «Según la página de la revista, el plazo medio es de 8 semanas» (ficticio) | Cotejar con datos o con la fuente primaria |
| Hipotética | Es una conjetura, un supuesto o un dato de ejemplo | «Supongamos…», «datos ficticios» | «Supongamos que la ayuda inmediata reduce el esfuerzo de recuperación» | Diseñar una prueba que pueda salir mal |
| Desconocida | No hay respaldo suficiente | Se dice que no se sabe | «No encontré datos sobre abandono en esta modalidad» | Buscar, o dejar registrado que se buscó |

Una respuesta de un modelo de IA entra, por defecto, como **desconocida**. No porque suela ser falsa, sino porque la fluidez con la que está escrita no informa sobre su respaldo.

![Diagrama de estados de una afirmación: de desconocida a atribuida al identificar la fuente, de atribuida a verificada al cotejarla, con los estados hipotética y refutada o caducada](../assets/diagramas/docs/estandares-de-evidencia-estados.svg)

Relación con el laboratorio: `claims.csv` admite tres valores, `pending`, `verified` y `refuted`. Las afirmaciones atribuidas, hipotéticas o desconocidas permanecen en `pending` mientras no se cotejen; `refuted` es el destino de las que la comprobación desmintió. Ver [LABORATORIO-PAPERS.md](LABORATORIO-PAPERS.md).

## Jerarquía práctica de fuentes

1. El documento primario: el artículo, la norma, el conjunto de datos, el código.
2. Síntesis con método declarado: revisiones sistemáticas, informes técnicos con procedimiento.
3. Manuales y textos de referencia.
4. Páginas institucionales, para lo que la propia institución hace o exige, con fecha de consulta.
5. Divulgación y notas, para orientarse; no para sostener una afirmación central.

El orden depende de la pregunta. Para saber qué requisitos pide hoy una revista, su página de autores es la fuente primaria. Para saber si un tratamiento funciona, un único artículo primario puede pesar menos que una revisión sistemática bien hecha de veinte. Y «primario» no significa «correcto»: significa que es el lugar donde se puede comprobar.

## El diseño pone techo al verbo

La misma cifra permite decir cosas distintas según cómo se obtuvo. Esta es la fuente más común de afirmaciones infladas, porque nada en el número avisa.

![Cuatro diseños emparejados con el verbo máximo que sostienen: anécdota, encuesta, experimento aleatorizado y varios experimentos independientes](../assets/diagramas/docs/estandares-de-evidencia-diseno-y-verbo.svg)

| Lo que hiciste | Puedes escribir | No puedes escribir | Explicación rival típica |
|---|---|---|---|
| Lo viste en un caso | «Puede ocurrir» | «Suele ocurrir» | Seleccionaste el caso llamativo |
| Comparaste grupos que se formaron solos | «Se asocia con» | «Causa», «mejora» | Ya eran distintos antes |
| Mediste antes y después, sin grupo de control | «Aumentó durante el periodo» | «Aumentó gracias a» | Maduración, práctica con la prueba |
| Asignaste al azar en una muestra | «Produjo una diferencia en esta muestra, con esta incertidumbre» | «Funciona en general» | Contexto particular, azar |
| Varios equipos independientes lo encontraron | «Tiende a producir, en estas condiciones» | «Siempre» | Sesgo de publicación compartido |

Esta escalera es una simplificación didáctica. En salud existen sistemas formales para graduar la certeza de la evidencia, como GRADE (Guyatt et al., 2008), que consideran además riesgo de sesgo, inconsistencia, imprecisión y otros factores: un experimento mal ejecutado no sube de nivel por ser experimento.

## Qué se exige a una referencia

- [ ] Existe: el DOI resuelve o la página abre.
- [ ] Es la que se dice: título y autoría coinciden.
- [ ] Sostiene lo que se le atribuye: se leyó la sección pertinente.
- [ ] Tiene localizador: página, sección, tabla o figura cuando corresponda.
- [ ] Sigue vigente: sin retractación conocida; políticas y precios con fecha.

Que un DOI exista cumple solo las dos primeras casillas, y la segunda únicamente si se compararon título y autores.

![Escalera de cinco controles sobre una referencia: existe, es la que se dice, sostiene la afirmación, tiene localizador y sigue vigente, indicando cuáles puede hacer una máquina y cuáles una persona](../assets/diagramas/docs/estandares-de-evidencia-cinco-controles.svg)

El procedimiento concreto, con un DOI de ejemplo, está en [FUENTES.md](FUENTES.md#comprobar-un-doi-paso-a-paso).

## Qué se exige a un resultado propio

- Datos con procedencia y permiso.
- Procedimiento que otra persona pueda seguir.
- Cálculos rehechos desde los datos de origen.
- Limitaciones y explicaciones rivales por escrito.
- Declaración del uso de IA.

Cómo se ve cada exigencia cumplida e incumplida:

| Exigencia | No alcanza | Alcanza |
|---|---|---|
| Procedencia y permiso | «Datos de internet» | Origen, fecha de descarga, licencia, filtros aplicados |
| Procedimiento seguible | «Se limpiaron los datos» | Reglas de exclusión y cuántas filas quitó cada una |
| Cálculos rehechos | «El asistente calculó la media» | Script o fórmula que otra persona ejecuta y obtiene la misma media |
| Explicaciones rivales | «El estudio tiene limitaciones» | «Los usuarios de tarjetas eligieron usarlas; la motivación previa podría explicar la diferencia» |
| Declaración de IA | «Se usó IA» | Herramienta, fecha, tarea y cómo se verificó |

## Cuánta evidencia es suficiente

Depende de **qué pasa si la afirmación es falsa**. No se exige lo mismo para decidir qué libro leer esta semana que para recomendar un cambio en cómo se evalúa a 500 personas.

```mermaid
flowchart TD
    A[Tengo una afirmación] --> B{Si es falsa, ¿a quién perjudica?}
    B -->|Solo a mí y es reversible| C[Basta una fuente razonable, rotulada]
    B -->|A lectores o a un curso| D{¿La verifiqué en la fuente primaria?}
    D -->|No| E[Escribirla como atribuida o sacarla]
    D -->|Sí| F[Publicarla con localizador y límites]
    B -->|Salud, empleo, derechos o dinero de otros| G{¿Hay síntesis con método y revisión especializada?}
    G -->|No| H[No sostiene una recomendación; declarar lo desconocido]
    G -->|Sí| I[Recomendar acotado, con incertidumbre y revisión humana competente]
```

Dos advertencias ayudan a no convertir esto en un trámite. La primera: **un valor p pequeño no es por sí solo evidencia suficiente**; la declaración de la American Statistical Association (Wasserstein y Lazar, 2016) advierte que no mide la probabilidad de que la hipótesis sea verdadera ni el tamaño o la importancia del efecto. La segunda: **un resultado publicado puede no replicarse**; en el proyecto de la Open Science Collaboration (2015), que repitió 100 estudios de psicología, el 36 % de las réplicas obtuvo un resultado estadísticamente significativo, frente al 97 % de los originales. Ese dato es de ese conjunto de estudios y no se traslada sin más a otros campos.

## Ejemplo trabajado: auditar un párrafo

Párrafo recibido, **ficticio**:

> «La tutoría socrática con IA es superior. En nuestro piloto, los estudiantes rindieron 82 puntos sin ayuda frente a 69,67 con IA directa, lo que demuestra que preserva el aprendizaje».

1. **Descomponer.** (a) Hubo un piloto con estudiantes. (b) Las medias fueron 82 y 69,67. (c) La diferencia demuestra que preserva el aprendizaje. (d) La modalidad es superior.
2. **Buscar el origen.** Las cifras coinciden con `python run.py report datasets/synthetic_learning.csv`. Ese conjunto es sintético. (a) queda **refutada**: no hubo estudiantes.
3. **Rehacer el cálculo.** 82,00 − 69,67 = 12,33 puntos entre las medias autónomas. (b) queda **verificada**, como descripción de ese archivo.
4. **Revisar el verbo.** Aunque los datos fueran reales, con tres filas por grupo y sin asignación descrita, «demuestra» excede el diseño. (c) pasa a **hipotética**.
5. **Revisar la generalización.** Nada respalda «es superior» sin condiciones. (d) queda **desconocida**.
6. **Reescribir.** «En el conjunto sintético del repositorio, la media autónoma del grupo `ia_socratica` es 12,33 puntos mayor que la de `ia_directa` (82,00 frente a 69,67; n = 3 por grupo). Los datos son inventados con fines didácticos y no permiten concluir nada sobre modalidades de tutoría».

El párrafo final impresiona menos y es el único que podrías defender ante alguien que abra el archivo.

## Qué se exige a los materiales de este repositorio

- Los ejemplos numéricos usan datos ficticios y lo declaran.
- No se agregan referencias sin comprobar su existencia.
- Las afirmaciones sobre grados, políticas, convocatorias o precios llevan aviso de vigencia.
- Lo pendiente o no validado se declara en [alcance](ALCANCE.md) y [pruebas](PRUEBAS.md).

## Lo que ningún control automático garantiza

Los comandos `paper-audit` y `paper-checklist` comprueban que un registro esté **declarado**. No leen las fuentes ni juzgan si la afirmación es correcta. Esa parte es humana.

| Control automático | Puede dar verde aunque |
|---|---|
| `paper-audit` | El localizador apunte a una página que no dice eso |
| `paper-checklist` | La referencia escrita sea falsa |
| `paper-verify` | El manuscrito tenga un error desde antes de congelarlo |
| Un comprobador de enlaces | La página haya cambiado de contenido |
| Una consulta a Crossref | El artículo estudie otra población que la citada |

## Errores frecuentes

1. **Subir de estado por repetición.** Leer lo mismo en cinco sitios no lo verifica, sobre todo si los cinco copian de uno.
2. **Verificar la cifra y no la frase.** El número puede estar bien y el verbo, mal.
3. **Tratar la ausencia de evidencia como evidencia de ausencia.** «No encontré estudios» no equivale a «no hay efecto».
4. **Poner las limitaciones en un párrafo genérico.** Una limitación útil nombra la explicación rival concreta.
5. **Elegir el umbral después de ver el resultado.** Los criterios se fijan antes; el prerregistro existe para eso (Nosek et al., 2018).
6. **Aplicar el estándar solo a lo que contradice.** La afirmación que te gusta es la que más necesita auditoría.

## Lista de control

- [ ] Cada afirmación central tiene un estado explícito.
- [ ] Ningún verbo excede el diseño que lo respalda.
- [ ] Población, plazo y medida coinciden con los de la fuente.
- [ ] Rehíce las cifras desde el origen.
- [ ] Escribí al menos una explicación rival concreta.
- [ ] Lo ficticio está rotulado en el mismo lugar donde aparece.
- [ ] Lo que no pude comprobar está dicho.

Clases relacionadas: [B01C01 — Epistemología y conocimiento](../curriculum/01-fundamentos-y-cognicion/B01C01-epistemologia-y-conocimiento.md), [B04C03 — Diseño y análisis de investigación](../curriculum/04-metodologia-cientifica/B04C03-diseno-y-analisis-de-investigacion.md), [B05C03 — Verificación y colaboración crítica](../curriculum/05-agentes-e-ia/B05C03-verificacion-y-colaboracion-critica.md), [B16C02 — Preregistro y replicación](../curriculum/16-validacion-del-programa/B16C02-preregistro-y-replicacion.md) y [B26C01 — Estudio de la ciencia y reproducibilidad](../curriculum/26-metaciencia-y-transformacion-del-sistema-academico/B26C01-estudio-de-la-ciencia-y-reproducibilidad.md).

## Fuentes verificadas

DOI comprobados contra Crossref (título y autoría) en diciembre de 2026.

- Guyatt, G. H., Oxman, A. D., Vist, G. E., Kunz, R., Falck-Ytter, Y. et al. (2008). *GRADE: an emerging consensus on rating quality of evidence and strength of recommendations*. BMJ. [10.1136/bmj.39489.470347.AD](https://doi.org/10.1136/bmj.39489.470347.AD)
- Ioannidis, J. P. A. (2005). *Why most published research findings are false*. PLoS Medicine. [10.1371/journal.pmed.0020124](https://doi.org/10.1371/journal.pmed.0020124) — Argumento basado en un modelo sobre cómo potencia, sesgo y probabilidad previa afectan la credibilidad de un hallazgo.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C. y Mellor, D. T. (2018). *The preregistration revolution*. Proceedings of the National Academy of Sciences. [10.1073/pnas.1708274114](https://doi.org/10.1073/pnas.1708274114)
- Open Science Collaboration (2015). *Estimating the reproducibility of psychological science*. Science. [10.1126/science.aac4716](https://doi.org/10.1126/science.aac4716)
- Wasserstein, R. L. y Lazar, N. A. (2016). *The ASA statement on p-values: Context, process, and purpose*. The American Statistician. [10.1080/00031305.2016.1154108](https://doi.org/10.1080/00031305.2016.1154108)

<!-- pie:inicio -->
---

<div align="center">

**Pregunta · intenta · contrasta · defiende · corrige**

**[Inicio](../README.md)** · **[Índice](../curriculum/INDEX.md)** · **[Rutas](RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](GLOSARIO.md)** · **[Fuentes](FUENTES.md)** · **[Roadmap](ROADMAP.md)** ·
**[Cambios](../CHANGELOG.md)** · **[Contribuir](../CONTRIBUTING.md)** · **[Seguridad](../SECURITY.md)** ·
**[Soporte](../SUPPORT.md)** · **[Licencias](../LICENSING_AUDIT.md)**

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/ai-augmented-learning-and-research-program?style=social)](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 🎓 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
