# Laboratorio de la Unidad 7

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import statsmodels.formula.api as smf
import statsmodels.api as sm

rng = np.random.default_rng(244)
```

---

## Práctica 7.1. Ajuste e inferencia en la regresión simple

Se reproducen los ejemplos 7.4, 7.9 y 7.11 con `statsmodels`, que organiza los resultados como en el texto.

```python
datos = pd.DataFrame({
    "horas": [2, 3, 4, 5, 6, 6, 7, 8, 9, 10],
    "calif": [58, 62, 65, 70, 68, 75, 78, 80, 85, 88],
})
modelo = smf.ols("calif ~ horas", data=datos).fit()
print(modelo.summary())
print("IC 95 % de los coeficientes:\n", modelo.conf_int(alpha=0.05))

nuevo = pd.DataFrame({"horas": [5]})
pred = modelo.get_prediction(nuevo).summary_frame(alpha=0.05)
print(pred[["mean", "mean_ci_lower", "mean_ci_upper", "obs_ci_lower", "obs_ci_upper"]])
```

En la salida, `mean_ci` es el intervalo para la respuesta media y `obs_ci` el intervalo de predicción de la proposición 7.10. La tabla resumen incluye \\(R^2\\), el estadístico \\(F\\) y, para cada coeficiente, su error estándar, el estadístico \\(t\\) y su valor p.

```python
xs = np.linspace(0, 12, 100)
banda = modelo.get_prediction(pd.DataFrame({"horas": xs})).summary_frame(alpha=0.05)
plt.scatter(datos.horas, datos.calif, color="k")
plt.plot(xs, banda["mean"], label="recta ajustada")
plt.fill_between(xs, banda.mean_ci_lower, banda.mean_ci_upper, alpha=0.4, label="IC respuesta media")
plt.fill_between(xs, banda.obs_ci_lower, banda.obs_ci_upper, alpha=0.15, label="intervalo de predicción")
plt.xlabel("horas de estudio")
plt.ylabel("calificación")
plt.legend()
plt.show()
```

**Actividad.** Verifique a mano, con las fórmulas de la sección 7.1.3, los errores estándar de \\(\hat{\beta}\_0\\) y \\(\hat{\beta}\_1\\) que reporta el resumen. Compruebe que el estadístico \\(F\\) es el cuadrado del \\(t\\) de la pendiente.

---

## Práctica 7.2. Distribución muestral de la pendiente y teorema de Gauss-Markov

Se simulan muchas muestras del modelo con \\(x\\) fijos y se comparan dos estimadores lineales insesgados de \\(\beta\_1\\): el de mínimos cuadrados y la pendiente entre los puntos extremos, \\((Y\_n - Y\_1)/(x\_n - x\_1)\\).

```python
x = np.array([2, 3, 4, 5, 6, 6, 7, 8, 9, 10], dtype=float)
b0, b1, sigma = 50, 4, 2
B = 20_000
Y = b0 + b1 * x + rng.normal(0, sigma, size=(B, len(x)))

Sxx = np.sum((x - x.mean()) ** 2)
b1_mc = ((x - x.mean()) * (Y - Y.mean(axis=1, keepdims=True))).sum(axis=1) / Sxx
b1_ext = (Y[:, -1] - Y[:, 0]) / (x[-1] - x[0])

print(f"Media MC = {b1_mc.mean():.4f}, var MC = {b1_mc.var():.5f}, teórica = {sigma**2 / Sxx:.5f}")
print(f"Media extremos = {b1_ext.mean():.4f}, var extremos = {b1_ext.var():.5f}")

