# Laboratorio de la Unidad 1

El laboratorio usa Python con las bibliotecas NumPy, pandas, SciPy, Matplotlib y statsmodels. Cada práctica puede ejecutarse por separado en un cuaderno de Jupyter o en Google Colab. Se fija la semilla del generador aleatorio para que los resultados sean reproducibles.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(244)
```

---

## Práctica 1.1. Tablas de contingencia y paradoja de Simpson

Se reconstruyen los datos del ejemplo 1.8 unidad por unidad y se obtienen las distribuciones condicionales con `pd.crosstab`.

```python
filas = []
for trat, tam, exitos, total in [("A", "pequeño", 81, 87), ("A", "grande", 192, 263),
                                 ("B", "pequeño", 234, 270), ("B", "grande", 55, 80)]:
    filas += [(trat, tam, "éxito")] * exitos + [(trat, tam, "fracaso")] * (total - exitos)
datos = pd.DataFrame(filas, columns=["tratamiento", "tamaño", "resultado"])

# Distribución condicional del resultado dado el tratamiento (tabla agregada)
print(pd.crosstab(datos.tratamiento, datos.resultado, normalize="index").round(3))

# La misma comparación dentro de cada tamaño de cálculo
for tam, grupo in datos.groupby("tamaño"):
    print(tam)
    print(pd.crosstab(grupo.tratamiento, grupo.resultado, normalize="index").round(3))

# Composición de cada tratamiento según el tamaño: los pesos de la proposición 1.9
print(pd.crosstab(datos.tratamiento, datos["tamaño"], normalize="index").round(3))
```

**Actividad.** Verifique que la proporción de éxito agregada de cada tratamiento es el promedio de las proporciones por tamaño, ponderado por la composición que imprime la última instrucción.

---

## Práctica 1.2. Histogramas y número de clases

Se simula una muestra de una distribución exponencial con media 2 y se comparan histogramas en escala de densidad con la densidad teórica.

```python
x = rng.exponential(scale=2.0, size=200)
malla = np.linspace(0, x.max(), 300)

fig, ejes = plt.subplots(1, 3, figsize=(12, 3.5), sharey=True)
for ax, clases in zip(ejes, [5, "sturges", "fd"]):
    ax.hist(x, bins=clases, density=True, edgecolor="white")
    ax.plot(malla, stats.expon(scale=2.0).pdf(malla), lw=2)
    ax.set_title(f"bins = {clases}")
plt.tight_layout()
plt.show()

# La proposición 1.12: el área total del histograma es 1
alturas, bordes = np.histogram(x, bins="sturges", density=True)
print("Área total:", np.sum(alturas * np.diff(bordes)))
```

**Actividad.** Repita con \\(n = 20\\) y \\(n = 2000\\). ¿Qué regla se comporta mejor en cada caso?

---

## Práctica 1.3. Medidas resumen, cuantiles y valores atípicos

```python
calif = np.array([58, 62, 67, 67, 71, 73, 74, 78, 80, 85, 91, 35])

print("media    :", calif.mean().round(2))
print("mediana  :", np.median(calif))
print("s        :", calif.std(ddof=1).round(3))        # divisor n - 1
print("asimetría:", stats.skew(calif).round(3))         # g1 de la definición 1.18
print("curtosis :", stats.kurtosis(calif).round(3))     # g2 (en exceso)

# Cuartiles con la definición 1.20 y con el método por omisión de NumPy
for metodo in ["inverted_cdf", "linear"]:
    q1, q3 = np.quantile(calif, [0.25, 0.75], method=metodo)
    ric = q3 - q1
    cercas = (q1 - 1.5 * ric, q3 + 1.5 * ric)
    atipicos = calif[(calif < cercas[0]) | (calif > cercas[1])]
    print(f"{metodo:13s} Q1={q1:5.2f} Q3={q3:5.2f} cercas=({cercas[0]:.2f}, {cercas[1]:.2f}) atípicos={atipicos}")

# Matplotlib calcula los cuartiles con el método "linear": el diagrama
# corresponde al segundo renglón impreso, no a la definición 1.20.
plt.boxplot(calif, orientation="horizontal")
plt.show()
```

**Actividad.** Compruebe a mano que con `method="inverted_cdf"` se obtiene \\(Q\_1 = x\_{(3)}\\) y \\(Q\_3 = x\_{(9)}\\), como indica la proposición 1.21 con \\(n = 12\\). Elimine el dato 35 y observe cuánto cambian la media y la mediana.

---

## Práctica 1.4. El cuarteto de Anscombe

```python
x = np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5])
x4 = np.array([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8])
ys = [np.array([8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
      np.array([9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
      np.array([7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
      np.array([6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])]
xs = [x, x, x, x4]

fig, ejes = plt.subplots(1, 4, figsize=(14, 3.2), sharex=True, sharey=True)
for k, (ax, xx, yy) in enumerate(zip(ejes, xs, ys), start=1):
    b, a = np.polyfit(xx, yy, 1)
    r = np.corrcoef(xx, yy)[0, 1]
    rho = stats.spearmanr(xx, yy).statistic
    ax.scatter(xx, yy)
    ax.plot([3, 20], [a + 3 * b, a + 20 * b])
    ax.set_title(f"{k}: r={r:.3f}, Spearman={rho:.3f}")
plt.tight_layout()
plt.show()
```

**Actividad.** El coeficiente de Spearman distingue los cuatro conjuntos mejor que el de Pearson. Explique por qué con base en la definición de rango.

---

## Práctica 1.5. La aleatorización equilibra las covariables

Se ilustra la proposición 1.35. Se tienen \\(N = 40\\) unidades con una covariable fija (por ejemplo, la edad) y se repite muchas veces la asignación aleatoria de 20 unidades al tratamiento.

```python
N, n = 40, 20
edad = rng.integers(18, 60, size=N)          # covariable fija de las N unidades

def diferencia_promedios(edad, n, rng):
    tratados = rng.choice(len(edad), size=n, replace=False)
    mascara = np.zeros(len(edad), dtype=bool)
    mascara[tratados] = True
    return edad[mascara].mean() - edad[~mascara].mean()

difs = np.array([diferencia_promedios(edad, n, rng) for _ in range(10_000)])
print("promedio de las diferencias:", difs.mean().round(3))
print("desviación estándar        :", difs.std(ddof=1).round(3))

plt.hist(difs, bins=50, density=True, edgecolor="white")
plt.xlabel("edad media (tratamiento) - edad media (control)")
plt.show()
```

**Actividad.** El promedio de las diferencias debe estar cerca de cero. Ahora asigne el tratamiento a las 20 unidades de mayor edad, como podría hacerlo un médico que elige a sus pacientes, y compare la diferencia con la distribución simulada.
