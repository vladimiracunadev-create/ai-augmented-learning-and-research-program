<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C04 · Datos faltantes](B31C04-datos-faltantes.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C06 · Series de tiempo →](B31C06-series-de-tiempo.md) |
<!-- /nav -->

[← Bloque](README.md) · [Índice general](../INDEX.md) · [Guía del estudiante](../../docs/GUIA_DEL_ESTUDIANTE.md)

# B31C05 — Cuasiexperimentos

Bloque: Estadística aplicada · Tiempo sugerido: 4 horas (adaptable)
Objetivo: Estimar e informar un efecto con diferencias en diferencias o con regresión discontinua, atacando antes los supuestos que lo sostienen.

## Concepto y glosario
Un cuasiexperimento busca un efecto causal cuando hubo intervención pero no sorteo: usa en su lugar una fecha que afectó a unos y no a otros, o una regla con punto de corte. Qué es un efecto, un contrafactual y un confusor está en [B04C05 — Inferencia causal](../04-metodologia-cientifica/B04C05-inferencia-causal.md) y no se repite aquí.

**En palabras sencillas:** no pudiste hacer el experimento, así que buscas una situación en la que la vida hizo algo parecido y luego lo defiendes ante alguien desconfiado.

## Laboratorio guiado
Ejecuta el script del ejemplo trabajado, prediciendo antes cada línea, y después cambia `deriva=1.2` por `deriva=-1.2`.
Documenta insumos, decisiones, método, resultados y una limitación. Cuando uses una IA, pide pistas antes de una solución y registra el aporte humano.

## Caso de apertura

Catalina hace su tesis de magíster (caso ficticio). Su comuna puso tutorías de matemática en 20 colegios y dejó otros 20 sin ellas, y además da una beca a quien obtiene 60 puntos o más en un diagnóstico.

Su borrador compara promedios y todo se ve estupendo. Su directora le devuelve dos preguntas. ¿Y si esos colegios fueron elegidos porque ya venían mejorando? ¿Y cómo no van a tener mejores notas los becados, si la beca se la dan a quien sabe más?

> 💡 **Ejemplo breve.** Quien obtuvo 59 puntos y quien obtuvo 61 saben prácticamente lo mismo, pero solo la segunda persona recibió la beca. Si más adelante sus notas dan un salto justo ahí, cuesta explicarlo sin la beca.

![Arriba, dos grupos de colegios ficticios cuya brecha cambia tras la intervención, con el contrafactual de tendencias paralelas punteado. Abajo, una relación entre puntaje y nota que da un salto en el punto de corte de 60](../../assets/diagramas/clases/B31C05.svg)

## Conceptos clave en detalle

**Diferencias en diferencias (DD).** El cambio del grupo con intervención menos el cambio del grupo sin ella. *Definición operacional:* mismo desenlace en ambos grupos, antes y después. *Contraejemplo:* mirar solo a los tratados atribuye a la intervención lo que cambió para todos.

**Tendencias paralelas.** Supuesto de que, sin intervención, ambos grupos habrían cambiado lo mismo. No exige que partan iguales. *Definición operacional:* se escribe en palabras del caso y se muestran los periodos previos. *Contraejemplo:* «los grupos tenían el mismo promedio»; parecerse en nivel no dice que se movieran igual.

**Prueba placebo.** Aplicar el estimador donde no puede haber efecto. *Definición operacional:* finges una intervención anterior a la real, con datos previos, y esperas algo cercano a cero. *Contraejemplo:* incluir periodos en que la intervención ya funcionaba.

**Regresión discontinua (RD).** Comparación entre quienes quedaron justo a cada lado de un umbral que decide la intervención. *Definición operacional:* variable de asignación (un puntaje), umbral, regla conocida y casos suficientes en la **ventana**, la distancia al umbral dentro de la cual usas datos. *Contraejemplo:* comparar a todos los becados con todos los no becados; no son personas parecidas.

