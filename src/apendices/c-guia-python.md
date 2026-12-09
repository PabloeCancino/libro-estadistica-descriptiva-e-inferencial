# C. Guía mínima de Python para estadística (NumPy, SciPy, statsmodels)

Este apéndice reúne lo indispensable para seguir los laboratorios. No es un curso de programación: supone que el lector sabe ejecutar un programa y conoce las nociones de variable, lista, función y ciclo. Todo el código del libro usa cinco bibliotecas.

| Biblioteca | Para qué se usa |
|---|---|
| `numpy` | arreglos numéricos, operaciones vectorizadas y números aleatorios |
| `scipy.stats` | distribuciones de probabilidad, cuantiles y pruebas estadísticas |
| `pandas` | tablas de datos con columnas de distinto tipo |
| `matplotlib` | gráficas |
| `statsmodels` | modelos lineales (regresión y análisis de varianza) |

---

## C.1 Instalación y entorno de trabajo

La forma más simple de trabajar sin instalar nada es un cuaderno de Google Colab, que ya incluye las cinco bibliotecas. En una computadora propia se recomienda la distribución Anaconda, o bien un entorno de Python 3.10 o posterior con

```bash
pip install numpy scipy pandas matplotlib statsmodels
```

Cada laboratorio empieza con el mismo bloque de importaciones:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(244)   # generador de números aleatorios con semilla fija
```

Fijar la semilla hace que las simulaciones sean reproducibles: con la misma semilla se obtienen los mismos números, y los resultados del lector coinciden con los del libro.

---

## C.2 Arreglos de NumPy

Un arreglo (`np.ndarray`) es una tabla de números del mismo tipo. Las operaciones aritméticas actúan elemento por elemento, sin necesidad de ciclos.

```python
x = np.array([31.2, 29.8, 33.5, 30.6, 32.1, 28.9, 31.7, 30.4])
print(len(x), x.sum(), x.mean())
print(x - x.mean())            # desviaciones respecto a la media
print(np.sort(x))              # estadísticos de orden
print(x[x > 31])               # selección con una condición
```

Las funciones de resumen admiten el argumento `axis`, que indica en qué dirección se resume. En las simulaciones del libro es habitual generar una matriz de \\(B\\) renglones (réplicas) por \\(n\\) columnas (observaciones) y resumir cada renglón:

```python
B, n = 10_000, 8
muestras = rng.normal(loc=30, scale=1.5, size=(B, n))
medias = muestras.mean(axis=1)         # B medias muestrales
varianzas = muestras.var(axis=1, ddof=1)
print(medias.mean(), medias.var(), 1.5**2 / n)
```

> **Atención con `ddof`.** `np.var` y `np.std` dividen por \\(n\\) si no se indica otra cosa. Para obtener la varianza muestral \\(S^2\\) del libro, con divisor \\(n - 1\\), hay que escribir `ddof=1`. En `pandas`, en cambio, `ddof=1` es el valor por omisión.

**Generación de muestras.** El objeto `rng` tiene un método para cada familia: `rng.normal(mu, sigma, size)`, `rng.binomial(n, p, size)`, `rng.poisson(lam, size)`, `rng.exponential(scale, size)`, `rng.uniform(a, b, size)`, `rng.standard_t(df, size)`, `rng.chisquare(df, size)`, `rng.multinomial(n, pvals, size)`. Obsérvese que NumPy parametriza la normal con la **desviación estándar** y la exponencial con la **media** (`scale = 1/λ`), a diferencia de la notación del libro.

---

## C.3 Estadística descriptiva

```python
print(np.median(x), np.quantile(x, [0.25, 0.5, 0.75]))
print(stats.describe(x))       # n, mínimo y máximo, media, varianza, asimetría, curtosis
print(stats.zscore(x, ddof=1)) # puntajes z
```

`np.quantile` usa por omisión una interpolación lineal entre estadísticos de orden. El cuantil del libro, \\(Q(p) = \inf\\{x : F\_n(x) \ge p\\}\\), se obtiene con `method="inverted_cdf"` (sección 1.2.3).

Con `pandas` los datos se organizan en una tabla (`DataFrame`) con columnas nombradas:

```python
datos = pd.DataFrame({
    "turno": ["M", "M", "V", "V", "M", "V"],
    "calif": [8.5, 7.0, 6.5, 9.0, 8.0, 7.5],
})
print(datos.describe())
print(datos.groupby("turno")["calif"].agg(["count", "mean", "std"]))
print(pd.crosstab(datos.turno, datos.calif > 7.5))   # tabla de contingencia
```

---

## C.4 Distribuciones en `scipy.stats`

Cada familia es un objeto que se «congela» con sus parámetros. Todos comparten los mismos métodos:

| Método | Significado |
|---|---|
| `pdf(x)`, `pmf(x)` | densidad o masa |
| `cdf(x)` | \\(F(x) = \mathbb{P}(X \le x)\\) |
| `sf(x)` | \\(1 - F(x) = \mathbb{P}(X > x)\\) |
| `ppf(p)` | cuantil inferior \\(Q(p)\\) |
| `isf(a)` | valor con cola superior \\(a\\), es decir, \\(Q(1 - a)\\) |
| `rvs(size, random_state)` | muestra aleatoria |
| `mean()`, `var()`, `std()` | momentos |
| `interval(c)` | intervalo central que acumula probabilidad \\(c\\) |

Los parámetros se pasan como `loc` (localización) y `scale` (escala), más los parámetros de forma de cada familia:

```python
Z = stats.norm(loc=0, scale=1)          # N(0,1): scale es la desviación estándar
print(Z.cdf(1.96), Z.isf(0.025))        # 0.975 y z_{0.025} = 1.96

