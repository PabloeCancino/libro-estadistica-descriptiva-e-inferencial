# Laboratorio de la Unidad 4

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(244)
B = 20_000
```

---

## Práctica 4.1. ¿Qué significa «95 % de confianza»?

Se simulan 100 muestras de tamaño 15 de \\(\mathcal{N}(50, 10^2)\\), se calcula el intervalo \\(t\\) de cada una y se dibujan.

```python
mu, sigma, n, alfa = 50, 10, 15, 0.05
x = rng.normal(mu, sigma, size=(100, n))
media = x.mean(axis=1)
margen = stats.t.isf(alfa / 2, n - 1) * x.std(axis=1, ddof=1) / np.sqrt(n)
inf, sup = media - margen, media + margen
cubre = (inf <= mu) & (mu <= sup)

plt.figure(figsize=(6, 8))
for i in range(100):
    plt.plot([inf[i], sup[i]], [i, i], color="tab:blue" if cubre[i] else "tab:red")
plt.axvline(mu, color="k", ls="--")
plt.title(f"{cubre.sum()} de 100 intervalos contienen a μ")
plt.show()
```

**Actividad.** Repita con \\(B = 20\\,000\\) muestras (sin graficar) y estime la cobertura real. Cambie la población a una exponencial con \\(n = 10\\) y luego con \\(n = 50\\).

---

## Práctica 4.2. Cobertura de los intervalos de Wald y de Wilson

```python
def cobertura(p, n, metodo, B=B):
    y = rng.binomial(n, p, size=B)
    ph = y / n
    z = stats.norm.isf(0.025)
    if metodo == "wald":
        m = z * np.sqrt(ph * (1 - ph) / n)
        inf, sup = ph - m, ph + m
    else:  # wilson
        centro = (ph + z**2 / (2 * n)) / (1 + z**2 / n)
        m = z / (1 + z**2 / n) * np.sqrt(ph * (1 - ph) / n + z**2 / (4 * n**2))
        inf, sup = centro - m, centro + m
    return np.mean((inf <= p) & (p <= sup))

ps = np.linspace(0.01, 0.99, 99)
for n in [20, 100]:
    plt.plot(ps, [cobertura(p, n, "wald") for p in ps], label=f"Wald, n={n}")
    plt.plot(ps, [cobertura(p, n, "wilson") for p in ps], label=f"Wilson, n={n}")
plt.axhline(0.95, color="k", ls="--")
plt.ylim(0.5, 1)
plt.xlabel("p")
plt.ylabel("cobertura")
plt.legend()
plt.show()

# Verificación de la fórmula de Wilson con SciPy (ejemplo 4.9)
print(stats.binomtest(4, 50).proportion_ci(method="wilson"))
```

---

## Práctica 4.3. Intervalo combinado frente a Welch

Se comparan coberturas cuando las varianzas son distintas y los tamaños de muestra también.

```python
def coberturas(n1, n2, s1, s2, B=B):
    x = rng.normal(0, s1, size=(B, n1))
    y = rng.normal(0, s2, size=(B, n2))           # mu1 - mu2 = 0
    d = x.mean(axis=1) - y.mean(axis=1)
    v1, v2 = x.var(axis=1, ddof=1), y.var(axis=1, ddof=1)
    # combinado
    sp2 = ((n1 - 1) * v1 + (n2 - 1) * v2) / (n1 + n2 - 2)
    m_c = stats.t.isf(0.025, n1 + n2 - 2) * np.sqrt(sp2 * (1 / n1 + 1 / n2))
    # Welch
    se2 = v1 / n1 + v2 / n2
    nu = se2**2 / ((v1 / n1) ** 2 / (n1 - 1) + (v2 / n2) ** 2 / (n2 - 1))
    m_w = stats.t.isf(0.025, nu) * np.sqrt(se2)
    return np.mean(np.abs(d) <= m_c), np.mean(np.abs(d) <= m_w)

for n1, n2, s1, s2 in [(10, 10, 1, 1), (10, 10, 1, 3), (5, 20, 3, 1), (20, 5, 3, 1)]:
    c, w = coberturas(n1, n2, s1, s2)
    print(f"n1={n1:2d} n2={n2:2d} s1={s1} s2={s2}:  combinado={c:.3f}  Welch={w:.3f}")
```

**Actividad.** Explique por qué el intervalo combinado falla cuando la muestra pequeña proviene de la población con mayor varianza. *Sugerencia:* ¿a cuál de las dos varianzas se parece \\(S\_p^2\\)?

---

## Práctica 4.4. Intervalo exacto y asintótico para la tasa exponencial

```python
lam = 0.2
for n in [5, 10, 30, 100]:
    s = rng.exponential(scale=1 / lam, size=(B, n)).sum(axis=1)
    inf_e = stats.chi2.ppf(0.025, 2 * n) / (2 * s)
    sup_e = stats.chi2.isf(0.025, 2 * n) / (2 * s)
    emv = n / s
    inf_a, sup_a = emv * (1 - 1.96 / np.sqrt(n)), emv * (1 + 1.96 / np.sqrt(n))
    c_e = np.mean((inf_e <= lam) & (lam <= sup_e))
    c_a = np.mean((inf_a <= lam) & (lam <= sup_a))
    print(f"n={n:3d}: cobertura exacta={c_e:.3f}   asintótica (Wald)={c_a:.3f}")
```

**Actividad.** Construya el intervalo asintótico en la escala logarítmica: por el método delta, \\(\ln\hat{\lambda} \pm z\_{\alpha/2}/\sqrt{n}\\), y luego exponencie. Compare su cobertura con la del intervalo de Wald.

---

## Práctica 4.5. Tamaño de muestra

```python
import math

def n_proporcion(E, alfa=0.05, p=None):
    z = stats.norm.isf(alfa / 2)
    pq = 0.25 if p is None else p * (1 - p)
    return math.ceil(z**2 * pq / E**2)

def n_finita(n0, N):
    return math.ceil(n0 / (1 + (n0 - 1) / N))

for E in [0.05, 0.03, 0.02, 0.01]:
    n0 = n_proporcion(E)
    print(f"E={E:.2f}: n0={n0:5d}   con N=2000: {n_finita(n0, 2000):4d}")
```
