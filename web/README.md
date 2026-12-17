# Sitio web

<!-- figura:inicio -->
![Mapa de la página: Sitio web](../assets/diagramas/paginas/web--readme.svg)
<!-- figura:fin -->

El sitio se genera desde los mismos `.md` del repositorio: no hay una segunda copia del curso. Se publica solo en GitHub Pages con cada push a `main` (`.github/workflows/pages.yml`).

Para verlo en tu equipo, desde la raíz del repositorio:

```bash
python3 web/preparar.py
```

```bash
cd dist/sitio && uvx --with 'mkdocs-material==9.6.*' --with 'mkdocs<2' mkdocs serve
```

`preparar.py` usa solo la biblioteca estándar. MkDocs y Material for MkDocs se descargan únicamente para construir el sitio; no hacen falta para estudiar ni para ejecutar el programa.