**Continuidad y no manipulación.** Supuesto de que todo lo demás varía suavemente al cruzar el umbral. Se rompe si la gente elige de qué lado caer. *Definición operacional:* averiguas quién podía mover el puntaje y cuentas casos a cada lado. *Contraejemplo:* un profesor que sube a 60 a quienes sacaron 58.

## Desarrollo

### Diferencias en diferencias: cuatro promedios

Cifras ficticias, puntaje promedio en matemática:

| | Antes | Después | Cambio |
|---|---:|---:|---:|
| Con tutoría | 57 | 65 | +8 |
| Sin tutoría | 58 | 62 | +4 |
| **Diferencia** | −1 | +3 | **+4** |

El contrafactual le presta al grupo con tutoría el cambio del otro: habría llegado a 61 y llegó a 65. La estimación es 4 puntos.

### Cómo se rompe

| Amenaza | Qué puedes hacer |
|---|---|
| El grupo tratado ya se despegaba antes | Graficar periodos previos y correr placebos |
| La gente reaccionó al anuncio | Averiguar cuándo se anunció |
| Llegó otro cambio a la vez, como un director nuevo | Reconstruir qué más pasó, con documentos |
| Se fueron los estudiantes más débiles | Contar matrícula por periodo |
| Ocho semestres de un colegio no son ocho colegios | Calcular la incertidumbre por colegio |

La última merece atención. Bertrand, Duflo y Mullainathan (2004) inventaron leyes inexistentes sobre datos reales de salarios y, con errores estándar convencionales, hasta el 45% de esas intervenciones de mentira salió «significativa» al 5%. La causa es la **correlación serial**: el valor de una unidad se parece al que tuvo antes, y tratar cada fila como información nueva inventa precisión. El script lo evita resumiendo cada colegio en un número y remuestreando colegios.

Mirar las tendencias previas ayuda y no certifica nada: Roth (2022) muestra que esas pruebas pueden tener poca potencia y que seguir solo cuando «pasan» puede distorsionar la estimación. Y si cada unidad empezó en una fecha distinta, hacen falta métodos que esta clase no cubre.

### Regresión discontinua: un salto en una línea

Dibuja el desenlace contra el puntaje. Si la beca tiene efecto, la nube de puntos **salta** al llegar a 60. El estimador ajusta una recta a cada lado, dentro de la ventana, y mide la distancia entre ambas en el umbral. Tres decisiones gobiernan el resultado:

- **La ventana.** Angosta, compara gente más parecida con menos casos. Amplia, gana casos y depende más de que la recta sirva. Se informan varias.
- **La forma de la curva.** Gelman e Imbens (2018) desaconsejan los polinomios globales de grado alto: dan estimaciones ruidosas, sensibles al grado y con intervalos de mala cobertura. Recomiendan ajustes locales lineales o cuadráticos.
- **La manipulación.** McCrary (2008) propuso una prueba basada en la densidad del puntaje. La versión casera es un histograma: un hueco justo antes del umbral y un montón justo después es mala señal.

## Ejemplo trabajado paso a paso

Simulamos los dos estudios de Catalina, así el efecto verdadero es conocido.

