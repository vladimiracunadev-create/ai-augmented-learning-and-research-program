<!-- cabecera:inicio -->
<div align="center">

# ✅ Validar la reducción de tiempos y la calidad

**AI-Augmented Learning and Research Program · 43 bloques · 205 clases · 772 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-205-7c5cff?style=flat-square)](../curriculum/INDEX.md)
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

[← README principal](../README.md) · [Metodología](METODOLOGIA.md) · [Estándares de evidencia](ESTANDARES_DE_EVIDENCIA.md) · [Glosario](GLOSARIO.md)

**En esta página:** [El problema desde cero](#el-problema-desde-cero) · [Diseño](#diseño) · [Indicadores](#indicadores) · [Ejemplo de cálculo](#ejemplo-de-cálculo-de-los-indicadores) · [Amenazas](#amenazas-que-el-protocolo-debe-tratar) · [Por qué cada decisión](#por-qué-cada-decisión-del-diseño) · [Ejemplo trabajado con grupos](#ejemplo-trabajado-leer-un-piloto-ficticio-de-tres-grupos) · [No inferioridad](#qué-significa-no-empeorar) · [De amenaza a medida](#de-cada-amenaza-a-una-medida-concreta) · [Qué se puede concluir](#qué-se-puede-concluir-según-lo-que-se-hizo) · [Errores frecuentes](#errores-frecuentes) · [Fuentes](#fuentes-de-apoyo)

## El problema desde cero

Imagina que una persona estudia estadística con un asistente de IA y termina en doce horas algo que antes tomaba dieciséis. ¿Aprendió más rápido?

Puede que sí. Pero hay al menos cuatro explicaciones más para ese mismo dato: el asistente hizo parte de la tarea; la prueba final se rindió con el asistente abierto; la persona ya sabía más al empezar; o aprendió igual de bien ese día y lo habrá olvidado en un mes. **Validar** es construir un estudio en el que esas explicaciones dejen de ser igualmente buenas.

La pregunta piloto tiene por eso dos mitades: una de ahorro (menos horas hasta el criterio) y una de resguardo (sin empeorar retención, autonomía ni transferencia). Informar solo la primera sería publicar la parte agradable.

![Diseño piloto: consentimiento y pretest, asignación aleatoria estratificada a tres condiciones, postest autónomo común y retención a 7, 30, 90 y 180 días](../assets/diagramas/docs/validacion-diseno.svg)

A continuación está el protocolo en su forma breve. La explicación de cada decisión viene después.

Pregunta piloto: ¿el apoyo socrático con IA reduce las horas hasta alcanzar un criterio de dominio sin empeorar retención, autonomía y transferencia?

## Diseño
- Define población, consentimiento y criterios de inclusión. Antes de recolectar datos humanos, solicita revisión ética pertinente.
- Compara práctica sin IA, IA de respuesta directa e IA socrática. Si es viable, asigna aleatoriamente y estratifica por pretest, equilibrando tareas y tiempo disponible.
- Predefine objetivo primario, umbral de dominio, margen de no inferioridad para retención, tamaño muestral justificado, tratamiento de datos faltantes y plan estadístico.
- Usa pruebas alternativas, correctores ciegos a modalidad cuando sea posible y casos inéditos. Evita que un mismo modelo escriba el examen y lo valide como única autoridad.
- Registra tareas externas, tutoría, tiempo activo, abandono y cambios de modelo.
- Mide a 7, 30, 90 y 180 días. Informa incertidumbre, intervalos y limitaciones. No infieras causalidad de simples diferencias descriptivas.
- Prueba por separado accesibilidad, costos y desempeño con distintos conocimientos previos.
- Publica protocolo, instrumentos, scripts y resultados anonimizados solo si hay permiso.

## Indicadores
- Brecha de dependencia = puntaje asistido − puntaje autónomo (puntos porcentuales).
- Ganancia autónoma = postest autónomo − pretest.
- Retención = puntaje diferido; pérdida = postest autónomo − retención.
- Reducción relativa de tiempo = (tiempo de referencia − tiempo con IA) / tiempo de referencia × 100, solo si referencia > 0 y se alcanzó el mismo criterio.

La tabla de ejemplo contiene datos inventados para verificar cálculos. No demuestra superioridad de ninguna modalidad.

## Ejemplo de cálculo de los indicadores

Datos ficticios de una persona: pretest autónomo 40, postest asistido 90, postest autónomo 65, retención a 30 días 55. Tiempo hasta criterio: 12 horas con IA; referencia 16 horas.

| Indicador | Cálculo | Resultado |
|---|---|---:|
| Brecha de dependencia | 90 − 65 | 25 puntos |
| Ganancia autónoma | 65 − 40 | 25 puntos |
| Pérdida a 30 días | 65 − 55 | 10 puntos |
| Reducción relativa de tiempo | (16 − 12) / 16 × 100 | 25 % |

La reducción de tiempo solo es interpretable si ambas condiciones alcanzaron el mismo criterio de dominio **autónomo**. Si el criterio se alcanzó únicamente con asistencia, el 25 % no mide aprendizaje más rápido.

## Amenazas que el protocolo debe tratar

- Efecto de novedad y entusiasmo de quien facilita.
- Abandono distinto entre grupos ([B13C04](../curriculum/13-analitica-de-aprendizaje/B13C04-datos-faltantes-y-abandono.md)).
- Uso de IA no declarado en el grupo sin IA.
- Cambios de versión del modelo durante el estudio.
- Pruebas alternativas de dificultad desigual.
- Elegir el indicador principal después de ver los datos ([B26C04](../curriculum/26-metaciencia-y-transformacion-del-sistema-academico/B26C04-practicas-cuestionables-de-investigacion.md)).

## Por qué cada decisión del diseño

Un protocolo se copia mal cuando se conocen sus reglas y no sus razones. Esta tabla dice qué explicación rival bloquea cada regla y qué se pierde si se omite.

| Decisión | Explicación rival que bloquea | Si la omites | Clase |
|---|---|---|---|
| Pretest sin ayuda | «El grupo que ganó ya sabía más» | Comparas puntos de llegada de puntos de partida distintos | [B13C01](../curriculum/13-analitica-de-aprendizaje/B13C01-metricas-de-progreso.md) |
| Asignación aleatoria | «Eligieron IA quienes estaban más motivados» | Mides el efecto de querer usar IA | [B04C05](../curriculum/04-metodologia-cientifica/B04C05-inferencia-causal.md) |
| Condición sin IA | «Habrían mejorado igual practicando» | No sabes cuánto se debe al tiempo de estudio | [B13C02](../curriculum/13-analitica-de-aprendizaje/B13C02-diseno-comparativo-de-intervencion.md) |
| Dos condiciones con IA | «Es la IA en general, no el método socrático» | No puedes atribuir nada a la forma de ayudar | [B03C02](../curriculum/03-metodologias-de-aprendizaje/B03C02-tutoria-socratica-y-andamiaje.md) |
| Postest autónomo | «El asistente resolvió la prueba» | Mides al sistema persona + modelo | [B09C01](../curriculum/09-independencia-cognitiva/B09C01-auditoria-de-dependencia.md) |
| Casos inéditos | «Memorizaron los ítems» | Confundes recuerdo con transferencia | [B03C03](../curriculum/03-metodologias-de-aprendizaje/B03C03-transferencia-e-intercalado.md) |
| Corrección ciega | «Quien corrige esperaba que ganara un grupo» | La expectativa entra en el puntaje | [B08C04](../curriculum/08-evaluacion/B08C04-calibracion-entre-evaluadores.md) |
| Medición diferida | «El efecto dura una tarde» | Llamas aprendizaje al rendimiento inmediato | [B09C02](../curriculum/09-independencia-cognitiva/B09C02-retencion-y-reconstruccion.md) |
| Resultado primario fijado antes | «Informaron el indicador que salió bien» | Con suficientes indicadores, alguno sale bien por azar | [B16C02](../curriculum/16-validacion-del-programa/B16C02-preregistro-y-replicacion.md) |
| Registro de abandono | «Se fueron quienes iban a puntuar bajo» | El grupo parece mejorar porque se vacía | [B13C04](../curriculum/13-analitica-de-aprendizaje/B13C04-datos-faltantes-y-abandono.md) |

## Ejemplo trabajado: leer un piloto ficticio de tres grupos

Todos los números de esta sección son **inventados** para enseñar a leerlos. Hay 30 personas por condición; todas hicieron pretest, postest autónomo y una prueba a los 30 días.

| Condición | Pretest | Asistido | Autónomo | 30 días | Horas |
|---|---:|---:|---:|---:|---:|
| Sin IA | 41 | — | 68 | 60 | 16 |
| IA directa | 40 | 92 | 57 | 43 | 9 |
| IA socrática | 42 | 84 | 69 | 62 | 13 |

Léelo en este orden.

1. **¿Partían parecido?** Pretests de 40 a 42. Sí; no hay una diferencia inicial que explique lo que sigue.
2. **¿Qué pudo hacer cada grupo solo?** Ganancia autónoma: sin IA, 68 − 41 = 27; directa, 57 − 40 = 17; socrática, 69 − 42 = 27. La directa ganó diez puntos menos.
3. **¿Cuánto del rendimiento asistido era propio?** Brecha de dependencia: directa, 92 − 57 = 35; socrática, 84 − 69 = 15. Para el grupo sin IA el indicador no está definido, y no debe anotarse como cero.
4. **¿Qué se sostuvo?** Pérdida a 30 días: sin IA, 8; directa, 14; socrática, 7.
5. **¿Y el tiempo?** La directa usó 9 horas frente a 16: parece una reducción de 43,75 %. Pero llegó a 57 autónomo mientras la referencia llegó a 68. **No alcanzó el mismo criterio**, así que ese porcentaje no se informa como aprendizaje más rápido.
6. **La comparación que sí se puede discutir.** La socrática llegó a un autónomo similar (69 frente a 68) en 13 horas: (16 − 13) / 16 × 100 = 18,75 % menos tiempo.
7. **¿Qué falta antes de decir nada?** Intervalos de confianza, dispersión, el margen de no inferioridad fijado de antemano y el número de personas que abandonó antes de llegar a esta tabla. Con solo medias, «69 frente a 68» no autoriza a afirmar que sean equivalentes.

La conclusión honesta de este piloto ficticio cabe en dos frases: la ayuda directa fue rápida y dejó menos capacidad autónoma; la ayuda socrática es compatible con un ahorro moderado, y hace falta un estudio con potencia suficiente para acotar cuánto podría empeorar.

![Cuatro mediciones ficticias de una persona (40, 90, 65 y 55) con la brecha de dependencia, la ganancia autónoma y la pérdida a 30 días calculadas](../assets/diagramas/docs/validacion-indicadores.svg)

El gráfico vuelve al caso de una sola persona de la tabla de indicadores. Fíjate en la última línea: quien mide únicamente con el asistente abierto habría informado 50 puntos de mejora donde hay 25.

## Qué significa no empeorar

«No encontramos diferencia significativa en retención» y «la retención no empeoró» son frases distintas. Un estudio con diez personas casi nunca encuentra diferencias significativas, y eso no protege a nadie.

Para sostener la segunda frase se usa una **prueba de no inferioridad**:

1. Antes de recolectar datos se fija cuánto empeoramiento se consideraría tolerable. Por ejemplo, 5 puntos en la prueba a 30 días. Es una decisión sustantiva y se justifica con lo que esos puntos significan para quien aprende.
2. Se estima la diferencia entre condiciones y su intervalo.
3. Se mira dónde queda el **extremo desfavorable** del intervalo respecto del margen.

| Diferencia estimada (IA − referencia), ficticia | Intervalo | Margen | Lectura |
|---:|---|---:|---|
| +2 | −3 a +7 | −5 | No inferior: hasta lo peor compatible con los datos está dentro del margen |
| +2 | −9 a +13 | −5 | No concluyente: son compatibles tanto una mejora como un daño mayor que el tolerado |
| −8 | −12 a −6 | −5 | Inferior más allá del margen |

Las dos primeras filas tienen **la misma estimación puntual**. Lo que cambia la conclusión es la incertidumbre. El tutorial de Lakens, Scheel e Isager (2018) explica esta familia de pruebas, incluida la de equivalencia.

## De cada amenaza a una medida concreta

La lista de amenazas sirve cuando cada una tiene algo que se hace y algo que se informa.

| Amenaza | Qué se hace | Qué se informa |
|---|---|---|
| Novedad y entusiasmo | Guion común para quien facilita; periodo de familiarización en todos los grupos | Quién facilitó cada condición |
| Abandono desigual | Seguimiento activo; análisis por asignación original | Diagrama de flujo con entradas, salidas y motivos por grupo |
| IA no declarada en el grupo sin IA | Sesiones de práctica supervisadas o registro anónimo de uso | Proporción que declaró haberla usado |
| Cambio de versión del modelo | Fijar versión cuando el proveedor lo permita; anotar fechas | Modelo, versión, fechas y cualquier cambio a mitad del estudio |
| Formas de prueba desiguales | Pilotar ambas formas y contrabalancear su orden | Dificultad observada de cada forma |
| Indicador elegido a posteriori | Plan fechado antes de ver datos | Todo lo planificado, haya salido o no; lo exploratorio, rotulado |

## Qué se puede concluir según lo que se hizo

```mermaid
flowchart TD
    A{¿Hubo grupo<br/>de comparación?} -->|No| D[Descripción:<br/>qué hicieron estas personas]
    A -->|Sí| B{¿Asignación<br/>aleatoria?}
    B -->|No| C[Asociación:<br/>los grupos difieren]
    B -->|Sí| E{¿Postest autónomo<br/>y diferido?}
    E -->|No| F[Efecto sobre el<br/>rendimiento inmediato]
    E -->|Sí| G{¿Plan previo, abandono<br/>informado e intervalos?}
    G -->|No| H[Indicio que<br/>pide replicación]
    G -->|Sí| I[Efecto estimado en esta<br/>población, tarea y plazo]
    I --> J{¿Replicación<br/>independiente?}
    J -->|Sí| K[Evidencia acumulada]
```

El dataset sintético que trae el repositorio se puede resumir con `python run.py report <csv>`. Su salida queda, por construcción, en la primera caja: es descriptiva, y la propia herramienta lo advierte.

## Errores frecuentes

- **Medir con el asistente abierto.** Es el error que más infla los resultados, porque mide lo que el modelo sabe hacer.
- **Comparar contra no hacer nada.** Si el grupo de referencia no practica, casi cualquier intervención gana. La referencia debe ser la mejor alternativa razonable con el mismo tiempo.
- **Calcular ahorro de tiempo sin igualar el criterio.** Rendirse antes también reduce horas.
- **Analizar solo a quienes terminaron.** Quienes terminan no son una muestra al azar de quienes empezaron.
- **Leer un p grande como ausencia de daño.** Ver la sección sobre no inferioridad.
- **Generalizar el modelo, la materia y la población.** Un resultado con álgebra en secundaria no responde por escritura científica en personas adultas.

## Fuentes de apoyo

- Bastani, H. et al. (2025). *Generative AI without guardrails can harm learning: Evidence from high school mathematics*. Proceedings of the National Academy of Sciences. [DOI](https://doi.org/10.1073/pnas.2422633122) — Experimento de campo que separa desempeño con asistencia y desempeño posterior sin ella; lee diseño y medidas. Su contexto es matemática escolar.
- Lakens, D., Scheel, A. M. e Isager, P. M. (2018). *Equivalence Testing for Psychological Research: A Tutorial*. Advances in Methods and Practices in Psychological Science. [DOI](https://doi.org/10.1177/2515245918770963) — Cómo sostener que un efecto es menor que un margen fijado.
- Nosek, B. A. et al. (2018). *The preregistration revolution*. Proceedings of the National Academy of Sciences. [DOI](https://doi.org/10.1073/pnas.1708274114) — Por qué separar predicción y postdicción.
- Simmons, J. P., Nelson, L. D. y Simonsohn, U. (2011). *False-Positive Psychology*. Psychological Science. [DOI](https://doi.org/10.1177/0956797611417632) — Cómo la flexibilidad no declarada produce hallazgos falsos.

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
