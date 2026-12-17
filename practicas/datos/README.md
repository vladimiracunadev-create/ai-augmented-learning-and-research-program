# Procedencia y licencia de los datos

<!-- figura:inicio -->
![Mapa de la página: Procedencia y licencia de los datos](../../assets/diagramas/paginas/practicas--datos--readme.svg)
<!-- figura:fin -->

[← Prácticas](../README.md)

Los tres archivos son **extractos** de datos públicos, descargados el 17 de diciembre de 2026. Cada uno conserva la licencia de su fuente: la licencia del contenido del programa (CC BY-NC-SA 4.0) **no se aplica a estos datos**. Ningún organismo de los citados avala este material.

| Archivo | Fuente | Licencia | Qué se le hizo |
|---|---|---|---|
| `colegios-2025.csv` | Ministerio de Educación de Chile, Centro de Estudios. [Resumen de matrícula por establecimiento educacional, 2025](https://datosabiertos.mineduc.cl/resumen-de-matricula-por-establecimiento-educacional/) | CC BY, según la [ficha en datos.gob.cl](https://datos.gob.cl/dataset/resumen-de-matricula-por-establecimiento) | Se conservaron 7 columnas y se les cambió el nombre. Todas las filas, sin filtrar ni corregir |
| `camas-2017-2025.csv` | Ministerio de Salud de Chile, DEIS. [Indicadores hospitalarios REM20](https://datos.gob.cl/dataset/indicadores-hospitalarios-rem20), corte del 25 de noviembre de 2026 | CC0, según la misma ficha | Se conservaron los años 2017 a 2025, las áreas 330 y 405 y 8 columnas, con nombre nuevo. Valores sin corregir, incluidos los nombres de área con espacios |
| `chile-pib-celulares.csv` | Banco Mundial, [World Development Indicators](https://data.worldbank.org/country/chile): `NY.GDP.PCAP.KD` (cuentas nacionales del Banco Mundial y la OCDE) e `IT.CEL.SETS.P2` (Unión Internacional de Telecomunicaciones) | [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses), según los metadatos de ambos indicadores | Se conservaron esos dos indicadores para Chile desde 1990, en formato de una fila por año y redondeados a 2 decimales |

## Archivos originales

Por si quieres repetir el extracto. Los organismos actualizan sus archivos, así que puede que ya no sean idénticos.

| Original | SHA-256 |
|---|---|
| `Resumen_Matricula_EE_2025.rar` | `5f0736b02f0e640d5dd255d9bab69220d36ad20b4f55a158913abc2f2c10d9af` |
| `indicadores_rem20_20261125.csv` | `355540c029d1ba139f5e5abbca702ef68840635f2f08b83a7257a20272d81085` |
| `API_CHL_DS2_en_csv_v2_3460.zip` | `36bd410261c210151cdc0cd228f2c4384564dee622baba427901068eedc4c14b` |