1. **Escribir qué es verdad.** La tutoría sube 4 puntos y la beca, 5. En un segundo mundo, los colegios tratados ya mejoraban 1,2 puntos más por semestre.
2. **Predecir** qué devolverá cada estimador.
3. **Ejecutar.** Guarda esto como `cuasi.py` y corre `uv run --no-project --with numpy==2.2.6 python cuasi.py` (o instala antes con `pip install numpy==2.2.6`).

   ```python
   import numpy as np

   EFECTO = 4.0
   rng = np.random.default_rng(3105)


   def colegios(deriva, n=40, sem=8, inicio=5):
       """Promedios ficticios: la mitad de los colegios recibe tutoría desde `inicio`."""
       trat = np.arange(n) < n // 2
       t = np.arange(1, sem + 1)
       y = rng.normal(55, 4, (n, 1)) + 1.0 * t + rng.normal(0, 2, (n, sem))
       y += trat[:, None] * (deriva * t + EFECTO * (t >= inicio))
       return y, trat, t


   def did(y, trat, t, inicio, hasta=8):
       antes, despues = t < inicio, (t >= inicio) & (t <= hasta)
       cambio = y[:, despues].mean(1) - y[:, antes].mean(1)  # un número por colegio
       return cambio[trat].mean() - cambio[~trat].mean(), cambio


   def informe(nombre, deriva):
       y, trat, t = colegios(deriva)
       est, c = did(y, trat, t, inicio=5)
       a, b = c[trat], c[~trat]
       bs = [rng.choice(a, a.size).mean() - rng.choice(b, b.size).mean() for _ in range(10_000)]
       lo, hi = np.percentile(bs, [2.5, 97.5])
       falso, _ = did(y, trat, t, inicio=3, hasta=4)
       print(f"{nombre}: DD = {est:5.2f}  IC 95 % [{lo:5.2f}; {hi:5.2f}]  placebo = {falso:5.2f}")


   print(f"efecto verdadero: {EFECTO:.2f}")
   informe("tendencias paralelas   ", deriva=0.0)
   informe("tendencias no paralelas", deriva=1.2)

   # Regresión discontinua: beca para quien obtiene 60 puntos o más
   n = 4000
   puntaje = rng.uniform(20, 100, n)
   beca = puntaje >= 60
   nota = 30 + 0.45 * puntaje + 5.0 * beca + rng.normal(0, 8, n)


   def rd(h):
       m = np.abs(puntaje - 60) < h
       x, d = puntaje[m] - 60, beca[m]
       X = np.column_stack([np.ones(m.sum()), d, x, x * d])
       coef, *_ = np.linalg.lstsq(X, nota[m], rcond=None)
       e = nota[m] - X @ coef
       inv = np.linalg.inv(X.T @ X)
       ee = np.sqrt((inv @ (X.T * e**2) @ X @ inv)[1, 1])  # error estándar robusto
       print(f"ventana ±{h:2d}: n = {m.sum():4d}  salto = {coef[1]:5.2f}  "
             f"IC 95 % [{coef[1] - 1.96 * ee:5.2f}; {coef[1] + 1.96 * ee:5.2f}]")


   print("\nefecto verdadero de la beca: 5.00")
   print(f"becados menos no becados, sin más: {nota[beca].mean() - nota[~beca].mean():5.2f}")
   for h in (5, 10, 20):
       rd(h)
   ```

4. **Leer la salida.**

   ```text
   efecto verdadero: 4.00
   tendencias paralelas   : DD =  4.39  IC 95 % [ 3.50;  5.25]  placebo =  0.56
   tendencias no paralelas: DD =  8.31  IC 95 % [ 7.39;  9.29]  placebo =  2.42

   efecto verdadero de la beca: 5.00
   becados menos no becados, sin más: 23.20
   ventana ± 5: n =  490  salto =  4.83  IC 95 % [ 1.91;  7.74]
   ventana ±10: n =  959  salto =  4.88  IC 95 % [ 2.86;  6.89]
   ventana ±20: n = 1955  salto =  4.80  IC 95 % [ 3.40;  6.19]
   ```

5. **DD con el supuesto cumplido.** Da 4,4, con un intervalo que contiene el 4 verdadero. El placebo, que finge la tutoría desde el semestre 3, da 0,6.
6. **DD con el supuesto roto.** Da 8,3, el doble, **con un intervalo igual de estrecho** que excluye la verdad. El intervalo mide ruido y el problema es de diseño. Quien avisa es el placebo: 2,4 puntos donde no había tutoría.
7. **RD.** La comparación ingenua da 23 puntos porque los becados sabían más desde antes. El salto en el umbral ronda 4,8 con las tres ventanas, y el intervalo se estrecha al entrar más casos.
8. **Redactar.** «Con datos sintéticos (semilla 3105), la regresión discontinua lineal local estimó un salto de 4,9 puntos en la nota final en el umbral de 60 (ventana ±10, n = 959, IC 95% con errores robustos: 2,9 a 6,9), similar con ventanas de ±5 y ±20. Se interpreta como efecto de la beca cerca del umbral, bajo el supuesto de continuidad».

