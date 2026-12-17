<!-- cabecera:inicio -->
<div align="center">

# 🧪 Laboratorio computacional

**AI-Augmented Learning and Research Program · 44 bloques · 209 clases · 788 horas**

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-209-7c5cff?style=flat-square)](../curriculum/INDEX.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../README.md)
[![Licencia](https://img.shields.io/badge/licencia-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) ·
[📋 Clases](../curriculum/INDEX.md) ·
[🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../docs/README.md) ·
[📚 Fuentes](../docs/FUENTES.md) ·
[❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Laboratorio computacional](../assets/diagramas/paginas/labs--readme.svg)
<!-- figura:fin -->


1. Ejecuta `python labs/learning_experiment.py`.
2. Comprueba una fila del CSV a mano, y luego el promedio de su grupo.
3. Duplica el CSV en `work/`, altera valores de retención y documenta qué cambia.
4. Crea una versión con un puntaje inválido (105) y verifica que la CLI la rechaza.
5. Redacta una interpretación que no afirme causalidad.
6. Usa `python run.py workflow "pregunta propia" --out work/piloto` y completa las etapas manuales.
7. Contrasta la rúbrica con las evidencias del expediente y organiza una revisión por otra persona.

## Procedimiento detallado
Trabaja desde la raíz del repositorio, con Python 3.11 o superior. No necesitas dependencias externas. Crea antes la carpeta `work/` y no modifiques el CSV original.

### Paso 1: ejecutar
`python labs/learning_experiment.py` imprime un JSON con tres grupos y, debajo, un ejercicio. Antes de leer los números, escribe qué grupo esperas que tenga la mayor brecha y por qué.

### Paso 2: comprobar a mano
La fila S04 tiene `assisted` = 95 y `autonomous` = 70: brecha 25. Las brechas de su grupo son 25, 21 y 25, con media 71 / 3 = 23,67, que es el `gap` de `ia_directa`. Hazlo ahora con `ia_socratica` sin mirar la salida; debes llegar a 5,33.

### Paso 3: alterar retención
Copia el CSV a `work/retencion.csv` y cambia `retention30` de S04 de 62 a 50. Ejecuta `python run.py report work/retencion.csv`. En `ia_directa`, `retention30` pasa de 62,67 a 58,67 y `loss` de 7,00 a 11,00; `gap` se mantiene en 23,67. Explica por qué una columna pudo moverse sin afectar a la otra.

### Paso 4: entrada inválida
Copia el CSV a `work/invalido.csv`, cambia `assisted` de S04 a 105 y ejecuta el reporte. La CLI termina con código 2 y el mensaje `Error: assisted: fuera de intervalo 0–100`. Prueba también a escribir `socratica` en la columna `mode`: el mensaje es `Error: Modalidad desconocida`.

### Paso 5: interpretar
Redacta cuatro oraciones: qué se calculó, sobre qué datos, qué se observa y qué no puede concluirse. Menciona que las horas de práctica ficticias también difieren entre grupos.

### Paso 6: expediente
`python run.py workflow "¿qué evidencia necesitaría para atribuir esta brecha al modo de práctica?" --out work/piloto` crea ocho archivos numerados y `status.json`. Si `work/piloto` ya existe, el comando falla a propósito para no sobrescribir: elige otro nombre.

### Paso 7: revisión
Entrega a otra persona tu interpretación, el CSV alterado y la bitácora. Pídele que repita el paso 3 solo con tus notas.

## Qué entregar
- [ ] Predicción escrita antes de ejecutar.
- [ ] Cálculo manual de una media de grupo.
- [ ] Comandos usados y sus salidas reales, incluidos los dos errores.
- [ ] Interpretación sin lenguaje causal.
- [ ] Declaración de en qué pasos usaste IA.

## Errores frecuentes
- **Editar `datasets/synthetic_learning.csv`.** Las pruebas del repositorio dependen de sus valores; trabaja siempre sobre una copia.
- **Ejecutar desde otra carpeta.** `run.py` y las rutas relativas de esta guía suponen la raíz del repositorio.
- **Confundir `loss` con un porcentaje.** Es una diferencia en puntos entre `autonomous` y `retention30`.
- **Dar por superado el paso 4 porque "salió un error".** Hay que leer el mensaje y comprobar que es el esperado: una ruta mal escrita también falla.
- **Concluir que un modo de práctica es mejor.** Los datos se inventaron; cualquier patrón fue puesto ahí.

<!-- pie:inicio -->
---

<div align="center">

**Pregunta · intenta · contrasta · defiende · corrige**

**[Inicio](../README.md)** · **[Índice](../curriculum/INDEX.md)** · **[Rutas](../docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](../docs/GLOSARIO.md)** · **[Fuentes](../docs/FUENTES.md)** · **[Roadmap](../docs/ROADMAP.md)** ·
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