T = stats.t(df=7)
print(T.isf(0.025))                     # t_{0.025,7} = 2.365

print(stats.chi2(df=7).isf([0.975, 0.025]))   # chi^2_{0.975,7} y chi^2_{0.025,7}
print(stats.f(dfn=4, dfd=10).isf(0.05))       # F_{0.05,4,10}

E = stats.expon(scale=1/2.5)            # Exp con tasa 2.5: scale = 1/λ
G = stats.gamma(a=10, scale=1/2.5)      # Gamma(α = 10, β = 2.5) en la notación del libro
print(E.mean(), G.mean(), G.sf(6))

print(stats.binom(n=12, p=0.5).sf(8))   # P(X > 8) = P(X >= 9)
```

> **Convención de cuantiles.** Los valores críticos del libro, como \\(z\_\alpha\\) o \\(t\_{\alpha,\nu}\\), son de **cola superior**: se calculan con `isf(alpha)` o con `ppf(1 - alpha)`. El cuantil inferior \\(Q\_X(p)\\) es `ppf(p)`. En distribuciones discretas, `sf(k)` es \\(\mathbb{P}(X > k)\\), de modo que \\(\mathbb{P}(X \ge k)\\) es `sf(k - 1)`.

**Ajuste por máxima verosimilitud.** El método `fit` estima los parámetros por máxima verosimilitud:

```python
datos_gamma = G.rvs(size=200, random_state=rng)
a_hat, loc_hat, scale_hat = stats.gamma.fit(datos_gamma, floc=0)  # fija loc = 0
print(a_hat, 1 / scale_hat)             # estimaciones de α y de la tasa β
```

---

## C.5 Pruebas de hipótesis e intervalos

Las pruebas de `scipy.stats` devuelven un objeto con los atributos `statistic` y `pvalue`. El argumento `alternative` elige la hipótesis alternativa: `"two-sided"` (por omisión), `"greater"` o `"less"`.

```python
res = stats.ttest_1samp(x, popmean=30, alternative="greater")
print(res.statistic, res.pvalue)
print(res.confidence_interval(confidence_level=0.95))

A = [12.1, 14.3, 11.8, 15.2, 13.9, 16.4, 12.7]
Bp = [10.2, 11.5, 12.0, 9.8, 11.1, 13.0]
print(stats.ttest_ind(A, Bp, equal_var=False))   # Welch
print(stats.mannwhitneyu(A, Bp))                 # Mann-Whitney
print(stats.binomtest(9, n=12, p=0.5, alternative="greater"))
```

El intervalo \\(t\\) para una media también se obtiene directamente:

```python
n = len(x)
ee = x.std(ddof=1) / np.sqrt(n)
print(stats.t(df=n - 1, loc=x.mean(), scale=ee).interval(0.95))
```

La tabla B.4 del apéndice B indica la función que corresponde a cada prueba del libro.

---

## C.6 Modelos lineales con `statsmodels`

`statsmodels` ajusta modelos descritos con **fórmulas** al estilo de R: `"y ~ x"` es la regresión de `y` sobre `x`, y `"y ~ C(grupo)"` es el modelo de un factor con la variable categórica `grupo`.

```python
import statsmodels.formula.api as smf
import statsmodels.api as sm

reg = pd.DataFrame({"horas": [2, 3, 4, 5, 6, 6, 7, 8, 9, 10],
                    "calif": [58, 62, 65, 70, 68, 75, 78, 80, 85, 88]})
modelo = smf.ols("calif ~ horas", data=reg).fit()
print(modelo.params, modelo.bse, modelo.rsquared)   # coeficientes, errores estándar, R²
print(modelo.conf_int())
print(sm.stats.anova_lm(modelo))                    # tabla de análisis de varianza
```

El método `summary()` imprime todos los resultados en una tabla, y `get_prediction` da los intervalos para la respuesta media y de predicción (práctica 7.1).

---

## C.7 Gráficas

```python
fig, ejes = plt.subplots(1, 3, figsize=(11, 3.5))
ejes[0].hist(medias, bins=40, density=True)
xs = np.linspace(medias.min(), medias.max(), 200)
ejes[0].plot(xs, stats.norm(30, 1.5 / np.sqrt(8)).pdf(xs))
ejes[0].set_title("Media muestral")
ejes[1].boxplot([A, Bp])
ejes[1].set_xticks([1, 2], ["A", "B"])
ejes[1].set_title("Diagramas de caja")
stats.probplot(x, dist="norm", plot=ejes[2])         # gráfico QQ normal
ejes[2].set_title("Gráfico QQ")
fig.tight_layout()
plt.show()
```

---

## C.8 Esquema de una simulación de Monte Carlo

Casi todas las prácticas del libro siguen el mismo esquema: se fija un modelo, se generan \\(B\\) muestras, se calcula el procedimiento en cada una y se resume la proporción de veces que ocurre algo. Por ejemplo, para estimar la cobertura real del intervalo \\(t\\) con datos exponenciales:

```python
B, n, alfa = 20_000, 15, 0.05
mu = 1.0                                         # media de Exp(1)
X = rng.exponential(scale=mu, size=(B, n))
media = X.mean(axis=1)
ee = X.std(axis=1, ddof=1) / np.sqrt(n)
t = stats.t.isf(alfa / 2, n - 1)
cubre = (media - t * ee <= mu) & (mu <= media + t * ee)
print("cobertura estimada:", cubre.mean())
print("error estándar de la estimación:", np.sqrt(cubre.mean() * (1 - cubre.mean()) / B))
```

La última línea recuerda que una simulación también es un experimento aleatorio: la proporción estimada tiene un error estándar de orden \\(1/\sqrt{B}\\), que debe tenerse en cuenta antes de interpretar diferencias pequeñas.
