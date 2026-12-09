# Laboratorio de la Unidad 2

En este laboratorio la simulación de Monte Carlo es la herramienta principal. Para generar \\(B\\) muestras de tamaño \\(n\\) de una sola vez se crea una matriz de \\(B \times n\\); cada renglón es una muestra, y los estadísticos se calculan por renglón con `axis=1`.

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(244)
B = 20_000          # número de réplicas de Monte Carlo
```

---

## Práctica 2.1. Media de una población exponencial: exacta, asintótica y simulada

Se retoma el ejemplo 2.6: \\(n = 10\\) tiempos exponenciales con media 4.

```python
n, media = 10, 4.0
muestras = rng.exponential(scale=media, size=(B, n))
xbar = muestras.mean(axis=1)

exacta = stats.gamma(a=n, scale=media / n)                  # Gamma(n, n*lambda)
normal = stats.norm(loc=media, scale=media / np.sqrt(n))     # aproximación del TCL

print("P(Xbar > 6)  simulada:", np.mean(xbar > 6).round(4))
print("             exacta  :", exacta.sf(6).round(4))
print("             TCL     :", normal.sf(6).round(4))

malla = np.linspace(0, 10, 400)
plt.hist(xbar, bins=80, density=True, alpha=0.5, label="simulación")
plt.plot(malla, exacta.pdf(malla), label="Gamma exacta")
plt.plot(malla, normal.pdf(malla), "--", label="normal (TCL)")
plt.legend()
plt.show()
```

**Actividad.** Repita con \\(n = 5, 30, 100\\). ¿A partir de qué \\(n\\) la diferencia entre la probabilidad exacta y la del TCL es menor que 0.005?

---

## Práctica 2.2. Independencia de la media y la varianza muestrales

Se compara una población normal con una exponencial, ambas con \\(n = 10\\).

```python
n = 10
normales = rng.normal(loc=0, scale=1, size=(B, n))
exponenciales = rng.exponential(scale=1, size=(B, n))

fig, ejes = plt.subplots(1, 2, figsize=(10, 4))
for ax, datos, nombre in zip(ejes, [normales, exponenciales], ["Normal", "Exponencial"]):
    xbar = datos.mean(axis=1)
    s2 = datos.var(axis=1, ddof=1)
    r = np.corrcoef(xbar, s2)[0, 1]
    ax.scatter(xbar[:2000], s2[:2000], s=4, alpha=0.4)
    ax.set_title(f"{nombre}: corr(Xbar, S²) = {r:.3f}")
    ax.set_xlabel("media muestral")
    ax.set_ylabel("varianza muestral")
plt.tight_layout()
plt.show()
```

**Actividad.** Correlación cero no implica independencia. Para la población normal, divida las réplicas según \\(\bar{x} > 0\\) o \\(\bar{x} \le 0\\) y compare los histogramas de \\(s^2\\) en ambos grupos. Haga lo mismo con la exponencial, dividiendo en la mediana de \\(\bar{x}\\).

---

## Práctica 2.3. La distribución de \\((n-1)S^2/\sigma^2\\) y la sensibilidad a la normalidad

```python
n = 8
casos = {
    "Normal(0, 1)": rng.normal(0, 1, size=(B, n)),
    "Uniforme(-√3, √3)": rng.uniform(-np.sqrt(3), np.sqrt(3), size=(B, n)),
    "t con 5 g.l. (escalada)": rng.standard_t(5, size=(B, n)) / np.sqrt(5 / 3),
}
# Las tres poblaciones tienen varianza 1

chi2 = stats.chi2(df=n - 1)
for nombre, datos in casos.items():
    u = (n - 1) * datos.var(axis=1, ddof=1)        # (n-1) S^2 / sigma^2, con sigma^2 = 1
    p_sim = np.mean(u > chi2.isf(0.05))
    print(f"{nombre:25s} P(U > chi2_0.05) = {p_sim:.4f}   (teórico normal: 0.05)")
```

**Actividad.** Explique, con la fórmula \\(\mathrm{Var}(S^2) = \sigma^4\big(\frac{2}{n-1} + \frac{\kappa}{n}\big)\\) de la sección 2.2.3, por qué la población \\(t\\) produce una probabilidad mayor que 0.05 y la uniforme una menor. ¿Mejora la situación con \\(n = 100\\)?

---

## Práctica 2.4. Estadísticos de orden de una muestra uniforme

Se verifica el corolario 2.23 y la proposición 2.24.

```python
n = 9
u = np.sort(rng.uniform(size=(B, n)), axis=1)     # cada renglón ordenado
k = 3
uk = u[:, k - 1]                                  # columna del estadístico U_(k)

beta = stats.beta(k, n - k + 1)
print("media simulada:", uk.mean().round(4), "  teórica:", k / (n + 1))
print("varianza simulada:", uk.var(ddof=1).round(5), "  teórica:", beta.var().round(5))

# Proposición 2.24: F(X_(k)) tiene la misma distribución aunque la población sea otra
x = np.sort(rng.exponential(scale=2.0, size=(B, n)), axis=1)
fx = stats.expon(scale=2.0).cdf(x[:, k - 1])
print("media de F(X_(k)) con población exponencial:", fx.mean().round(4))
```

---

## Práctica 2.5. Método delta

Se verifica el ejemplo 2.28 con \\(\lambda = 0.5\\).

```python
lam, n = 0.5, 40
xbar = rng.exponential(scale=1 / lam, size=(B, n)).mean(axis=1)
est = 1 / xbar

print("media de 1/Xbar:", est.mean().round(4), "   lambda =", lam)
print("desv. estándar simulada:", est.std(ddof=1).round(4))
print("desv. estándar delta   :", (lam / np.sqrt(n)).round(4))

z = np.sqrt(n) * (est - lam) / lam
stats.probplot(z, dist="norm", plot=plt)
plt.title("Gráfico Q-Q de √n(1/X̄ − λ)/λ")
plt.show()
```

**Actividad.** El estimador \\(1/\overline{X}\\) tiene sesgo positivo: su media simulada excede a \\(\lambda\\). Use la proposición 2.5 para calcular \\(\mathbb{E}[1/\overline{X}]\\) exactamente y compare con la simulación. ¿Qué pasa con el sesgo cuando \\(n\\) crece?
