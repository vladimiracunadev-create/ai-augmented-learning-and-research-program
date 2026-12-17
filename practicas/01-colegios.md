# 🏫 Práctica 1 · ¿Cuántos alumnos tiene un colegio en Chile?

<!-- figura:inicio -->
![Mapa de la página: Práctica 1 · ¿Cuántos alumnos tiene un colegio en Chile?](../assets/diagramas/paginas/practicas--01-colegios.svg)
<!-- figura:fin -->

[← Todas las prácticas](README.md) · Unas 2 horas · pandas, limpieza y estadística descriptiva

Antes conviene haber hecho [Limpieza y documentación de datos](../curriculum/07-laboratorios/B07C04-limpieza-y-documentacion-de-datos.md), [Estadística descriptiva](../curriculum/07-laboratorios/B07C02-estadistica-descriptiva-e-incertidumbre.md) y [pandas y Jupyter](../curriculum/37-herramientas-de-analisis/B37C01-pandas-y-jupyter.md).

## Los datos

[`datos/colegios-2025.csv`](datos/colegios-2025.csv) viene del resumen oficial de matrícula 2025 del Ministerio de Educación ([procedencia y licencia](datos/README.md)). Una fila por establecimiento.

| Columna | Qué es | Valores |
|---|---|---|
| `rbd` | Identificador del establecimiento | número |
| `region`, `comuna` | Dónde está | texto, tal como viene |
| `dependencia` | Quién lo administra | 1 municipal · 2 particular subvencionado · 3 particular pagado · 4 administración delegada · 5 Servicio Local de Educación |
| `rural` | Zona | 0 urbano · 1 rural |
| `estado` | Situación del establecimiento | 1 funcionando · 2 en receso · 3 cerrado · 4 autorizado sin matrícula |
| `matricula` | Alumnos matriculados | número |

## Antes de tocar nada

Escribe en un papel: **¿cuántos alumnos crees que tiene un colegio típico en Chile?** Un número. Lo vas a necesitar al final.

## Paso 1 · La respuesta rápida

```python
import pandas as pd

c = pd.read_csv("datos/colegios-2025.csv")
print("filas:", len(c))
print("promedio de alumnos:", round(c["matricula"].mean()))
print("mediana de alumnos:", round(c["matricula"].median()))
```

Sale esto:

```text
filas: 16768
promedio de alumnos: 211
mediana de alumnos: 51
```

Ya tienes un número. Antes de creerle: la mediana es cuatro veces menor que el promedio. **¿Qué tendría que haber en la tabla para que eso pase?** Piénsalo un minuto antes de seguir.

## Paso 2 · Mirar qué es cada fila

```python
import pandas as pd

c = pd.read_csv("datos/colegios-2025.csv")
nombres = {1: "funcionando", 2: "en receso", 3: "cerrado", 4: "autorizado sin matrícula"}
c["situacion"] = c["estado"].map(nombres)
t = c.groupby("situacion")["matricula"].agg(establecimientos="size", alumnos="sum")
print(t.to_string())
print()
print("funcionando, pero con 0 alumnos:", ((c["estado"] == 1) & (c["matricula"] == 0)).sum())
```

Sale esto:

```text
                          establecimientos  alumnos
situacion                                          
autorizado sin matrícula                78        0
cerrado                               3870        3
en receso                              782       54
funcionando                          12038  3541783

funcionando, pero con 0 alumnos: 1093
```

La tabla es un **registro de establecimientos**, incluidos miles que ya no existen como colegios. Nadie se equivocó al publicarla: sirve para otra pregunta. Y hay un segundo detalle: más de mil figuran funcionando y tienen cero alumnos en este archivo.

## Paso 3 · Decidir, y dejarlo escrito

La población de interés la defines tú. Aquí: **establecimientos funcionando y con al menos un alumno**.

```python
import pandas as pd

c = pd.read_csv("datos/colegios-2025.csv")
pasos = [("registro completo", c)]
f = c[c["estado"] == 1]
pasos.append(("solo funcionando", f))
f = f[f["matricula"] > 0]
pasos.append(("y con alumnos", f))

for nombre, d in pasos:
    m = d["matricula"]
    print(f"{nombre:18} n = {len(d):6}   promedio = {m.mean():5.0f}   mediana = {m.median():5.0f}   alumnos = {m.sum()}")
```

Sale esto:

```text
registro completo  n =  16768   promedio =   211   mediana =    51   alumnos = 3541840
solo funcionando   n =  12038   promedio =   294   mediana =   140   alumnos = 3541783
y con alumnos      n =  10945   promedio =   324   mediana =   175   alumnos = 3541783
```

Fíjate en la última columna: sacaste casi 6.000 filas y **prácticamente ningún alumno**. Esa es la comprobación que te dice que la limpieza hizo lo que querías. En tu informe va una frase así: *«Se excluyeron 5.823 establecimientos en receso, cerrados, autorizados sin matrícula o sin alumnos registrados»*.

## Paso 4 · Un promedio esconde dos países

```python
import pandas as pd

c = pd.read_csv("datos/colegios-2025.csv")
f = c[(c["estado"] == 1) & (c["matricula"] > 0)].copy()
f["zona"] = f["rural"].map({0: "urbana", 1: "rural"})
t = f.groupby("zona")["matricula"].agg(colegios="size", alumnos="sum", mediana="median")
t["% colegios"] = (100 * t["colegios"] / t["colegios"].sum()).round(1)
t["% alumnos"] = (100 * t["alumnos"] / t["alumnos"].sum()).round(1)
print(t.to_string())
```

Sale esto:

```text
        colegios  alumnos  mediana  % colegios  % alumnos
zona                                                     
rural       3089   273871     36.0        28.2        7.7
urbana      7856  3267912    286.0        71.8       92.3
```

Más de uno de cada cuatro colegios es rural, y entre todos reúnen menos de uno de cada diez alumnos. «El colegio típico» y «el colegio al que va el alumno típico» son preguntas distintas.

## Ahora tú

**1.** Calcula la mediana de matrícula por `dependencia`. ¿Qué tipo de colegio es el más grande?

<details><summary>Comprueba tu respuesta</summary>

`f.groupby("dependencia")["matricula"].median()`. Administración delegada tiene la mediana más alta (unos 600, pero son solo 70 establecimientos) y le siguen los particulares pagados (461). Municipales, 149. Si informaste la mediana sin el n, agrégalo: 70 colegios no pesan lo mismo que 5.379.

</details>

**2.** Ordena los colegios de menor a mayor. ¿Qué porcentaje de los alumnos está en la mitad más pequeña?

<details><summary>Comprueba tu respuesta</summary>

`m = f["matricula"].sort_values()` y luego `100 * m.iloc[:len(m)//2].sum() / m.sum()`. Alrededor del **10%**: la mitad de los colegios educa a uno de cada diez alumnos.

</details>

**3.** Vuelve a tu papel. Escribe un párrafo de cuatro líneas que conteste «¿cuántos alumnos tiene un colegio típico en Chile?», con el número, la población a la que se refiere, la fuente y el año. Pásaselo a alguien: ¿puede saber a quiénes dejaste fuera?

## Lo que estos datos no permiten decir

- Nada sobre **calidad**: no hay resultados de aprendizaje aquí.
- Nada sobre **por qué** un colegio es chico o cerró.
- Nada sobre **alumnos individuales**: la unidad es el establecimiento. Inferir de uno a otro es la falacia ecológica.
