# [Título del trabajo]
Tipo: Data paper

Finalidad: Describir datos reutilizables, no afirmar resultados que no se analizaron.

Autoría humana: [completar]
Afiliación real: [completar]
Fecha y versión: [completar]
ORCID/DOI: [real o pendiente]

## Propósito
explica utilidad.
[Completar con evidencia.]

## Origen y obtención
documenta permisos.
[Completar con evidencia.]

## Diccionario
define variables y unidades.
[Completar con evidencia.]

## Control de calidad
registra faltantes y sesgos.
[Completar con evidencia.]

## Acceso y licencia
delimita reutilización.
[Completar con evidencia.]

## Referencias y versiones
identifica dataset.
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

Elige el data paper cuando has producido o curado un conjunto de datos que otras personas podrían reutilizar y lo valioso es documentarlo bien: qué contiene, cómo se obtuvo, qué calidad tiene y en qué condiciones se accede. No necesita un hallazgo. Sí necesita que los datos puedan ponerse a disposición, de forma abierta o controlada, y que exista un lugar de depósito con perspectiva de permanencia.

### Con qué no confundirlo

- **Paper empírico:** usa datos para defender una conclusión. El data paper describe los datos y se abstiene de afirmar resultados que no analizó.
- **Software paper:** el objeto reutilizable es el programa. Si entregas ambos, decide cuál es la contribución central.
- **README de un repositorio:** orienta el uso. El data paper añade procedencia, control de calidad, límites y forma de citación evaluables.

### Qué espera un revisor

- Propósito y usos previstos, junto con usos para los que los datos no sirven.
- Procedencia completa: fuente, periodo, instrumentos, transformaciones y código que produce la versión publicada.
- Diccionario de variables con nombre, definición, tipo, unidad, valores permitidos y codificación de faltantes.
- Controles de calidad ejecutados y sus resultados, incluidos errores conocidos que no se corrigieron.
- Análisis de privacidad y base para compartir: consentimiento, permisos, desidentificación y riesgo residual.
- Licencia, mecanismo de acceso, versión e identificador persistente cuando exista.

### Errores frecuentes

- **Desidentificación por borrado de nombres.** Combinaciones de fecha, lugar y atributos poco frecuentes pueden reidentificar.
- **Faltantes codificados como cero o como 999** sin documentarlo, que alteran cualquier media posterior.
- **Unidades implícitas**, obvias para quien recolectó y para nadie más.
- **Datos sintéticos no rotulados**, que terminan citados como observaciones reales.
- **Publicar datos de terceros** por el solo hecho de que eran accesibles en la web.
- **Actualizar el archivo sin cambiar la versión**, con lo que dos análisis que citan lo mismo usan cosas distintas.

### Control previo

1. Entrega archivo y diccionario a alguien ajeno y pídele que calcule un descriptivo simple sin preguntarte nada.
2. Comprueba automáticamente tipos, rangos, duplicados y número de faltantes por columna, y reporta la salida.
3. Regenera la versión publicable desde los datos de origen con el código documentado.
4. Revisa combinaciones de variables con pocas observaciones por riesgo de reidentificación.
5. Verifica licencia de cada fuente incorporada y compatibilidad con la licencia de salida.
6. Calcula sumas de verificación de los archivos, anota versión y escribe cómo citar el conjunto.
