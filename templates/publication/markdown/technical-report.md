# [Título del trabajo]
Tipo: Informe técnico

Finalidad: Documentar una investigación o implementación con trazabilidad.

Autoría humana: [completar]
Afiliación real: [completar]
Fecha y versión: [completar]
ORCID/DOI: [real o pendiente]

## Objetivo y contexto
delimita problema.
[Completar con evidencia.]

## Requisitos y diseño
explica decisiones.
[Completar con evidencia.]

## Procedimiento
indica versiones y comandos.
[Completar con evidencia.]

## Resultados
aporta medidas con unidades.
[Completar con evidencia.]

## Limitaciones
reporta fallas.
[Completar con evidencia.]

## Anexos y fuentes
permite reconstrucción.
[Completar con evidencia.]

## Declaraciones
Declaraciones: contribuciones, asistencia IA, conflictos, permisos, ética y datos/código (según corresponda). Estado: borrador hasta recibir revisión pertinente.

## Lista de verificación
- [ ] Fuentes abiertas y verificadas
- [ ] Métodos y resultados reproducibles cuando corresponda
- [ ] Identidad, permisos, datos y licencias correctos
- [ ] Revisión humana y política del destino comprobadas

## Guía de este tipo

Material de orientación: bórralo de tu copia antes de entregar. Prevalecen siempre los requisitos vigentes de tu institución o del destino.

### Cuándo elegirlo

Elige el informe técnico cuando necesitas dejar constancia trazable de una investigación, un ensayo o una implementación para que otra persona pueda entenderla, auditarla, mantenerla o continuarla. No requiere una contribución general al conocimiento: su valor está en la exactitud sobre qué se hizo, en qué condiciones y con qué resultado. También es el formato adecuado para documentar un intento que no funcionó.

### Con qué no confundirlo

- **Software paper:** argumenta la utilidad científica de un software ante una comunidad y su validación. El informe puede tratar de una versión interna de interés local.
- **White paper:** recomienda un curso de acción a decisores. El informe puede contener recomendaciones, pero su núcleo es el registro.
- **Memoria de título:** evalúa competencias de una persona para titularse. El informe evalúa o describe un trabajo.

### Qué espera un revisor

- Objetivo y contexto que permitan leerlo dentro de dos años sin conocer al equipo.
- Requisitos y diseño, con decisiones y alternativas descartadas.
- Procedimiento reproducible: entorno, versiones, configuración, comandos y orden de ejecución.
- Resultados con unidades, condiciones de medición y número de repeticiones.
- Separación entre lo observado, lo inferido y lo supuesto.
- Limitaciones operativas: qué no se probó, qué falla y bajo qué carga o entrada.
- Identificador, fecha, versión y responsable del documento.

### Errores frecuentes

- **Narración cronológica del proyecto**, donde el resultado está enterrado en la página veinte.
- **Versiones ausentes:** "se usó Python" no permite reconstruir nada.
- **Mediciones sin condiciones:** un tiempo de ejecución sin hardware, tamaño de entrada ni repeticiones no es comparable.
- **Salidas editadas o idealizadas**, o descritas por un asistente sin haber ejecutado el comando.
- **Causa raíz afirmada sin prueba:** se corrigieron tres cosas a la vez, el fallo desapareció y se atribuye a una.
- **Secretos en anexos:** archivos de configuración con claves, direcciones internas o datos de usuarios.

### Control previo

1. Escribe un resumen de diez líneas con objetivo, resultado principal y limitación principal, y ponlo al inicio.
2. Pide a otra persona que siga el procedimiento en una copia limpia y anota dónde tuvo que preguntarte.
3. Cruza cada requisito con su resultado o con la razón por la que no se evaluó.
4. Pega salidas reales, con comando, fecha y entorno.
5. Pasa una búsqueda de credenciales y datos personales por el documento y sus anexos.
6. Indica licencia, destinatarios permitidos y cómo reportar un error en el informe.
