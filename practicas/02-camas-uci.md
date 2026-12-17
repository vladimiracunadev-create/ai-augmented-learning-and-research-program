# 🏥 Práctica 2 · ¿Qué le pasó a las UCI en la pandemia?

<!-- figura:inicio -->
![Mapa de la página: Práctica 2 · ¿Qué le pasó a las UCI en la pandemia?](../assets/diagramas/paginas/practicas--02-camas-uci.svg)
<!-- figura:fin -->

[← Todas las prácticas](README.md) · Unas 2 horas y media · tasas, gráficos mentales y regresión lineal

Antes conviene haber hecho [Visualización honesta](../curriculum/07-laboratorios/B07C05-visualizacion-honesta.md) y [Regresión lineal](../curriculum/31-estadistica-aplicada/B31C01-regresion-lineal.md).

## Los datos

[`datos/camas-2017-2025.csv`](datos/camas-2017-2025.csv) viene de los indicadores hospitalarios REM20 del Ministerio de Salud ([procedencia y licencia](datos/README.md)). Una fila por **hospital, área y mes**. El extracto trae dos áreas: cuidados intensivos de adultos (código 405) y pensionado (330).

| Columna | Qué es |
|---|---|
| `anio`, `mes` | Cuándo |
| `cod_hospital`, `hospital` | Qué establecimiento |
| `cod_area`, `area` | Qué área funcional, con su código y su nombre tal como viene |
| `dias_disponibles` | Días-cama disponibles: 10 camas abiertas 30 días son 300 |
| `dias_ocupados` | Días-cama con un paciente |

## Antes de tocar nada

Haz dos predicciones por escrito. Entre 2019 y 2021, en las UCI de adultos: **¿por cuánto se multiplicaron las camas?** ¿Y **la tasa de ocupación subió o bajó?**

## Paso 1 · Primero, desconfía de los nombres

```python
import pandas as pd

d = pd.read_csv("datos/camas-2017-2025.csv")
for (codigo, area), filas in d.groupby(["cod_area", "area"]).size().items():
    print(codigo, repr(area), filas)
```

Sale esto:

```text
330 'Área Pensionado' 5121
330 'Área Pensionado ' 959
405 'Área Cuidados Intensivos Adultos ' 6223
```

Dos códigos y **tres nombres**: uno tiene un espacio de más o de menos. Si hubieras agrupado por `area`, tendrías dos «Pensionado» distintos y ningún error que te avisara. Regla: se agrupa por código y el nombre se usa para mostrar.

## Paso 2 · Las camas

```python
import pandas as pd

d = pd.read_csv("datos/camas-2017-2025.csv")
u = d[d["cod_area"] == 405]
mes = u.groupby(["anio", "mes"], as_index=False)["dias_disponibles"].sum()
dias = pd.to_datetime(dict(year=mes["anio"], month=mes["mes"], day=1)).dt.days_in_month
mes["camas"] = (mes["dias_disponibles"] / dias).round().astype(int)

for _, f in mes[mes["anio"].between(2019, 2022) & mes["mes"].isin([1, 5, 9])].iterrows():
    print(f"{f.anio}-{f.mes:02}  {f.camas:5}  {'█' * (f.camas // 60)}")
peak = mes.loc[mes["camas"].idxmax()]
print(f"\nmáximo: {peak.camas} camas, en {peak.anio}-{peak.mes:02}")
```

Sale esto:

```text
2019-01    623  ██████████
2019-05    631  ██████████
2019-09    632  ██████████
2020-01    630  ██████████
2020-05   1209  ████████████████████
2020-09   1559  █████████████████████████
2021-01   1491  ████████████████████████
2021-05   2630  ███████████████████████████████████████████
2021-09   1550  █████████████████████████
2022-01   1200  ████████████████████
2022-05   1197  ███████████████████
2022-09   1164  ███████████████████

máximo: 2630 camas, en 2021-05
```

Compara con tu primera predicción.

## Paso 3 · La ocupación

```python
import pandas as pd

d = pd.read_csv("datos/camas-2017-2025.csv")
u = d[d["cod_area"] == 405]
a = u.groupby("anio")[["dias_ocupados", "dias_disponibles"]].sum()
a["ocupacion_%"] = (100 * a["dias_ocupados"] / a["dias_disponibles"]).round(1)
print(a.to_string())
```

Sale esto:

