# Protocolo de investigación
- ID, versión, fecha, responsable:
- Pregunta y alcance:
- Motivación y revisión de literatura verificable:
- Hipótesis o preguntas exploratorias:
- Variables, definiciones operacionales, unidades:
- Población/datos, criterios de inclusión/exclusión:
- Ética, permisos, privacidad y licencias:
- Diseño, comparación, controles, sesgos:
- Tamaño muestral y justificación, si corresponde:
- Plan de análisis, métricas, incertidumbre, faltantes:
- Criterios de éxito, refutación y detención:
- Entorno, código, versiones y semillas:
- Revisión y autorización humana:
- Cambios después de preregistro, fecha y razón:

## Cómo completar esta plantilla
- **ID, versión, fecha, responsable:** la versión cambia con cada modificación de fondo.
- **Pregunta y alcance:** una oración, más lo que queda expresamente fuera.
- **Motivación y revisión de literatura verificable:** por qué importa y qué fuentes abiertas lo respaldan.
- **Hipótesis o preguntas exploratorias:** decide cuál de las dos es. No conviertas después una exploración en hipótesis previa.
- **Variables, definiciones operacionales, unidades:** cómo se mide cada cosa, con qué instrumento y en qué escala.
- **Población/datos, criterios de inclusión/exclusión:** fijados antes de ver resultados.
- **Ética, permisos, privacidad y licencias:** qué se requiere, a quién se consultó y qué está pendiente.
- **Diseño, comparación, controles, sesgos:** contra qué se compara y qué explicación rival cubre cada control.
- **Tamaño muestral y justificación:** el razonamiento, o por qué no aplica.
- **Plan de análisis, métricas, incertidumbre, faltantes:** análisis principal nombrado; lo demás, secundario.
- **Criterios de éxito, refutación y detención:** qué resultado apoya, cuál contradice y cuál obliga a parar.
- **Entorno, código, versiones y semillas:** lo necesario para ejecutar en otro computador.
- **Revisión y autorización humana:** nombre y fecha reales, o "pendiente".
- **Cambios después de preregistro:** tabla de desviaciones con fecha, razón y si se habían visto datos.

El comando `paper-init` copia esta plantilla como `protocol.md`. Guardar un archivo local no equivale a preregistrarlo en un registro público.

## Ejemplo ficticio completado
- ID, versión, fecha, responsable: P-EJ-01, v1, 2030-08-01, Persona A (ficticia).
- Pregunta y alcance: ¿el orden de dos ejercicios cambia el puntaje en una prueba corta? Fuera: efectos a largo plazo.
- Motivación y revisión de literatura verificable: pendiente.
- Hipótesis o preguntas exploratorias: exploratoria.
- Variables, definiciones operacionales, unidades: aciertos en una prueba de 10 ítems (0–10).
- Población/datos, criterios de inclusión/exclusión: datos sintéticos; se excluyen filas sin puntaje.
- Ética, permisos, privacidad y licencias: sin participantes en esta etapa.
- Diseño, comparación, controles, sesgos: orden AB frente a BA, misma prueba; riesgo de aprendizaje entre ejercicios.
- Tamaño muestral y justificación, si corresponde: no aplica al ensayo sintético.
- Plan de análisis, métricas, incertidumbre, faltantes: diferencia de medias con intervalo; faltantes contados y reportados.
- Criterios de éxito, refutación y detención: se detiene si el código no recupera una diferencia plantada de 2 puntos.
- Entorno, código, versiones y semillas: Python 3.11, biblioteca estándar, semilla 7.
- Revisión y autorización humana: pendiente.
- Cambios después de preregistro, fecha y razón: no hubo preregistro.

## Errores frecuentes
- **Escribir el plan de análisis después de mirar los datos.**
- **Criterio de refutación ausente**, con lo que cualquier resultado "apoya".
- **Exclusiones abiertas** del tipo "se eliminarán valores atípicos", sin regla.
- **Marcar ética como "no aplica"** sin haber preguntado.
- **Editar la v1 en vez de registrar la desviación.**
