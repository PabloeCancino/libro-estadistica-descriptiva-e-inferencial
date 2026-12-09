# Laboratorio de la Unidad 5

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(244)
B = 20_000
```

---

## Práctica 5.1. Función de potencia de la prueba \\(t\\)

Se estima por simulación la función de potencia de la prueba \\(t\\) bilateral de \\(H\_0 : \mu = 0\\) con \\(\sigma = 1\\), y se compara con la de la prueba \\(z\\) (ejemplo 5.5, versión bilateral).

```python
alfa = 0.05
mus = np.linspace(-1.5, 1.5, 31)
for n in [5, 15, 40]:
    pot_t = []
    for mu in mus:
        x = rng.normal(mu, 1, size=(B, n))
        t = x.mean(axis=1) / (x.std(axis=1, ddof=1) / np.sqrt(n))
        pot_t.append(np.mean(np.abs(t) > stats.t.isf(alfa / 2, n - 1)))
    z = stats.norm.isf(alfa / 2)
    pot_z = stats.norm.sf(z - np.sqrt(n) * mus) + stats.norm.cdf(-z - np.sqrt(n) * mus)
    plt.plot(mus, pot_t, label=f"t, n={n}")
    plt.plot(mus, pot_z, "--", label=f"z, n={n}")
plt.axhline(alfa, color="k", lw=0.5)
plt.xlabel("μ")
plt.ylabel("potencia")
plt.legend()
plt.show()
```

**Actividad.** ¿Para qué \\(n\\) la potencia de la prueba \\(t\\) es prácticamente igual a la de la prueba \\(z\\)? Explíquelo con la proposición 2.11.

---

## Práctica 5.2. Distribución del valor p

Se verifica la proposición 5.7 y se observa cómo cambia la distribución del valor p bajo la alternativa.

```python
n = 20
fig, ejes = plt.subplots(1, 3, figsize=(12, 3.5), sharey=True)
for ax, mu in zip(ejes, [0.0, 0.3, 0.7]):
    x = rng.normal(mu, 1, size=(B, n))
    res = stats.ttest_1samp(x, popmean=0, axis=1)
    ax.hist(res.pvalue, bins=40, density=True, edgecolor="white")
    ax.set_title(f"μ = {mu}:  P(p ≤ 0.05) = {np.mean(res.pvalue <= 0.05):.3f}")
plt.tight_layout()
plt.show()
```

---

## Práctica 5.3. Neyman-Pearson para la exponencial

Se calcula la potencia exacta de la prueba UMP del ejemplo 5.11 y se verifica por simulación.

```python
lam0, n, alfa = 0.1, 15, 0.05
c = stats.chi2.ppf(alfa, 2 * n) / (2 * lam0)     # rechazar si sum X < c
for lam1 in [0.1, 0.15, 0.2, 0.3]:
    exacta = stats.gamma(a=n, scale=1 / lam1).cdf(c)
    simulada = np.mean(rng.exponential(1 / lam1, size=(B, n)).sum(axis=1) < c)
    print(f"lambda={lam1:.2f}: potencia exacta={exacta:.4f}  simulada={simulada:.4f}")
```

---

## Práctica 5.4. El teorema de Wilks

Se simula el estadístico \\(-2\ln\Lambda\\) del ejemplo 5.15 bajo \\(H\_0\\) y se compara con la \\(\chi^2\_1\\).

```python
lam0 = 4.0
for n in [5, 30]:
    xbar = rng.poisson(lam0, size=(B, n)).mean(axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        termino = np.where(xbar > 0, xbar * np.log(xbar / lam0), 0.0)
    w = 2 * n * (termino - (xbar - lam0))
    print(f"n={n:2d}: P(-2lnΛ > 3.841) = {np.mean(w > stats.chi2.isf(0.05, 1)):.4f}  (nominal 0.05)")

stats.probplot(w, dist=stats.chi2(df=1), plot=plt)
plt.title("Gráfico Q-Q de −2 ln Λ contra χ²₁ (n = 30)")
plt.show()
```

---

## Práctica 5.5. Tamaño de muestra

```python
from statsmodels.stats.power import TTestIndPower, TTestPower

z = stats.norm.isf
d = 5 / 12                                         # ejemplo 5.20
n_aprox = 2 * (z(0.025) + z(0.10)) ** 2 / d**2
n_exacto = TTestIndPower().solve_power(effect_size=d, alpha=0.05, power=0.90)
print(f"por grupo: aproximación normal = {n_aprox:.1f},  t no central = {n_exacto:.1f}")

for d in [0.2, 0.5, 0.8]:
    n1 = TTestPower().solve_power(effect_size=d, alpha=0.05, power=0.80)
    print(f"una muestra, d={d}: n = {np.ceil(n1):.0f}")
```

**Actividad.** Verifique por simulación que con 122 estudiantes por grupo la prueba de Welch tiene potencia cercana a 0.90 cuando la diferencia real es de 5 puntos y \\(\sigma = 12\\).
