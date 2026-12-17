# 📈 Práctica 3 · ¿Los celulares hicieron rico a Chile?

<!-- figura:inicio -->
![Mapa de la página: Práctica 3 · ¿Los celulares hicieron rico a Chile?](../assets/diagramas/paginas/practicas--03-correlacion-espuria.svg)
<!-- figura:fin -->

[← Todas las prácticas](README.md) · Unas 2 horas · series de tiempo, correlación y causalidad

Antes conviene haber hecho [Inferencia causal](../curriculum/04-metodologia-cientifica/B04C05-inferencia-causal.md) y [Series de tiempo](../curriculum/31-estadistica-aplicada/B31C06-series-de-tiempo.md).

## Los datos

[`datos/chile-pib-celulares.csv`](datos/chile-pib-celulares.csv) viene de los indicadores del Banco Mundial para Chile ([procedencia y licencia](datos/README.md)). Una fila por año, desde 1990.

| Columna | Qué es | Indicador |
|---|---|---|
| `pib_per_capita` | PIB por habitante, en dólares de 2015 | `NY.GDP.PCAP.KD` |
| `celulares_por_100` | Suscripciones de telefonía móvil por cada 100 personas | `IT.CEL.SETS.P2` |

## Antes de tocar nada

Te muestran que en Chile, desde 1990, los celulares por habitante y el PIB per cápita tienen una correlación de 0,97, y concluyen que expandir la telefonía móvil hace crecer la economía. **Escribe tres explicaciones distintas de ese 0,97** antes de seguir.

## Paso 1 · Comprobar que es verdad

```python
import pandas as pd

s = pd.read_csv("datos/chile-pib-celulares.csv", index_col="anio")
print(s.loc[[1990, 2000, 2010, 2024]].to_string())
print(f"\nañios: {len(s)}   correlación: {s['pib_per_capita'].corr(s['celulares_por_100']):.2f}".replace("añios", "años"))
```

Sale esto:

```text
      pib_per_capita  celulares_por_100
anio                                   
1990         5290.54               0.10
2000         8465.35              21.94
2010        11649.29             115.54
2024        14616.93             132.66

años: 35   correlación: 0.97
```

Es verdad. Un número correcto puede sostener una conclusión falsa.

## Paso 2 · Agregar un sospechoso absurdo

Si la correlación probara algo, no debería aparecer con una variable que no puede causar nada. Probemos con **el número del año**.

```python
import pandas as pd

s = pd.read_csv("datos/chile-pib-celulares.csv")
print(s.corr().round(2).to_string())
```

Sale esto:

```text
                   anio  pib_per_capita  celulares_por_100
anio               1.00            0.98               0.96
pib_per_capita     0.98            1.00               0.97
celulares_por_100  0.96            0.97               1.00
```

El calendario «explica» el PIB tan bien o mejor que los celulares. Dos series que crecen durante treinta años van a correlacionar, tengan o no algo que ver. Se llama **tendencia compartida**.

## Paso 3 · Quitar la tendencia

La pregunta útil es otra: **en los años en que los celulares crecieron más, ¿el PIB creció más?** Para eso se comparan los cambios de un año al siguiente.

```python
import pandas as pd

s = pd.read_csv("datos/chile-pib-celulares.csv", index_col="anio")
cambios = s.diff().dropna()
print(f"correlación de los niveles: {s.corr().iloc[0, 1]:.2f}")
print(f"correlación de los cambios: {cambios.corr().iloc[0, 1]:.2f}   (n = {len(cambios)} años)")
```

Sale esto:

```text
correlación de los niveles: 0.97
correlación de los cambios: 0.35   (n = 34 años)
```

De 0,97 a algo mucho más modesto.

## Paso 4 · ¿Cuánto depende de dos años?

Con tan pocos puntos, unos pocos años pueden mandar. 2020 y 2021 son la caída y el rebote de la pandemia.

```python
import pandas as pd

s = pd.read_csv("datos/chile-pib-celulares.csv", index_col="anio")
cambios = s.diff().dropna()
for nombre, d in [("todos los años", cambios),
                  ("sin 2020 ni 2021", cambios.drop([2020, 2021])),
                  ("solo 1991-2008", cambios.loc[:2008]),
                  ("solo 2010-2019", cambios.loc[2010:2019])]:
    print(f"{nombre:17} n = {len(d):2}   r = {d.corr().iloc[0, 1]:5.2f}")
```

Sale esto:

```text
todos los años    n = 34   r =  0.35
sin 2020 ni 2021  n = 32   r =  0.34
solo 1991-2008    n = 18   r = -0.14
solo 2010-2019    n = 10   r =  0.81
```

La «relación» cambia según qué años mires. Un resultado que depende así de la ventana no sostiene una frase causal, y elegir la ventana después de ver los resultados es una forma de [p-hacking](../curriculum/26-metaciencia-y-transformacion-del-sistema-academico/README.md).

## Ahora tú

**1.** Repite el paso 3 con **variaciones porcentuales** en vez de diferencias (`s.pct_change()`). ¿Cambia la conclusión? ¿Qué problema tiene calcular un porcentaje cuando en 1990 había 0,1 celulares por cada 100 personas?

<details><summary>Comprueba tu respuesta</summary>

La correlación ronda **0,24**: la conclusión general se mantiene. El problema es la base: pasar de 0,1 a 0,3 es «crecer 200%», así que los primeros años, casi sin celulares, dominan la variable aunque no signifiquen nada para la economía.

</details>

**2.** Vuelve a tus tres explicaciones del comienzo. Para cada una, escribe qué dato adicional te permitiría descartarla.

**3.** Entra a [data.worldbank.org](https://data.worldbank.org/country/chile), elige dos indicadores que **tú** creas que no tienen nada que ver y busca una correlación mayor que 0,9 en niveles. Después mírala en diferencias.

## Lo que estos datos no permiten decir

- **Que los celulares no importen para la economía.** No encontrar evidencia en esta comparación no es evidencia de que no haya efecto.
- Nada sobre la **dirección** de una eventual relación: con más ingreso, la gente compra más teléfonos.
- Nada sobre **otros países**: es una sola serie, de un solo país.
