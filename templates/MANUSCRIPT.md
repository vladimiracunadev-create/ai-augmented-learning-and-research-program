# Manuscrito
- Título, autoría humana y afiliación real:
- Resumen, pregunta, contribución propuesta:
- Introducción y antecedentes verificados:
- Métodos, ética, datos y análisis:
- Resultados y artefactos reproducibles:
- Discusión, explicaciones alternativas, límites:
- Conclusiones proporcionales a evidencia:
- Declaración de IA, conflictos y financiación:
- Disponibilidad de datos/código, licencias y referencias:

## Cómo completar esta plantilla
- **Título, autoría humana y afiliación real:** el título nombra pregunta o hallazgo sin prometer más. La afiliación solo figura si existe y puedes usarla.
- **Resumen, pregunta, contribución propuesta:** escribe el resumen al final. La contribución se formula como propuesta hasta que otras personas la evalúen.
- **Introducción y antecedentes verificados:** solo fuentes que abriste. Termina diciendo qué falta saber.
- **Métodos, ética, datos y análisis:** detalle suficiente para repetir. Indica qué revisión ética aplicaba y qué ocurrió realmente.
- **Resultados y artefactos reproducibles:** cifras con unidades, denominador e incertidumbre, y la ruta o comando que las produce.
- **Discusión, explicaciones alternativas, límites:** al menos una explicación rival seria y qué la distinguiría.
- **Conclusiones proporcionales a evidencia:** revisa los verbos. Un diseño descriptivo no permite "mejora" ni "causa".
- **Declaración de IA, conflictos y financiación:** consistente con tu registro de asistencia. Si no hubo financiación, dilo.
- **Disponibilidad de datos/código, licencias y referencias:** dónde están, bajo qué condiciones y qué no puede compartirse.

El comando `paper-init` copia esta plantilla como `manuscript.md` en el expediente nuevo.

## Ejemplo ficticio completado
- Título, autoría humana y afiliación real: "Cálculo de brechas asistido-autónomo en un dataset didáctico"; Persona A (ficticia); sin afiliación.
- Resumen, pregunta, contribución propuesta: se muestra cómo calcular una brecha por grupo en datos sintéticos; la contribución es un procedimiento docente.
- Introducción y antecedentes verificados: pendiente de revisión bibliográfica; no se afirma novedad.
- Métodos, ética, datos y análisis: nueve filas inventadas, medias por grupo; sin participantes.
- Resultados y artefactos reproducibles: brecha media de 23,67 puntos en `ia_directa` (n = 3 filas sintéticas), obtenida con `python run.py report datasets/synthetic_learning.csv`.
- Discusión, explicaciones alternativas, límites: la diferencia fue construida al inventar los datos; no informa nada sobre estudiantes.
- Conclusiones proporcionales a evidencia: el procedimiento calcula lo que declara calcular.
- Declaración de IA, conflictos y financiación: asistencia IA en redacción, revisada; sin financiación.
- Disponibilidad de datos/código, licencias y referencias: incluidos en el repositorio del programa, sujetos a su archivo LICENSE; sin referencias externas.

## Errores frecuentes
- **Resumen más fuerte que los resultados.**
- **Cifras copiadas a mano** que dejan de coincidir con el análisis tras una corrección.
- **Límites genéricos** ("se necesitan más estudios") en lugar de los que afectan a esta conclusión.
- **Declaraciones omitidas porque son negativas.** "Sin financiación" también es información.
