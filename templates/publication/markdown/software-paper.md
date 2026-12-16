# [Título del trabajo]
Tipo: Software paper

Finalidad: Describir software de utilidad científica y sus validaciones.

Autoría humana: [completar]
Afiliación real: [completar]
Fecha y versión: [completar]
ORCID/DOI: [real o pendiente]

## Problema y antecedentes
explica necesidad.
[Completar con evidencia.]

## Arquitectura
describe componentes.
[Completar con evidencia.]

## Disponibilidad
indica versión y licencia.
[Completar con evidencia.]

## Validación
muestra pruebas y benchmarks.
[Completar con evidencia.]

## Limitaciones
expone entorno y supuestos.
[Completar con evidencia.]

## Citación
enlaza código y fuentes.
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

Elige el software paper cuando has desarrollado un programa o biblioteca de utilidad científica, otras personas pueden obtenerlo y probarlo, y puedes mostrar que hace correctamente lo que declara. Es la forma de documentar y hacer citable ese trabajo. Algunos destinos especializados exigen código abierto, pruebas, documentación o un historial mínimo de desarrollo: lee sus criterios vigentes antes de escribir.

### Con qué no confundirlo

- **Informe técnico:** registra una implementación, aunque nadie externo vaya a usarla. El software paper se dirige a potenciales usuarios científicos.
- **Paper empírico:** defiende un hallazgo obtenido con ayuda del software. Aquí el objeto de evaluación es el software.
- **Documentación de uso:** enseña a operar. El paper explica la necesidad, el diseño, la validación y los límites.

### Qué espera un revisor

- Una necesidad concreta y comparación justa con herramientas existentes, incluido cuándo conviene usar otra.
- Arquitectura descrita al nivel necesario para juzgar decisiones, sin convertirla en recorrido por archivos.
- Disponibilidad: repositorio, versión archivada, licencia, requisitos e instrucciones de instalación que funcionen.
- Validación contra resultados conocidos, soluciones analíticas o implementaciones de referencia, además de pruebas unitarias.
- Limitaciones: tamaños soportados, supuestos numéricos, plataformas probadas.
- Forma de citación ligada a una versión y reconocimiento de contribuyentes y dependencias.

### Errores frecuentes

- **Pruebas que solo comprueban que no hay excepción.** Un programa puede terminar sin errores y devolver números equivocados.
- **Comparación contra una versión mal configurada** del competidor.
- **Describir la rama principal**, que cambiará, en lugar de una versión etiquetada.
- **Instalación que depende de la máquina del autor**, con pasos no escritos.
- **Licencia ausente.** Que el código sea visible no autoriza a reutilizarlo.
- **Código generado con IA sin revisar** en cuanto a corrección, seguridad y compatibilidad de licencias, o sin declarar cuando la política lo exige.
- **Prometer funciones planificadas** como si existieran.

### Control previo

1. Instala en un entorno limpio copiando solo los comandos del texto.
2. Ejecuta la batería de pruebas y el ejemplo del artículo, y compara su salida con la impresa.
3. Verifica al menos un resultado contra una referencia independiente del propio software.
4. Etiqueta la versión descrita y comprueba que repositorio, paper y forma de citación nombren la misma.
5. Revisa licencia propia y de dependencias, y busca credenciales en el historial antes de hacer público el repositorio.
6. Pide a un posible usuario que intente resolver una tarea suya y anota dónde se detuvo.
