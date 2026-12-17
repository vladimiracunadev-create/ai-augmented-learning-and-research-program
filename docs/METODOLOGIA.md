<!-- cabecera:inicio -->
<div align="center">

# 📐 Metodología del programa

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

[← README principal](../README.md) · [Programa](PROGRAMA.md) · [Estándares de evidencia](ESTANDARES_DE_EVIDENCIA.md)

**En esta página:** [La apuesta](#la-apuesta) · [El ciclo de una clase](#el-ciclo-de-una-clase) · [Principios](#principios-de-diseño) · [Estructura común](#estructura-común-de-una-clase) · [Bloques desiguales](#por-qué-los-bloques-no-tienen-el-mismo-número-de-clases) · [Límites](#límites) · [Cada principio, por dentro](#cada-principio-por-dentro) · [Retirar la ayuda](#cómo-se-retira-la-ayuda) · [Ejemplo trabajado](#ejemplo-trabajado-la-misma-clase-estudiada-de-dos-formas) · [La IA en cada fase](#qué-papel-tiene-la-ia-en-cada-fase) · [Cómo adaptar](#cómo-adaptar-el-método) · [Errores frecuentes](#errores-frecuentes) · [Qué sostiene la evidencia](#qué-sostiene-la-evidencia-y-qué-no) · [Fuentes](#fuentes-de-apoyo)

## Desde cero: qué problema resuelve un método

Cualquiera puede juntar lecturas sobre un tema. Un método de enseñanza responde a algo más difícil: **en qué orden, con cuánta ayuda y con qué comprobaciones** se pasa de no poder hacer algo a poder hacerlo.

Antes de la IA, buena parte de esa secuencia la imponía la fricción. Para entregar un análisis había que hacer el análisis, así que el producto funcionaba como prueba aproximada del aprendizaje. Con un asistente capaz, esa prueba se rompe: se puede entregar un análisis correcto sin haber tomado ninguna de sus decisiones. El método tiene que poner a propósito lo que antes ponía la fricción: momentos de intento propio, momentos sin asistente y comprobaciones con retraso.

## La apuesta

Un asistente de IA puede mejorar mucho un producto sin mejorar a la persona que lo entrega. El programa se diseña alrededor de esa posibilidad: separa siempre **lo que se logra con ayuda** de **lo que se puede hacer después sin ella**, y pide evidencia de lo segundo.

## El ciclo de una clase

```mermaid
flowchart LR
    A[Intento inicial<br/>sin ayuda] --> B[Conceptos y<br/>ejemplo trabajado]
    B --> C[Ejercicios<br/>graduados]
    C --> D[Práctica asistida<br/>con registro]
    D --> E[Prueba de<br/>autonomía]
    E --> F[Autocorrección<br/>con la solución]
    F --> G[Recuperación<br/>diferida]
    G -->|si falla| B
    G -->|si se sostiene| H[Transferencia<br/>a caso propio]
```

## Principios de diseño

1. **Intentar antes de leer la respuesta.** Por eso hay caso de apertura y por eso las soluciones están plegadas o en otro archivo.
2. **Definir con contraejemplos.** Un concepto se entiende cuando se sabe qué queda fuera.
3. **Mostrar el trabajo completo al menos una vez.** El ejemplo trabajado expone decisiones intermedias, no solo el resultado.
4. **Graduar.** Tres ejercicios por clase, de reconocer a decidir con información incompleta.
5. **Decir qué no se sabe.** Cada clase separa lo que la evidencia sostiene de lo que no.
6. **Dar fuentes que se puedan abrir.** Cada fuente de apoyo indica qué sostiene y qué parte leer.
7. **Medir la retención.** El desempeño del mismo día no cierra una clase.

## Estructura común de una clase

| Sección | Pregunta que responde |
|---|---|
| Resultado u objetivo | ¿Qué podré hacer? |
| Diagrama | ¿Cómo se relacionan las piezas? |
| Caso de apertura | ¿Por qué me debería importar? |
| Conceptos clave en detalle | ¿Qué significa cada término y qué no? |
| Desarrollo | ¿Cómo funciona y cuándo falla? |
| Ejemplo trabajado | ¿Cómo se hace, paso a paso? |
| Qué sostiene la evidencia | ¿Cuánto debo creerlo? |
| Ejercicios graduados | ¿Puedo hacerlo yo? |
| Errores frecuentes | ¿Dónde se equivoca la gente? |
| Rúbrica | ¿Cómo sé si está bien hecho? |
| Fuentes de apoyo | ¿Dónde lo compruebo? |
| Para seguir | ¿Qué estudio después? |

## Por qué los bloques no tienen el mismo número de clases

La cantidad de clases la decide el tema. Metodología científica necesita separar validez, causalidad, métodos cualitativos y muestreo; el marco de competencias se sostiene con tres clases. Igualar los bloques obligaría a comprimir unos y a rellenar otros.

## Límites

El programa no ha sido validado experimentalmente como intervención. Que su diseño tome prácticas estudiadas en la literatura no demuestra que esta implementación produzca esos efectos. El diseño para comprobarlo está en [validación](VALIDACION.md).

## Cada principio, por dentro

Los siete principios se entienden mejor con su mecanismo y con la forma en que se traicionan sin darse cuenta.

| Principio | Por qué podría funcionar | Cómo se ve bien aplicado | Cómo se traiciona | Clase |
|---|---|---|---|---|
| Intentar antes | El intento, incluso fallido, deja expuesto qué no se sabe y da un lugar donde enganchar la explicación | «Creo que la muestra es muy chica, pero no sé decir cuánto» | Leer la solución «para saber de qué va» | [B03C02](../curriculum/03-metodologias-de-aprendizaje/B03C02-tutoria-socratica-y-andamiaje.md) |
| Contraejemplos | Un concepto es también una frontera | «Esto es correlación; no sería confusión si la variable fuera posterior» | Juntar cinco ejemplos que son el mismo | [B01C04](../curriculum/01-fundamentos-y-cognicion/B01C04-logica-y-argumentacion.md) |
| Trabajo completo una vez | Quien empieza gasta su atención en buscar el camino; ver uno entero la libera para entender por qué | Se explican también las opciones descartadas | Seguir leyendo ejemplos cuando ya se puede resolver | [B03C05](../curriculum/03-metodologias-de-aprendizaje/B03C05-ejemplos-resueltos-y-desvanecimiento.md) |
| Graduar | El salto entre reconocer y decidir es grande; los escalones dan información sobre dónde está la falla | Fallar el avanzado y saber que el intermedio estaba firme | Hacer solo el básico tres veces | [B03C04](../curriculum/03-metodologias-de-aprendizaje/B03C04-practica-deliberada-y-retroalimentacion.md) |
| Decir qué no se sabe | Evita que la claridad de la explicación se confunda con solidez de la evidencia | «Esto está mostrado en laboratorio con listas de palabras» | Poner una limitación genérica al final | [B01C01](../curriculum/01-fundamentos-y-cognicion/B01C01-epistemologia-y-conocimiento.md) |
| Fuentes que se abren | Permite corregir al material mismo | Ir a la sección indicada y encontrar el matiz | Copiar la referencia al propio trabajo sin leerla | [B06C04](../curriculum/06-motor-de-conocimiento/B06C04-gestion-de-referencias-y-notas.md) |
| Medir la retención | El desempeño inmediato predice mal lo que quedará | Rehacer la prueba a la semana, sin releer | Releer la clase diez minutos antes de «medir» | [B03C01](../curriculum/03-metodologias-de-aprendizaje/B03C01-recuperacion-activa-y-practica-espaciada.md) |

## Cómo se retira la ayuda

El concepto que une los ejercicios graduados, la tutoría socrática y la prueba de autonomía es el de **andamiaje**: un apoyo que existe para dejar de existir. Wood, Bruner y Ross (1976) describieron las funciones de quien tutela a otra persona en la resolución de un problema que todavía no puede resolver sola.

![Cinco etapas de retirada de la ayuda, desde el ejemplo completamente resuelto hasta un caso nuevo sin IA; en cada etapa crece la parte que produce quien estudia](../assets/diagramas/docs/metodologia-desvanecimiento.svg)

La retirada tiene una regla de avance y una de retroceso:

- **Avanza** cuando resuelves la etapa actual y puedes decir por qué cada paso es ese paso.
- **Retrocede una etapa** cuando llevas dos intentos sin producir nada evaluable. No tres etapas, y no hasta la solución.
- **Cambia de tipo de ayuda** antes que de cantidad. A veces no falta una pista más: falta un prerrequisito, y la respuesta correcta es ir a otra clase.

La cantidad adecuada de guía depende de cuánto sabe ya la persona. Sweller (1988) argumenta que resolver problemas por búsqueda puede consumir los recursos que harían falta para aprender, lo que respalda empezar con ejemplos. Kapur (2008), en cambio, estudia condiciones en que forcejear primero con un problema poco estructurado favorece el aprendizaje posterior. El programa toma algo de ambos: un intento breve antes del desarrollo, un ejemplo completo después y retirada gradual. Es un compromiso de diseño, discutible.

## Ejemplo trabajado: la misma clase, estudiada de dos formas

Caso y números ficticios. Ana y Bruno estudian [B07C02 · Estadística descriptiva e incertidumbre](../curriculum/07-laboratorios/B07C02-estadistica-descriptiva-e-incertidumbre.md). Los dos dedican tres horas.

| Fase | Ana | Bruno |
|---|---|---|
| Intento inicial | Lo salta | Escribe que dos grupos con la misma media «rindieron igual» |
| Conceptos | Pide un resumen al asistente y lo lee | Lee, encuentra que su frase era falsa si cambia la dispersión y lo anota |
| Ejemplo trabajado | Lo lee; le parece obvio | Tapa los pasos, lo rehace y se equivoca en el denominador |
| Ejercicios | Pega el enunciado y obtiene la solución | Pide una pista en el intermedio; resuelve el avanzado a medias |
| Puntaje ese día, con ayuda disponible | 92 | 74 |
| Prueba de autonomía, mismo día | 55 | 68 |
| Misma prueba a 30 días | 38 | 61 |

Si el curso se cerrara con la quinta fila, Ana sería la mejor estudiante. Con la séptima, la conclusión se invierte, y la información relevante para decidir qué hacer mañana está en la última.

![Trayectorias ficticias de Ana y Bruno: Ana puntúa 92 con ayuda, 55 sin ayuda y 38 a los treinta días; Bruno puntúa 74, 68 y 61](../assets/diagramas/docs/metodologia-rendimiento.svg)

La historia está inventada para hacer visible un patrón. El patrón, que la ayuda que mejora el desempeño durante la práctica puede empeorar el desempeño posterior sin ella, sí se ha observado: Bastani y colaboradores (2025) lo documentan en un experimento con estudiantes de matemática de secundaria, y señalan que un diseño de la asistencia con resguardos mitiga el problema.

## Qué papel tiene la IA en cada fase

```mermaid
flowchart TD
    A[¿Ya hay un intento<br/>propio por escrito?] -->|No| B[Sin IA.<br/>Escribe tres líneas]
    A -->|Sí| C[¿Es una prueba de autonomía<br/>o una medición diferida?]
    C -->|Sí| D[Sin IA.<br/>El dato es tu desempeño]
    C -->|No| E[¿Qué te falta?]
    E -->|Entender un término| F[IA para explicar;<br/>contrasta con la fuente]
    E -->|Desbloquear un paso| G[IA con escalera:<br/>pregunta, pista, paso]
    E -->|Encontrar objeciones| H[IA como contradictora;<br/>tú decides cuáles valen]
    E -->|Un dato o una cita| I[No se le pide a la IA.<br/>Se busca y se abre la fuente]
```

La última rama es la que más se olvida. Un modelo de lenguaje puede producir referencias y cifras plausibles que no existen; el fenómeno está revisado por Ji y colaboradores (2023) y se trabaja en [B05C04](../curriculum/05-agentes-e-ia/B05C04-alucinaciones-y-citas-fabricadas.md).

## Cómo adaptar el método

| Situación | Qué conviene cambiar | Qué no se toca |
|---|---|---|
| Ya dominas parte del tema | Empieza por el ejercicio avanzado; si lo resuelves, abrevia la lectura ([B02C02](../curriculum/02-marco-de-competencias/B02C02-reconocimiento-de-experiencia-previa.md)) | La prueba de autonomía |
| Tienes muy poco tiempo | Parte la clase en sesiones de 30 minutos y baja el número de clases por semana | El intento inicial y la revisión diferida |
| El tema te resulta muy nuevo | Lee el ejemplo trabajado antes del desarrollo; agrega un segundo ejemplo | Rehacer algo sin mirar |
| Estudias en grupo | Intento individual primero, discusión después ([guía del formador](GUIA_DEL_FORMADOR.md)) | Que cada persona rinda su propia prueba |
| Usas tecnologías de apoyo o necesitas otro formato | Responde oralmente, dicta, amplía tiempos ([B14C03](../curriculum/14-etica-seguridad-y-gobernanza/B14C03-inclusion-acceso-y-costos.md)) | El criterio de calidad del razonamiento |

## Errores frecuentes

- **Convertir el ciclo en trámite.** Escribir «no sé» como intento inicial cumple la forma y pierde el mecanismo. Un intento útil arriesga una respuesta.
- **Confundir «sin IA» con «sin recursos».** En una prueba de autonomía puede estar permitido consultar datos o una fórmula. Lo que no se delega es el razonamiento; declara las condiciones.
- **Dar por aprendido lo que se entendió leyendo.** La fluidez de una buena explicación es del texto. Comprueba con una hoja en blanco.
- **Subir la dificultad como castigo.** La graduación sirve para localizar la falla. Si todo es avanzado, fallar no informa nada.
- **Creer que el método garantiza el resultado.** Seguir los pasos hace más probable tener evidencia de aprendizaje. No la reemplaza.

## Qué sostiene la evidencia y qué no

| Afirmación | Respaldo | Reserva |
|---|---|---|
| Ponerse a prueba mejora la retención frente a releer | Fuerte en muchos contextos (Roediger y Karpicke, 2006; Dunlosky et al., 2013) | El tamaño varía con material, plazo y retroalimentación |
| Distribuir la práctica en el tiempo ayuda | Fuerte para recuerdo verbal (Cepeda et al., 2006) | No fija que 7, 30 y 90 días sean los intervalos óptimos |
| La asistencia de IA sin resguardos puede perjudicar el aprendizaje | Evidencia experimental reciente (Bastani et al., 2025) | Contexto específico; no se extiende sin más a adultos ni a otras materias |
| Esta secuencia de doce secciones por clase es superior a otras | **Ninguno** | Es una decisión editorial del programa, sin comparación experimental |

## Fuentes de apoyo

- Roediger, H. L. y Karpicke, J. D. (2006). *Test-Enhanced Learning*. Psychological Science. [DOI](https://doi.org/10.1111/j.1467-9280.2006.01693.x) — Experimentos sobre el efecto de rendir pruebas frente a volver a estudiar; compara los plazos cortos y los largos.
- Cepeda, N. J. et al. (2006). *Distributed practice in verbal recall tasks: A review and quantitative synthesis*. Psychological Bulletin. [DOI](https://doi.org/10.1037/0033-2909.132.3.354) — Base de la revisión espaciada; fíjate en la relación entre intervalo y plazo de retención.
- Dunlosky, J. et al. (2013). *Improving Students' Learning With Effective Learning Techniques*. Psychological Science in the Public Interest. [DOI](https://doi.org/10.1177/1529100612453266) — Evaluación comparada de diez técnicas; es el mejor punto de entrada.
- Wood, D., Bruner, J. S. y Ross, G. (1976). *The role of tutoring in problem solving*. Journal of Child Psychology and Psychiatry. [DOI](https://doi.org/10.1111/j.1469-7610.1976.tb00381.x) — Origen del término andamiaje en este sentido.
- Sweller, J. (1988). *Cognitive load during problem solving: Effects on learning*. Cognitive Science. [DOI](https://doi.org/10.1207/s15516709cog1202_4) — Argumento a favor de ejemplos en etapas iniciales.
- Kapur, M. (2008). *Productive Failure*. Cognition and Instruction. [DOI](https://doi.org/10.1080/07370000802212669) — Contrapunto: cuándo forcejear antes de la instrucción puede ayudar.
- Bastani, H. et al. (2025). *Generative AI without guardrails can harm learning*. PNAS. [DOI](https://doi.org/10.1073/pnas.2422633122) — Desempeño con asistencia frente a desempeño posterior sin ella.
- Ji, Z. et al. (2023). *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys. [DOI](https://doi.org/10.1145/3571730) — Tipos y causas de contenido generado sin respaldo.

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
