# Laboratorio de la Unidad 3

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats, optimize, special

rng = np.random.default_rng(244)
B = 20_000
```

---

## Práctica 3.1. Máxima verosimilitud numérica para la gamma

Se simula una muestra de \\(\mathrm{Gamma}(\alpha = 2.5, \beta = 0.8)\\) y se estiman los parámetros por momentos (ejemplo 3.5) y por máxima verosimilitud (ejemplo 3.13). La log-verosimilitud se maximiza numéricamente minimizando su negativo; se optimiza sobre \\((\ln\alpha, \ln\beta)\\) para que los parámetros queden positivos sin restricciones.

```python
alfa, beta = 2.5, 0.8
x = rng.gamma(shape=alfa, scale=1 / beta, size=60)

# Método de momentos
m, v = x.mean(), x.var()            # var() divide entre n
alfa_mm, beta_mm = m**2 / v, m / v

# Máxima verosimilitud
def menos_logver(par, x):
    a, b = np.exp(par)
    n = len(x)
    return -(n * a * np.log(b) - n * special.gammaln(a)
             + (a - 1) * np.log(x).sum() - b * x.sum())

res = optimize.minimize(menos_logver, x0=np.log([alfa_mm, beta_mm]), args=(x,))
alfa_mv, beta_mv = np.exp(res.x)

# Verificación con la ecuación del ejemplo 3.13: ln(a) - digamma(a) = ln(xbar) - mean(ln x)
lado_der = np.log(m) - np.log(x).mean()
alfa_ec = optimize.brentq(lambda a: np.log(a) - special.digamma(a) - lado_der, 1e-3, 1e3)

print(f"momentos : alfa={alfa_mm:.3f}  beta={beta_mm:.3f}")
print(f"EMV      : alfa={alfa_mv:.3f}  beta={beta_mv:.3f}")
print(f"ecuación : alfa={alfa_ec:.3f}  beta={alfa_ec / m:.3f}")
print("SciPy    :", stats.gamma.fit(x, floc=0))   # devuelve (alfa, loc, escala = 1/beta)
```

**Actividad.** Repita el experimento \\(B = 2000\\) veces y compare el ECM de \\(\tilde{\alpha}\\) y de \\(\hat{\alpha}\\). ¿Cuál es menor?

---

## Práctica 3.2. Tres estimadores del extremo de una uniforme

Se verifica por simulación la tabla del ejemplo 3.19 con \\(\theta = 10\\) y \\(n = 10\\).

```python
theta, n = 10.0, 10
x = rng.uniform(0, theta, size=(B, n))

estimadores = {
    "2·media": 2 * x.mean(axis=1),
    "máximo": x.max(axis=1),
    "(n+1)/n·máximo": (n + 1) / n * x.max(axis=1),
}
teoricos = {
    "2·media": theta**2 / (3 * n),
    "máximo": 2 * theta**2 / ((n + 1) * (n + 2)),
    "(n+1)/n·máximo": theta**2 / (n * (n + 2)),
}
for nombre, est in estimadores.items():
    sesgo = est.mean() - theta
    ecm = np.mean((est - theta) ** 2)
    print(f"{nombre:15s} sesgo={sesgo:7.3f}  ECM={ecm:6.3f}  (teórico {teoricos[nombre]:6.3f})")

plt.hist(list(estimadores.values()), bins=60, density=True, histtype="step",
         label=list(estimadores.keys()))
plt.axvline(theta, color="k", ls="--")
plt.legend()
plt.show()
```

---

## Práctica 3.3. ¿Dividir entre \\(n-1\\), \\(n\\) o \\(n+1\\)?

Se verifica el ejemplo 3.18 y se explora qué ocurre fuera de la normalidad.

```python
n = 10
poblaciones = {
    "normal": lambda size: rng.normal(0, 1, size),
    "t con 5 g.l. (var 1)": lambda size: rng.standard_t(5, size) / np.sqrt(5 / 3),
}
for nombre, genera in poblaciones.items():
    x = genera((B, n))
    sc = ((x - x.mean(axis=1, keepdims=True)) ** 2).sum(axis=1)
    print(nombre)
    for divisor in [n - 1, n, n + 1]:
        est = sc / divisor
        print(f"   divisor {divisor:2d}: sesgo={est.mean() - 1:6.3f}  ECM={np.mean((est - 1)**2):.4f}")
```

**Actividad.** Con la población \\(t\\) el divisor que minimiza el ECM es mayor que \\(n+1\\). Agregue divisores 12, 14 y 16 a la simulación para comprobarlo, y explique el fenómeno con la fórmula de \\(\mathrm{Var}(S^2)\\) del ejercicio 10 de la Unidad 2.

---

## Práctica 3.4. Cota de Cramér-Rao y eficiencia asintótica del EMV

En el modelo \\(\mathrm{Exp}(\lambda)\\), el EMV de \\(\lambda\\) es \\(1/\overline{X}\\) y la cota para estimadores insesgados es \\(\lambda^2/n\\). Se comparan el EMV, el estimador insesgado \\((n-1)/\sum X\_i\\) del ejemplo 3.35 y la cota.

```python
lam = 2.0
print("   n   var(EMV)   var(insesgado)   cota CR   eficiencia insesgado")
for n in [5, 10, 30, 100]:
    s = rng.exponential(scale=1 / lam, size=(B, n)).sum(axis=1)
    emv = n / s
    ins = (n - 1) / s
    cota = lam**2 / n
    print(f"{n:4d}  {emv.var(ddof=1):9.4f}  {ins.var(ddof=1):14.4f}  {cota:9.4f}"
          f"  {cota / ins.var(ddof=1):10.3f}")

# Normalidad asintótica del EMV: sqrt(n I(lambda)) (EMV - lambda) -> N(0, 1)
n = 100
emv = n / rng.exponential(scale=1 / lam, size=(B, n)).sum(axis=1)
z = np.sqrt(n) * (emv - lam) / lam
stats.probplot(z, dist="norm", plot=plt)
plt.title("EMV de λ estandarizado, n = 100")
plt.show()
```

**Actividad.** Compare la eficiencia simulada del estimador insesgado con el valor teórico \\((n-2)/n\\). Observe que el EMV, además de sesgado, tiene más varianza que el estimador insesgado cuando \\(n\\) es pequeño; cuando \\(n\\) crece, ambas varianzas se acercan a la cota, como predice la eficiencia asintótica del EMV.
