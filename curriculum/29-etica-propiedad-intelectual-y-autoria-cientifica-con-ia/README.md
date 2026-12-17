<!-- cabecera:inicio -->
<div align="center">

# 📘 Bloque 29 — Ética, propiedad intelectual y autoría científica con IA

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
![Las clases del bloque 29, en orden](../../assets/diagramas/bloques/B29.svg)
<!-- figura:fin -->


[← Bloque 28](../28-agentes-de-investigacion-revision-y-publicacion/README.md) · [Índice general](../INDEX.md) · [README principal](../../README.md) · [Bloque 30 →](../30-nuevos-paradigmas-de-formacion-e-investigacion/README.md)


## De qué trata

Este bloque se ocupa de lo que queda cuando el trabajo técnico ya está hecho y hay que ponerle nombre, abrirlo y responder por él. Sus cuatro clases siguen la vida de un mismo objeto, un resultado científico, a través de cuatro momentos: quién lo firma, qué parte de él puede salir al mundo, qué se hace cuando aparece una anomalía antes o durante la difusión y qué se hace cuando ya está publicado y resulta estar mal.

La presencia de herramientas generativas atraviesa las cuatro. Un asistente puede redactar, programar, proponer análisis e inventar una referencia verosímil con la misma fluidez. Ninguna de esas capacidades lo convierte en alguien que pueda aprobar una versión, otorgar una licencia, declarar un conflicto de interés o contestar a un lector que encontró un error. Por eso el bloque no trata la ética como un apéndice de buenas intenciones. La trata como un conjunto de procedimientos con artefactos revisables: matrices de contribución, inventarios de licencias, recálculos, avisos.

## Por qué está en este lugar de la ruta

Llegas después de haber construido capacidad de producción: el [bloque 27](../27-laboratorio-autonomo-de-produccion-cientifica/B27C03-empaquetado-y-deposito-preparado.md) te deja un paquete listo para depositar y el [bloque 28](../28-agentes-de-investigacion-revision-y-publicacion/README.md) te deja agentes que producen y revisan bajo supervisión. Ese es el momento en que los errores de responsabilidad se vuelven caros, porque ya es técnicamente fácil publicar mucho y rápido.

El [bloque 14](../14-etica-seguridad-y-gobernanza/B14C01-integridad-autoria-y-datos.md) introdujo integridad, autoría y privacidad como fundamentos. Aquí se vuelve sobre ellas con casos de publicación real en la forma: listas de firmas en disputa, depósitos con material de terceros, resultados que no se reproducen. Y está antes del bloque 30 porque el proyecto final exige entregar un expediente que ya tenga resueltas estas preguntas.

## Las clases

| Clase | Objetivo | Horas | Solución |
|---|---|---|---|
| [B29C01 — Autoría y roles de contribución](B29C01-autoria-y-roles-de-contribucion.md) | Declarar responsabilidades humanas de una investigación | 4 | [solución](../../solutions/B29C01.md) |
| [B29C02 — Licencias, derechos, privacidad y permisos](B29C02-licencias-derechos-privacidad-y-permisos.md) | Compartir contenido respetando derechos y restricciones | 4 | [solución](../../solutions/B29C02.md) |
| [B29C03 — Fraude científico, conflicto y corrección](B29C03-fraude-cientifico-conflicto-y-correccion.md) | Reconocer fabricación, falsificación, plagio y sesgos | 4 | [solución](../../solutions/B29C03.md) |
| [B29C04 — Retractaciones y corrección del registro](B29C04-retractaciones-y-correccion-del-registro.md) | Actuar cuando un resultado publicado está mal | 4 | [solución](../../solutions/B29C04.md) |

Son 16 horas orientativas, ampliables según diagnóstico, revisión y práctica.

> ✅ **¿Terminaste el bloque?** Comprueba lo que aprendiste con la [autoevaluación: diez preguntas con respuesta explicada](AUTOEVALUACION.md).

## Clase por clase

### B29C01 — Autoría y roles de contribución

La pregunta es quién debe figurar en un trabajo y con qué descripción. La idea central es que hay dos preguntas superpuestas: qué tarea hizo cada persona, que CRediT ayuda a describir, y quién firma y responde por el conjunto, que deciden los criterios del canal. El caso reúne a una directora que consiguió fondos, un programador invisible, un etiquetador que no sabe que hay manuscrito y un asistente de IA.

Lo que cuesta no es aprender la taxonomía, sino sostener la conversación: decirle a alguien con poder que no cumple criterios y abrirle la puerta a alguien sin poder que sí puede cumplirlos. Conecta con B29C04, porque quien firma es quien tendrá que responder si el resultado cae, y con el portafolio del bloque 22.

### B29C02 — Licencias, derechos, privacidad y permisos

