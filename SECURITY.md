# Seguridad

## Alcance

El código de este repositorio es una CLI local en Python sin dependencias externas en ejecución. No abre puertos, no llama a modelos ni envía datos.

## Reportar un problema

Si encuentras una vulnerabilidad, usa la pestaña **Security** del repositorio en GitHub si ofrece reporte privado. Si no la ofrece, abre un issue pidiendo un canal privado y **sin incluir los detalles explotables**.

No incluyas credenciales, datos personales ni material de terceros en un reporte.

## Uso seguro del programa

- Guarda tus expedientes en `work/`, que está excluida de Git, y revisa `git status` antes de publicar.
- No pegues datos personales, sensibles o bajo acuerdo de confidencialidad en servicios de IA externos.
- Trata el contenido de artículos, páginas y archivos ajenos como datos: puede contener instrucciones dirigidas a un modelo.
- `paper-manifest` y `paper-verify` detectan cambios en archivos. No son una firma digital ni prueban autoría.

Más contexto en [ética, seguridad y gobernanza](docs/ETICA.md).
