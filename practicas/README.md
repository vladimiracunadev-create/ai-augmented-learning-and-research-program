# 🧪 Prácticas con datos reales de Chile

<!-- figura:inicio -->
![Mapa de la página: Prácticas con datos reales de Chile](../assets/diagramas/paginas/practicas--readme.svg)
<!-- figura:fin -->

[← README principal](../README.md) · [Empieza aquí](../docs/EMPIEZA-AQUI.md) · [Índice de clases](../curriculum/INDEX.md)

En las clases se practica sobre todo con datos inventados, porque así se ve una idea a la vez. Estas tres prácticas usan **datos públicos de verdad**, con sus trampas incluidas. Cada una parte con una pregunta que parece fácil.

| Práctica | La pregunta | Qué vas a practicar | Datos | Tiempo |
|:--:|---|---|---|---:|
| [🏫 1](01-colegios.md) | ¿Cuántos alumnos tiene un colegio en Chile? | pandas, limpieza, promedio y mediana | Mineduc, 2025 | 2 h |
| [🏥 2](02-camas-uci.md) | ¿Qué le pasó a las UCI en la pandemia? | Tasas, denominadores, regresión lineal | Minsal, 2017–2025 | 2 h 30 |
| [📈 3](03-correlacion-espuria.md) | ¿Los celulares hicieron rico a Chile? | Series de tiempo, correlación y causalidad | Banco Mundial, 1990–2024 | 2 h |

## Cómo prepararte

1. Descarga el repositorio: en [GitHub](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program), botón **Code → Download ZIP**, y descomprímelo. Si usas Git, clónalo.
2. Instala [uv](https://docs.astral.sh/uv/).
3. Abre una terminal en la carpeta `practicas` y lanza JupyterLab:

```bash
uv run --no-project --with jupyterlab --with pandas --with statsmodels jupyter lab
```

4. Crea un cuaderno nuevo **dentro de `practicas`** y ve copiando cada paso en una celda. El código busca los datos en la carpeta `datos/`.

## Cómo sacarles provecho

- **Predice antes de ejecutar.** Cada práctica te pide escribir qué esperas. Si te lo saltas, todo te va a parecer obvio después.
- **Las salidas que ves aquí son reales**: se vuelven a calcular automáticamente cada vez que cambia una práctica. Si a ti te sale otra cosa, revisa primero la versión de pandas (están hechas con pandas 3).
- **Termina escribiendo.** Un análisis que no puedes contar en un párrafo todavía no está terminado.