La pregunta es qué se puede compartir de una carpeta de investigación. La idea central es que la carpeta no es un objeto: cada archivo atraviesa por separado las capas de derechos de autor, contratos, datos personales y compromisos adquiridos, y tiene que pasar todas las que le apliquen. El ejemplo trabajado calcula k-anonimato sobre doce registros sintéticos para mostrar que quitar nombres no basta.

Lo que cuesta es aceptar resultados parciales: publicar código y esquema, dejar fuera los datos y escribir con precisión qué pierde el lector por ello. Conecta hacia atrás con el depósito preparado del bloque 27 y hacia adelante con B29C04, porque algunas exposiciones no se corrigen retirando nada.

### B29C03 — Fraude científico, conflicto y corrección

La pregunta es cómo actuar ante una anomalía cuando todavía no sabes qué la causó. La idea central es separar tres preguntas con responsables distintos: si el resultado es correcto, si el registro debe cambiar y si alguien actuó de mala fe. El ejemplo reconstruye cómo la exclusión no declarada de nueve controles convierte una diferencia de 6 puntos en una de 14.

Lo que cuesta es el autocontrol en dos direcciones: no encubrir para proteger un envío y no acusar antes de describir. Conecta con el preregistro del bloque 16 y con el laboratorio de citas del bloque 27, y prepara directamente la clase siguiente, que arranca donde esta termina: cuando el problema ya está en la literatura.

### B29C04 — Retractaciones y corrección del registro

La pregunta es qué remedio corresponde cuando un resultado publicado está mal. La idea central es la proporcionalidad respecto de las conclusiones: lo que decide entre nueva versión, corrección o retractación es qué debería creer un lector después de conocer el error. Se añade la distinción entre el reloj editorial, que puede tardar meses, y el reloj del daño, que corre desde el primer día.

Lo que cuesta es pedir una retractación por un error honesto, con nombre propio y con consecuencias para personas concretas, y redactar un aviso que permita a terceros saber qué pueden seguir usando. Conecta con la autoría de B29C01 y con el hábito, útil en cualquier bloque, de comprobar el estado de una fuente además de su existencia.

## Al terminar podrás

- Construir una matriz de contribuciones con evidencia por rol y separar de ella la decisión de autoría.
- Redactar una declaración de uso de IA que diga qué hizo la herramienta y qué comprobó una persona.
- Decidir pieza por pieza qué entra en un depósito público, con licencia, atribución y revisión de privacidad.
- Recalcular un resultado con y sin una decisión analítica discutida y describir la diferencia sin imputar intención.
- Elegir y argumentar entre corrección, expresión de preocupación y retractación, y escribir el aviso.

## El hilo entre las cuatro clases

El bloque se puede leer como una cadena de una sola pregunta, «¿quién responde por esto?», formulada cuatro veces. En la primera clase la respuesta es una lista de personas. En la segunda, esas personas responden también ante quienes no firmaron: titulares de derechos y personas presentes en los datos. En la tercera responden por el camino que llevó de los datos a la cifra. En la cuarta responden en el tiempo, después de que el trabajo salió de sus manos.

## Debates abiertos

- **Cuánto detalle debe tener una declaración de IA.** Declarar cada interacción es inviable y declarar solo «se usaron herramientas» no informa. Los canales han adoptado umbrales distintos.
- **Apertura frente a protección.** Restringir datos protege a personas y reduce la verificabilidad. El acceso controlado ayuda y traslada poder a quien administra el acceso.

## Cómo estudiar el bloque

Haz las clases en orden y con un solo proyecto, propio o ficticio, que arrastres de una a otra: así la matriz de autoría de la primera indica quién firma el aviso de la cuarta. Resuelve cada prueba de autonomía por escrito antes de abrir la solución. En los ejercicios con números, rehace la aritmética a mano. Cuando uses un asistente, úsalo como contraparte: pídele objeciones a tu decisión y verifica por tu cuenta toda norma o referencia que mencione.

## Para dar el bloque por cerrado

El producto es un expediente de responsabilidad de un mismo proyecto, con cuatro piezas: declaración de contribuciones y uso de IA; matriz de licencias con decisión de publicación; auditoría de integridad con al menos un recálculo; y un simulacro de corrección del registro con aviso redactado.

Comprobaciones antes de cerrar:

- Cada nombre tiene rol, evidencia y consentimiento registrados.
- Ningún archivo del paquete tiene titular o licencia «desconocidos».
- Toda cifra discutida puede regenerarse desde los materiales preservados.
- Un lector ajeno puede decir, leyendo solo el aviso, qué puede seguir usando.
- Puedes defender sin IA las cuatro decisiones y nombrar qué consultarías a un especialista.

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
