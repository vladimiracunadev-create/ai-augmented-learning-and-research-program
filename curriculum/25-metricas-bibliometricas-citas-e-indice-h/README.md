<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 25 — Métricas bibliométricas, citas e índice h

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
![Las clases del bloque 25, en orden](../../assets/diagramas/bloques/B25.svg)
<!-- figura:fin -->


[← Bloque 24](../24-reconocimiento-academico-basado-en-contribuciones/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 26 →](../26-metaciencia-y-transformacion-del-sistema-academico/README.md)


## De qué trata

Los números sobre publicaciones científicas circulan con una autoridad que pocas veces se examina. Un índice h al lado de un nombre, un factor de impacto junto a una revista o un mapa de coautoría en una presentación parecen resolver discusiones que en realidad apenas empiezan. Este bloque enseña cuatro cosas en orden: a calcular esos números, a decidir para qué pueden usarse, a construir y poner a prueba redes a partir de datos académicos y a reconocer cómo se manipulan.

El bloque no es antimétricas ni prométricas. Contar citas es útil para estudiar un campo, encontrar literatura o detectar que algo merece ser leído. El problema aparece cuando un indicador calculado sobre una unidad se usa para concluir sobre otra, cuando se lo cita sin fuente ni fecha o cuando se le cuelga una decisión sobre personas y, con ello, un incentivo para alterarlo.

Todos los perfiles, revistas y redes de los ejemplos son sintéticos. Es una decisión pedagógica y también ética: se puede aprender todo el contenido sin construir un ranking de personas reales ni insinuar conductas sobre alguien identificable.

## Por qué está en este lugar de la ruta

El bloque 24 trabajó cómo evaluar capacidades y aportes con evidencia, compuertas y apelación. El 25 examina los atajos cuantitativos que compiten con ese trabajo. Llegar aquí después permite hacer la comparación correcta: la pregunta útil suele ser «¿qué perdería frente a leer y evaluar?», y es difícil contestarla sin haber diseñado antes una evaluación.

Hacia adelante, prepara el bloque 26 sobre metaciencia, donde muchas afirmaciones sobre el sistema científico se apoyan en bibliometría, y aporta criterio para los bloques sobre agentes y ética, donde la posibilidad de generar publicaciones a escala vuelve más urgente saber qué mide un conteo.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---|---|
| [B25C01 — Citas, índice h y métricas básicas](B25C01-citas-indice-h-y-metricas-basicas.md) | Calcular indicadores sin confundirlos con calidad | 4 | [Ver](../../solutions/B25C01.md) |
| [B25C02 — Evaluación responsable y métricas editoriales](B25C02-evaluacion-responsable-y-metricas-editoriales.md) | Entender impacto, citación, altmetrics y límites | 4 | [Ver](../../solutions/B25C02.md) |
| [B25C03 — Bibliometría, redes y sesgos](B25C03-bibliometria-redes-y-sesgos.md) | Analizar datos académicos sin inferir más de lo que permiten | 4 | [Ver](../../solutions/B25C03.md) |
| [B25C04 — Manipulación de métricas](B25C04-manipulacion-de-metricas.md) | Reconocer cómo se inflan citas e indicadores | 4 | [Ver](../../solutions/B25C04.md) |

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B25C01 — Citas, índice h y métricas básicas

La pregunta es qué dice exactamente un índice h y qué borra. La idea central es que el h comprime una lista de conteos en un entero y que esa compresión tiene propiedades contraintuitivas: tres perfiles sintéticos con totales de 25, 984 y 29 citas comparten h = 5; en el ejemplo trabajado, 275 citas nuevas en el trabajo más citado no mueven el índice y 3 citas en el lugar justo lo suben. Se calculan también total, media y mediana, y se usa `paper-metrics` como contraste del cálculo manual.

Lo que cuesta es poco en aritmética y bastante en disciplina: acostumbrarse a no escribir nunca un conteo sin fuente, fecha y advertencias sobre campo, antigüedad y cobertura. Es la base de las otras tres clases, en especial de B25C04, que explota la sensibilidad que aquí se descubre.

### B25C02 — Evaluación responsable y métricas editoriales

La pregunta es qué puede hacer un comité con estos números sin decidir mal. La idea central es el nivel de análisis: el factor de impacto es una propiedad de una revista y trasladarlo a un artículo o a una persona es una falacia ecológica. Una revista sintética con media 20 y mediana 2 lo hace visible. La clase revisa altmetría, la crítica de Seglen, la Declaración DORA y el Manifiesto de Leiden, y propone un procedimiento que parte del propósito y usa los indicadores como contexto.