## Qué sostiene la evidencia y qué no

Es firme que ambos estimadores aciertan cuando sus supuestos se cumplen y pueden errar por mucho cuando no. Si el supuesto vale en tu caso se discute con documentos: cómo se eligieron los colegios, quién corregía los diagnósticos. Este ejemplo no dice nada sobre tutorías ni becas reales.

## Ejercicios graduados

**Básico.** Datos ficticios. Bibliotecas que ampliaron su horario: 310 préstamos mensuales antes y 380 después. Bibliotecas que no: 450 antes y 480 después. Calcula el estimador DD y enuncia el supuesto sin usar la palabra «paralelas».

<details><summary>Solución</summary>

Cambios de +70 y +30: el estimador es 40. Supuesto: de no haber ampliado el horario, esas bibliotecas habrían sumado los mismos 30 préstamos que las otras, hasta 340. Con niveles de partida tan distintos, «crecer en el mismo porcentaje» sería otro supuesto y daría otra cifra.

</details>

**Intermedio.** Un artículo ficticio dice: «Con un polinomio de grado 6 hallamos un salto de 11 puntos (p = 0,03); con grados 2 a 5 no fue significativo». Escribe tres objeciones.

<details><summary>Solución</summary>

Un polinomio global puede fabricar un salto por cómo se dobla lejos del umbral; el resultado depende del grado; y el p = 0,03 se eligió entre varias especificaciones. Pediría un ajuste lineal local con ventanas declaradas.

</details>

**Avanzado.** Ejecuta esta variante, en la que la beca **no tiene ningún efecto**, la mitad del alumnado está motivado (eso sube 8 puntos la nota) y quien está motivado y sacó entre 55 y 60 consigue una recorrección que lo deja entre 60 y 62. Antes de correrla, predice el salto.

```python
import numpy as np
rng = np.random.default_rng(31055)
n = 4000
p = rng.uniform(20, 100, n)
motivado = rng.random(n) < 0.5
empuja = motivado & (p >= 55) & (p < 60)
p2 = np.where(empuja, rng.uniform(60, 62, n), p)
beca = p2 >= 60
nota = 30 + 0.45 * p + 8 * motivado + 0.0 * beca + rng.normal(0, 8, n)
for lo,hi in ((55,60),(60,65)):
    print(f"de {lo} a {hi}: {((p2>=lo)&(p2<hi)).sum()} personas")
h=10
m = np.abs(p2 - 60) < h
x, d = p2[m] - 60, beca[m]
X = np.column_stack([np.ones(m.sum()), d, x, x * d])
c, *_ = np.linalg.lstsq(X, nota[m], rcond=None)
e = nota[m] - X @ c
inv = np.linalg.inv(X.T @ X)
ee = np.sqrt((inv @ (X.T * e**2) @ X @ inv)[1, 1])
print(f"salto = {c[1]:.2f}  IC 95 % [{c[1]-1.96*ee:.2f}; {c[1]+1.96*ee:.2f}]")
```

<details><summary>Solución</summary>

Imprime:

```text
de 55 a 60: 135 personas
de 60 a 65: 370 personas
salto = 5.91  IC 95 % [3.81; 8.00]
```

El diseño «encuentra» casi 6 puntos para una beca que no hace nada: los motivados se concentraron justo encima del umbral y la continuidad se rompió. La pista estaba antes de estimar: 135 personas en los cinco puntos de abajo contra 370 en los cinco de arriba, con un puntaje original uniforme.

</details>

## Errores frecuentes

1. **Presentar el método como argumento.** Lo que se defiende es el contrafactual.
2. **Leer un intervalo estrecho como garantía.** Con un supuesto falso, te equivocas con mucha precisión.
3. **Contar filas en vez de unidades asignadas.** Si llegó por colegio, tienes 40 unidades.
4. **Generalizar fuera del umbral.** El efecto para quien sacó 60 no vale para quien sacó 25.

