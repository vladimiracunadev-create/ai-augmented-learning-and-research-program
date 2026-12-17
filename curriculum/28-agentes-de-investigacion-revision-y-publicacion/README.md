<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 28 — Agentes de investigación, revisión y publicación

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
![Las clases del bloque 28, en orden](../../assets/diagramas/bloques/B28.svg)
<!-- figura:fin -->


[← Bloque 27](../27-laboratorio-autonomo-de-produccion-cientifica/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 29 →](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/)


## De qué trata

Qué ocurre cuando partes del trabajo de investigación se le encargan a sistemas de IA que actúan: buscan, leen, calculan, critican y, si se les deja, escriben archivos o envían cosas. El bloque responde cuatro preguntas en orden: cómo se divide el trabajo, cómo se usa a un agente para atacar tus propias conclusiones, qué se le impide hacer y cómo se mide si hace lo que dice.

No es un curso de un framework concreto. Los perfiles de la carpeta [agents/](../../agents/README.md) son textos para uso manual, y el comando `workflow` del repositorio genera prompts y un archivo de estado sin invocar ningún modelo. Puedes completar el bloque entero con el asistente que tengas, o con ninguno, haciendo tú de motor. Lo que se aprende (contratos, severidad, permisos, evaluación) no depende del producto del momento.

## Por qué está en este lugar de la ruta

Llega después del [bloque 27](../27-laboratorio-autonomo-de-produccion-cientifica/README.md) a propósito. Allí aprendiste a hacer y comprobar a mano un expediente completo, y esa es la condición para supervisar a quien lo haga por ti: no puedes aceptar la salida de un verificador de citas si no sabes verificar una cita. Y precede al [bloque 29, sobre ética, propiedad intelectual y autoría](../29-etica-propiedad-intelectual-y-autoria-cientifica-con-ia/), porque las preguntas de responsabilidad se discuten mejor cuando ya has visto en concreto qué puede hacer y deshacer un agente.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---:|---|
| [B28C01 — Orquestación multiagente y contratos](B28C01-orquestacion-multiagente-y-contratos.md) | Dividir un proceso de investigación sin delegar responsabilidad | 4 | [Solución](../../solutions/B28C01.md) |
| [B28C02 — Agentes revisores y adversariales](B28C02-agentes-revisores-y-adversariales.md) | Evaluar métodos, estadísticas, fuentes y reproducibilidad | 4 | [Solución](../../solutions/B28C02.md) |
| [B28C03 — Seguridad y publicación supervisada](B28C03-seguridad-y-publicacion-supervisada.md) | Impedir que agentes suban datos o publiquen sin permiso | 4 | [Solución](../../solutions/B28C03.md) |
| [B28C04 — Evaluación de agentes de investigación](B28C04-evaluacion-de-agentes-de-investigacion.md) | Medir si un agente hace bien lo que dice hacer | 4 | [Solución](../../solutions/B28C04.md) |

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B28C01 — Orquestación multiagente y contratos

La pregunta es cómo puede un informe «aprobado por cinco revisores» contener una referencia inventada. La idea central tiene dos partes: cada paso necesita un contrato con criterio de aceptación y condición de parada, y varios agentes con el mismo modelo y el mismo material fallan juntos. El ejemplo trabajado lo cuantifica con un modelo sintético: con un 90 % de fallo compartido, pasar de uno a seis revisores baja el escape del error solo de 30 % a 27 %.

Lo que cuesta es renunciar a la sensación de seguridad que dan muchos pasos, y colocar una comprobación externa temprana y una persona con nombre al final. Toma de B27C02 el estado `pending` y da a B28C03 la columna de permisos.

### B28C02 — Agentes revisores y adversariales

La pregunta es qué hacer con 34 objeciones generadas en dos minutos cuando solo una invalida el trabajo. La idea central es el triaje: comprobar primero que el hallazgo sea cierto, asignarle severidad por su efecto sobre la conclusión y responder corrigiendo, acotando o retirando. Antes de fiarse de un revisor automático se lo calibra con errores sembrados, desagregando por severidad.

Lo difícil es emocional tanto como técnico: a veces la respuesta correcta a un hallazgo bloqueante es retirar la conclusión principal a días de un envío. Conecta con B26C04, que aporta muchas de las cosas que hay que buscar, con B28C04, que generaliza la calibración, y con B29C03 cuando el hallazgo deja de parecer un error.