Lo que cuesta es que la alternativa exige leer, explicitar criterios y firmar razones, y que el juicio experto tiene sus propios sesgos. Conecta directamente con B24C02 en el diseño de umbrales y apelaciones.

### B25C03 — Bibliometría, redes y sesgos

La pregunta es qué se puede afirmar a partir de un grafo de autores o de documentos. La idea central es que coautoría, cita directa, cocitación y acoplamiento bibliográfico son relaciones distintas, y que toda medida de red incorpora decisiones previas sobre fuente, desambiguación y tratamiento de firmas masivas. En el ejemplo trabajado, excluir un solo documento de cinco cambia cuál es el nodo más conectado.

Lo que cuesta es la limpieza de datos y la contención al interpretar: un mapa atractivo invita a hablar de liderazgo e influencia, que es justo lo que no sostiene. Conecta con B22C01 por los identificadores y con B25C04, donde las redes se usan para buscar anillos de citas.

### B25C04 — Manipulación de métricas

La pregunta es cómo se inflan citas e indicadores y qué puede hacer con justicia quien lo sospecha. La idea central es que cada técnica, sea autocitación estratégica, intercambio de citas, cita coercitiva, fragmentación o documentos falsos indexados, deja una huella que también tiene explicaciones legítimas. El ejemplo trabajado muestra un h que sube de 4 a 6 con seis autocitas dirigidas y construye el informe de auditoría: describir, recalcular, listar rivales, leer, pedir explicación y derivar.

Lo que cuesta es sostener dos cosas a la vez: tomarse en serio el patrón y no convertirlo en acusación. Cierra el bloque porque necesita la aritmética de C01, los criterios de decisión de C02 y la cautela con redes de C03.

## Al terminar podrás

- Calcular h, total, media y mediana, a mano y con la herramienta del repositorio.
- Reportar cualquier conteo con fuente, fecha y limitaciones pertinentes.
- Detectar cuándo un indicador se está usando en el nivel de análisis equivocado.
- Construir una red de coautoría pequeña y someter su lectura a pruebas de robustez.
- Reconocer patrones compatibles con manipulación y redactar una auditoría proporcional.
- Proponer reglas de evaluación que reduzcan el incentivo a manipular.

## El hilo entre las cuatro clases

El bloque sube una escalera de inferencia. C01 pregunta qué es el número. C02 pregunta sobre qué unidad es el número. C03 pregunta qué decisiones de procesamiento produjeron el número. C04 pregunta quién tenía interés en que el número fuera ese. Cada pregunta presupone la anterior: no tiene sentido sospechar manipulación en un índice que no sabes recalcular, ni reformar un comité con un indicador cuya unidad confundes.

## Debates abiertos

Está en discusión cuánta evaluación puede prescindir de indicadores cuando hay miles de postulaciones, y si la revisión cualitativa a esa escala es viable o reintroduce el prestigio por otra puerta. También se discuten la normalización por campo, porque depende de cómo se definan los campos; el tratamiento de la autocitación, porque los cortes penalizan a comunidades pequeñas, y la dependencia de bases comerciales con cobertura desigual por idioma y región. Para América Latina esto último es central: una parte relevante de la producción regional circula en revistas y formatos que algunas bases recogen mal, y cualquier conclusión construida solo sobre ellas hereda esa ausencia.

## Cómo estudiar el bloque

Ten a mano papel y una hoja de cálculo. En C01 calcula todo a mano antes de ejecutar nada. En C02 aplica lo leído a una convocatoria ficticia de tu área. En C03 dibuja el grafo antes de correr el script. En C04 trabaja en pareja: cada persona construye un perfil manipulado y uno inocente con apariencia sospechosa, y la otra los audita. No uses perfiles de personas reales para los ejercicios. Las dieciséis horas del catálogo son orientativas.

## Para dar el bloque por cerrado

**Producto:** un informe breve sobre un conjunto sintético que incluya indicadores calculados, una regla de evaluación para un propósito declarado, una red con prueba de robustez y una auditoría de un patrón sospechoso.

**Comprobaciones:**

1. Otra persona reproduce tus cifras desde los datos entregados.
2. Todo conteo lleva fuente (o la palabra «sintético»), fecha y tamaño del conjunto.
3. Ninguna conclusión sobre calidad se apoya solo en un indicador.
4. La lectura de la red se mantiene, o se retira, después de al menos una prueba de robustez.
5. La auditoría contiene explicaciones rivales y no atribuye intención.
6. No aparece ninguna persona real identificable en un ranking ni en una sospecha.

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