```text
      dias_ocupados  dias_disponibles  ocupacion_%
anio                                              
2017         188349            211747         89.0
2018         196459            220464         89.1
2019         206681            231156         89.4
2020         372827            448074         83.2
2021         603979            688074         87.8
2022         370592            441349         84.0
2023         326050            387263         84.2
2024         325759            384080         84.8
2025         331490            382898         86.6
```

En 2020, en plena emergencia, **la tasa de ocupación bajó**. No es un error: se abrieron camas y el denominador creció más rápido que el numerador. Los días con paciente subieron un 80% y la tasa cayó seis puntos. Un titular hecho solo con la tasa habría dicho lo contrario de lo que pasó.

## Paso 4 · El promedio de porcentajes

Hay dos maneras de calcular «la ocupación de 2024», y parecen la misma.

```python
import pandas as pd

d = pd.read_csv("datos/camas-2017-2025.csv")
u = d[(d["cod_area"] == 405) & (d["anio"] == 2024) & (d["dias_disponibles"] > 0)]
de_cada_fila = 100 * u["dias_ocupados"] / u["dias_disponibles"]
print(f"promedio de los porcentajes de cada hospital y mes: {de_cada_fila.mean():.1f}%")
print(f"total ocupado dividido por total disponible:        {100 * u['dias_ocupados'].sum() / u['dias_disponibles'].sum():.1f}%")
```

Sale esto:

```text
promedio de los porcentajes de cada hospital y mes: 79.2%
total ocupado dividido por total disponible:        84.8%
```

La primera le da el mismo peso a una UCI de 6 camas que a una de 60. La segunda contesta qué parte de las camas estuvo ocupada. Ninguna es «la correcta» en abstracto, pero **tienes que saber cuál estás informando**.

## Paso 5 · Una regresión, y leerla con cuidado

¿Cuántos días-cama ocupados acompañan a cada día-cama disponible adicional?

```python
import pandas as pd
import statsmodels.formula.api as smf

d = pd.read_csv("datos/camas-2017-2025.csv")
u = d[(d["cod_area"] == 405) & (d["anio"] == 2024) & (d["dias_disponibles"] > 0)]
h = u.groupby("cod_hospital")[["dias_ocupados", "dias_disponibles"]].sum()
m = smf.ols("dias_ocupados ~ dias_disponibles", data=h).fit(cov_type="HC3")
ic = m.conf_int().loc["dias_disponibles"]
print(f"hospitales: {len(h)}")
print(f"pendiente: {m.params['dias_disponibles']:.2f}  (IC 95%: {ic[0]:.2f} a {ic[1]:.2f})")
print(f"R²: {m.rsquared:.3f}")
```

Sale esto:

```text
hospitales: 63
pendiente: 0.94  (IC 95%: 0.91 a 0.97)
R²: 0.981
```

El R² es altísimo y **no debería impresionarte**: los hospitales grandes tienen más de todo. Lo informativo es la pendiente. Y no autoriza a decir que abrir una cama *produce* esa ocupación: las camas se asignan mirando la demanda.

## Ahora tú

**1.** Hay filas con `dias_ocupados` mayor que `dias_disponibles`. Encuéntralas y cuéntalas en el área 405. ¿Son necesariamente errores?

<details><summary>Comprueba tu respuesta</summary>

`((u["dias_ocupados"] > u["dias_disponibles"]) & (u["cod_area"] == 405)).sum()`, con `u = d`: son **39**. No necesariamente son errores: puede haber pacientes en camas habilitadas de urgencia que no figuran como disponibles, o desfases de registro. Lo que corresponde es informarlas y comprobar si tus conclusiones cambian sin ellas, no borrarlas en silencio.

</details>

**2.** ¿Volvieron las UCI a su tamaño de 2019? Contéstalo con camas promedio por año.

<details><summary>Comprueba tu respuesta</summary>

No. Divide los `dias_disponibles` de cada año por los días del año: unas **633 camas en 2019 y unas 1.049 en 2025**, alrededor de un 65% más.

</details>

**3.** Escribe el titular que publicaría alguien que quiere decir que la pandemia no presionó a las UCI, usando solo cifras verdaderas de esta práctica. Después escribe la frase que lo corrige.

## Lo que estos datos no permiten decir

- Nada sobre **clínicas privadas** ni sobre hospitales que no informan en este registro.
- Nada sobre **pacientes que necesitaron cama y no la tuvieron**: solo se ve lo que se ocupó.
- Nada sobre la **calidad de la atención** ni sobre la dotación de personal. Una cama «disponible» no dice cuánta gente la atiende.
