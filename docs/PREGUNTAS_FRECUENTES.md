<!-- cabecera:inicio -->
<div align="center">

# ❓ Preguntas frecuentes

**AI-Augmented Learning and Research Program · 41 bloques · 195 clases · 732 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-195-7c5cff?style=flat-square)](../curriculum/INDEX.md)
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

[← README principal](../README.md) · [Guía del estudiante](GUIA_DEL_ESTUDIANTE.md)

### ¿Esto es un agente de IA?
No. Es un programa de aprendizaje: 195 clases que se leen y se practican. La IA es uno de los temas que se estudian y, si quieres, una ayuda para estudiar. El repositorio no trae ningún modelo ni ejecuta agentes.

### ¿Necesito saber programar o usar IA?
Para empezar, no. Algunas clases de datos y de reproducibilidad traen código en Python; las puedes leer igual y volver a ejecutarlas cuando sepas.

### ¿Obtengo un título o un certificado?
No. Los niveles del programa son referencias formativas internas. Un grado oficial solo lo concede una institución competente. Ver [grados y trayectorias](GRADOS-Y-TRAYECTORIAS.md).

### ¿Necesito pagar una IA?
No. Todo se puede leer y la CLI funciona sin conexión ni claves. Los perfiles de `agents/` se pueden usar con la herramienta que ya tengas, incluido un modelo local.

### ¿La CLI llama a algún modelo o sube mis datos?
No. Prepara archivos, calcula y verifica en tu equipo. Si tú pegas material en un servicio externo, rigen las condiciones de ese servicio: no pegues datos personales ni restringidos.

### ¿Cuánto tiempo toma?
Cada clase declara horas orientativas y el total está en el [índice](../curriculum/INDEX.md). Para calcular semanas con tu dedicación:

```bash
python3 run.py plan --hours 10
```

Una investigación real toma tiempo adicional.

### ¿Tengo que hacer todas las clases en orden?
No. Hay [seis rutas parciales](RUTAS_DE_APRENDIZAJE.md). Dentro de un bloque sí conviene seguir el orden.

### ¿Puedo usar IA para los ejercicios?
Para pedir pistas, sí. La prueba de autonomía de cada clase se responde sin IA; si la haces con asistencia, deja de medir lo que pretende medir.

### ¿Por qué las soluciones se llaman «orientativas»?
Porque muchas tareas admiten más de una buena respuesta. La solución muestra un razonamiento aceptable y cómo corregirse, no la única respuesta.

### ¿Puedo confiar en las fuentes?
Están pensadas para que las abras. Antes de apoyarte en una para un trabajo propio, aplica la lista de [estándares de evidencia](ESTANDARES_DE_EVIDENCIA.md). Si encuentras una incorrecta, mira [cómo contribuir](../CONTRIBUTING.md).

### ¿El programa está validado?
No. El diseño para evaluarlo está en [validación](VALIDACION.md), y todavía no se ha ejecutado con participantes.

### ¿Sirve fuera de Chile?
Sí, en lo metodológico. Lo referido a grados, normas y sistemas depende del país y hay que comprobarlo localmente.

### ¿Puedo usarlo para dar clases?
Sí, sin fines comerciales, con atribución y compartiendo igual: el contenido es [CC BY-NC-SA 4.0](../LICENSE-CONTENT.md) y el código, las plantillas y los perfiles de IA son [MIT](../LICENSE). Para un curso de pago hace falta permiso. Empieza por la [guía del formador](GUIA_DEL_FORMADOR.md).

## 📄 Licencias y reutilización

```mermaid
flowchart TD
    Q["Quiero reutilizar algo"] --> T{"¿Qué es?"}
    T -->|"CLI o código"| M["MIT<br/>también comercial"]
    T -->|"Plantilla, perfil de IA o skill"| M
    T -->|"Clase, solución, guía o diagrama"| C{"¿Uso comercial?"}
    C -->|No| S["CC BY-NC-SA 4.0<br/>atribuye y comparte igual"]
    C -->|Sí| P["Pide permiso por escrito"]
    T -->|"Un artículo citado"| X["No es nuestro<br/>mira la licencia de esa obra"]
```

### ¿Puedo escribir mi tesis con las plantillas?

Sí. Las plantillas son MIT a propósito: lo que escribas con ellas es tuyo y no hereda la cláusula no comercial. Lo que sí debes cumplir es el reglamento de tu institución.

### ¿Puedo usar las instrucciones para asistentes en mi trabajo remunerado?

Sí. `agents/` y `skills/` son MIT. No pegues en ellos información que tu empleador o tus participantes no te permitan enviar a un servicio externo.

### Bajé el repositorio cuando todo era MIT. ¿Pierdo algo?

No sobre esa copia. El cambio rige hacia adelante; está explicado en el [historial de licencias](LICENSING_HISTORY.md).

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