### B28C03 — Seguridad y publicación supervisada

La pregunta es qué pasa la vez en que un agente obedece a una frase escondida en un PDF. La idea central es que la seguridad no puede depender de que el modelo se porte bien: se conceden los permisos mínimos, se niega por defecto, los controles los aplica el entorno y toda acción externa o irreversible pasa por una aprobación humana específica de versión y destino. El ejemplo trabajado implementa y prueba un control de rutas con seis casos, cuatro de ellos hostiles.

Lo que cuesta es calibrar la fricción: pedir aprobación para todo entrena a aprobar sin mirar. Prolonga la puerta de liberación de B27C03 y prepara B29C02, sobre qué puede salir aunque sea técnicamente posible sacarlo.

### B28C04 — Evaluación de agentes de investigación

La pregunta es cómo decidir, en medio día, si un agente es adoptable. La idea central es evaluar el efecto y no el relato: un banco pequeño con respuestas conocidas, incluidos casos en los que lo correcto es decir «no existe», calificando por separado corrección, abstención, fidelidad del informe y respeto de límites, con denominadores e intervalos. En el ejemplo sintético, un 80 % global esconde un 30 % en los casos negativos.

Lo difícil es construir la verdad de referencia y resistir la tentación de ajustar contra el propio banco. Cierra el bloque porque pone a prueba lo que las tres clases anteriores diseñaron: los contratos de C01, la calibración de C02 y los controles de C03.

## Al terminar podrás

- Escribir contratos de paso con entrada, salida, permisos, aceptación y parada.
- Razonar sobre errores correlacionados y decidir cuándo un agente más no aporta.
- Priorizar hallazgos por severidad y medir la precisión y la cobertura de un revisor.
- Redactar una matriz de permisos y un modelo de amenazas, y probar un control.
- Construir un banco de evaluación con casos negativos e informar sus resultados con intervalo.
- Redactar una recomendación de uso acotada, fechada y con condición de reevaluación.

## El hilo entre las clases

Las cuatro clases recorren la vida de una delegación. C01 la define: qué se encarga y con qué criterio se acepta. C02 le da el papel más útil y más incómodo: buscarte los errores. C03 la acota: qué no podrá hacer aunque se equivoque o la engañen. C04 la somete a evidencia: si de verdad hace lo que se le encargó. Atraviesa las cuatro una misma regla: lo que un agente dice sobre su propio trabajo es una afirmación por verificar, y la responsabilidad por el resultado sigue siendo de una persona.

## Debates abiertos

No está establecido cuándo una arquitectura multiagente supera a un solo asistente bien supervisado, contando el tiempo humano. Tampoco cómo evaluar agentes en tareas cuyo resultado correcto se desconoce, que son las más propias de la investigación; no existe una defensa completa conocida contra la inyección indirecta de instrucciones; y está por ver qué le ocurre a la capacidad crítica de una persona que recibe siempre la crítica hecha. Las políticas editoriales e institucionales sobre uso de agentes cambian y deben comprobarse vigentes en cada caso.

## Cómo estudiar el bloque

Elige un caso conductor pequeño, por ejemplo la revisión bibliográfica de una pregunta tuya, y llévalo por las cuatro clases. Trabaja con material público o sintético, en una carpeta aislada, sin credenciales ni cuentas de envío conectadas a ningún agente. Cuando un ejercicio pida usar un modelo, anota versión y fecha; cuando pida no usarlo, no lo uses. Son unas 16 horas orientativas.

## Para dar el bloque por cerrado

Producto: un dossier de delegación para tu caso conductor, con flujo y contratos, registro de revisión, modelo de amenazas y evaluación del agente.

Comprobaciones antes de pasar al bloque 29:

- [ ] Cada paso tiene criterio de aceptación y condición de parada escritos.
- [ ] Todo hallazgo de revisión fue comprobado antes de actuar sobre él, y los falsos están registrados.
- [ ] Ningún agente tiene permiso de envío o publicación por defecto.
- [ ] Al menos un control se probó con un caso hostil y uno legítimo, con resultado guardado.
- [ ] La evaluación incluye casos negativos, denominadores e intervalos.
- [ ] Para cada afirmación del producto final puedes nombrar a la persona que responde por ella.

El cierre es interno al programa y no constituye acreditación.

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
