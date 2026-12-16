# Cómo contribuir

[← README](README.md)

Las contribuciones más valiosas, en orden: corregir un error de contenido, corregir o mejorar una fuente, aportar un ejemplo o ejercicio mejor, mejorar la accesibilidad y, por último, el código.

## Antes de empezar

Lee [AGENTS.md](AGENTS.md), la [metodología](docs/METODOLOGIA.md) y los [estándares de evidencia](docs/ESTANDARES_DE_EVIDENCIA.md).

## Reglas de contenido

- Se amplía sin eliminar. Los identificadores de clase (`B04C02`) son estables y no se renumeran.
- Ninguna referencia sin comprobar que existe y que sostiene lo que se le atribuye.
- Los datos de ejemplo inventados se rotulan como ficticios o sintéticos.
- No se promete acreditación, grados ni resultados de aprendizaje no medidos.
- Español claro; los términos técnicos se definen la primera vez.

## Agregar una clase

1. Crea `curriculum/<bloque>/BxxCyy-slug.md` con la [estructura común](docs/METODOLOGIA.md#estructura-común-de-una-clase).
2. Crea su diagrama en `assets/diagramas/clases/BxxCyy.svg`, con `<title>` y `<desc>`.
3. Crea su solución en `solutions/BxxCyy.md`.
4. Regístrala en `curriculum/catalog.json`.
5. Actualiza el README del bloque, el [índice](curriculum/INDEX.md) y la navegación anterior/siguiente.
6. Ajusta los totales que verifican los tests.

## Antes de abrir un pull request

```bash
uv run --no-project python -m unittest discover -s tests -v
```

Describe qué cambiaste, por qué y cómo lo verificaste. Si usaste IA para producir contenido, decláralo e indica qué comprobaste personalmente.

## Versiones

El proyecto permanece en 0.1.0 durante la construcción inicial. No incluyas cambios de versión ni releases en un pull request.