plt.hist(b1_mc, bins=60, density=True, alpha=0.6, label="mínimos cuadrados")
plt.hist(b1_ext, bins=60, density=True, alpha=0.6, label="puntos extremos")
plt.legend()
plt.show()
```

**Actividad.** Calcule la varianza teórica del estimador de puntos extremos y compárela con la simulada. Cambie los errores normales por errores \\(t\\) con 2 grados de libertad, reescalados: ¿sigue siendo mejor el estimador de mínimos cuadrados? ¿Qué dice el teorema de Gauss-Markov en ese caso?

---

## Práctica 7.3. Diagnóstico con residuos: el cuarteto de Anscombe

```python
x123 = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
anscombe = {
    "I": (x123, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    "II": (x123, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    "III": (x123, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    "IV": ([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8],
           [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
}
fig, ejes = plt.subplots(2, 4, figsize=(13, 6))
for c, (nombre, (xa, ya)) in enumerate(anscombe.items()):
    ajuste = sm.OLS(np.array(ya), sm.add_constant(np.array(xa, dtype=float))).fit()
    infl = ajuste.get_influence()
    r = infl.resid_studentized_internal
    ejes[0, c].scatter(ajuste.fittedvalues, r)
    ejes[0, c].axhline(0, color="k", lw=0.5)
    ejes[0, c].set_title(f"{nombre}: R² = {ajuste.rsquared:.3f}")
    stats.probplot(r, dist="norm", plot=ejes[1, c])
    ejes[1, c].set_title("")
    print(nombre, "apalancamiento máximo:", infl.hat_matrix_diag.max().round(3))
ejes[0, 0].set_ylabel("residuo estandarizado")
fig.tight_layout()
plt.show()
```

En el conjunto IV, `statsmodels` emite una advertencia y no puede calcular uno de los residuos estandarizados.

**Actividad.** Describa qué supuesto del modelo falla en cada conjunto y cuál de las gráficas lo revela. En el conjunto IV, explique por qué el apalancamiento de la observación con \\(x = 19\\) es igual a 1 y qué consecuencia tiene para su residuo.

---

## Práctica 7.4. Análisis de varianza de un factor

Se reproduce el ejemplo 7.19 de dos maneras: con `stats.f_oneway` y como modelo lineal con variables indicadoras.

```python
grupos = {"A": [72, 75, 70, 78, 74], "B": [80, 85, 79, 83, 82], "C": [71, 68, 74, 70, 69]}
print(stats.f_oneway(*grupos.values()))

datos = pd.DataFrame([(m, y) for m, ys in grupos.items() for y in ys], columns=["metodo", "y"])
modelo = smf.ols("y ~ C(metodo)", data=datos).fit()
print(sm.stats.anova_lm(modelo, typ=1))

# Supuestos y alternativa no paramétrica
print(stats.levene(*grupos.values()))
print(stats.shapiro(modelo.resid))
print(stats.kruskal(*grupos.values()))

# Comparaciones por pares con corrección de Bonferroni
pares = [("A", "B"), ("A", "C"), ("B", "C")]
for g1, g2 in pares:
    p = stats.ttest_ind(grupos[g1], grupos[g2]).pvalue
    print(f"{g1} vs {g2}: p = {p:.4f}, p ajustado (Bonferroni) = {min(1, 3 * p):.4f}")
```

**Actividad.** Interprete los coeficientes que reporta `modelo.params`. ¿Qué representan el intercepto y los coeficientes de los métodos B y C? Relaciónelos con las medias de grupo.

---

## Práctica 7.5. El problema de las comparaciones múltiples

Se estima la probabilidad de cometer al menos un error tipo I cuando, siendo cierta \\(H\_0\\), se comparan todos los pares de \\(k\\) grupos con pruebas \\(t\\) de nivel 0.05, y se compara con la prueba \\(F\\).

```python
B = 1_000
n = 10
for k in [2, 3, 5, 8]:
    error_pares = 0
    error_F = 0
    for _ in range(B):
        g = rng.normal(0, 1, size=(k, n))
        p_min = min(stats.ttest_ind(g[i], g[j]).pvalue for i in range(k) for j in range(i + 1, k))
        error_pares += p_min < 0.05
        error_F += stats.f_oneway(*g).pvalue < 0.05
    print(f"k = {k}: pares sin corregir {error_pares / B:.3f}, prueba F {error_F / B:.3f}")
```

**Actividad.** ¿Cuántas comparaciones por pares hay con \\(k\\) grupos? Compare la probabilidad simulada con la cota \\(1 - (1 - 0.05)^m\\), que supondría comparaciones independientes. ¿Por qué la simulación queda por debajo de esa cota?