## Prueba de autonomía
Un caso ficticio: desde marzo, los centros de salud de una comuna envían un recordatorio por mensaje a las personas de 65 años o más para su control anual; quieres saber si aumenta la asistencia. Sin IA, propón un diseño de diferencias en diferencias y uno de regresión discontinua con esos mismos hechos, escribe el supuesto de cada uno, nombra una cosa concreta que lo rompería y di a qué personas se aplicaría cada estimación.

## Producto evaluable
Informe de dos páginas de un cuasiexperimento con datos sintéticos: regla de asignación, supuesto, script con semilla, estimación con intervalo, una comprobación del supuesto y alcance.

## Verificación
- ¿Se distingue lo que muestran los datos de lo que se supone?
- ¿La incertidumbre está calculada en la unidad a la que se asignó la intervención?
- ¿Puedes aplicar el diseño a otro caso sin IA?
- ¿Identificaste a quién no se aplica la conclusión?

## Profundización
Busca en tu disciplina un artículo que use DD o RD y localiza dónde enuncia el supuesto y con qué lo defiende. Registra autor, fecha, DOI o enlace, sección y estado de verificación.

## Rúbrica de la clase

| Criterio | Insuficiente | Logrado | Destacado |
|---|---|---|---|
| Asignación | Se ignora cómo ocurrió | Regla o fecha documentada | Identifica quién podía influir |
| Supuesto | Solo nombra el método | Escrito en palabras del caso | Dice qué lo desmentiría |
| Comprobación | Ninguna | Placebo o conteo en el umbral | Informa también lo que salió mal |
| Incertidumbre | Por filas o ausente | En la unidad correcta | Añade análisis de sensibilidad |
| Alcance | Efecto general | Tratados o cercanos al umbral | Propone cómo cubrir al resto |

## Fuentes de apoyo

- Bertrand, M., Duflo, E. y Mullainathan, S. (2004). *How much should we trust differences-in-differences estimates?* The Quarterly Journal of Economics, 119(1). [https://doi.org/10.1162/003355304772839588](https://doi.org/10.1162/003355304772839588) — Correlación serial en DD.
- Roth, J. (2022). *Pretest with caution: event-study estimates after testing for parallel trends*. American Economic Review: Insights, 4(3). [https://doi.org/10.1257/aeri.20210236](https://doi.org/10.1257/aeri.20210236) — Límites de probar tendencias previas.
- Gelman, A. e Imbens, G. (2018). *Why high-order polynomials should not be used in regression discontinuity designs*. Journal of Business & Economic Statistics, 37(3). [https://doi.org/10.1080/07350015.2017.1366909](https://doi.org/10.1080/07350015.2017.1366909) — Qué ajustar alrededor del umbral.
- McCrary, J. (2008). *Manipulation of the running variable in the regression discontinuity design: a density test*. Journal of Econometrics, 142(2). [https://doi.org/10.1016/j.jeconom.2007.05.005](https://doi.org/10.1016/j.jeconom.2007.05.005) — Sobre la prueba de densidad para detectar manipulación.

## Para seguir

- [B04C05 — Inferencia causal](../04-metodologia-cientifica/B04C05-inferencia-causal.md): los conceptos de base.
- [B31C06 — Series de tiempo](B31C06-series-de-tiempo.md): cuando hay muchos periodos y quizá ningún grupo de comparación.
- [Solución orientativa de esta clase](../../solutions/B31C05.md): ábrela solo después de haber intentado por tu cuenta la prueba de autonomía.

## Registro
Fecha, tiempo efectivo, asistencia empleada, evidencia, resultado autónomo, correcciones y fecha de evaluación diferida.

<!-- nav -->
| ⬅️ Anterior | 🧭 Clase 5 de 8 del bloque | Siguiente ➡️ |
|:--|:--:|--:|
| [← B31C04 · Datos faltantes](B31C04-datos-faltantes.md) | [Bloque 31](README.md) · [Índice](../INDEX.md) | [B31C06 · Series de tiempo →](B31C06-series-de-tiempo.md) |
<!-- /nav -->
