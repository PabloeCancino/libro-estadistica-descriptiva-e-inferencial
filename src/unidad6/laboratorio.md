# Laboratorio de la Unidad 6

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(244)
```

---

## Práctica 6.1. Pruebas ji cuadrada con SciPy

Se reproducen los ejemplos 6.2 y 6.3.

```python
# Bondad de ajuste: Mendel
obs = np.array([315, 108, 101, 32])
p0 = np.array([9, 3, 3, 1]) / 16
res = stats.chisquare(obs, f_exp=obs.sum() * p0)
print(f"X2 = {res.statistic:.3f}, p = {res.pvalue:.3f}")

# Razón de verosimilitudes G2 con el mismo número de grados de libertad
res_g = stats.power_divergence(obs, f_exp=obs.sum() * p0, lambda_="log-likelihood")
print(f"G2 = {res_g.statistic:.3f}, p = {res_g.pvalue:.3f}")

# Independencia: turno y satisfacción
tabla = np.array([[20, 50, 50],
                  [25, 35, 20]])
x2, p, gl, esperadas = stats.chi2_contingency(tabla, correction=False)
print(f"X2 = {x2:.2f}, gl = {gl}, p = {p:.3f}")
print("Esperadas:\n", esperadas.round(1))
print("Residuos de Pearson:\n", ((tabla - esperadas) / np.sqrt(esperadas)).round(2))
```

Cuando se estiman \\(m\\) parámetros para calcular las frecuencias esperadas, `stats.chisquare` necesita el argumento `ddof=m` para usar \\(k - 1 - m\\) grados de libertad.

**Actividad.** Ajuste una distribución de Poisson a los conteos 0, 1, 2, 3, 4 o más con frecuencias 35, 40, 15, 7, 3, estimando \\(\lambda\\) con la media (tome 4 para la última clase). Calcule \\(X^2\\) con `ddof=1` y compare el valor p con el que se obtendría si se olvidara restar el grado de libertad.

---

## Práctica 6.2. ¿Cuándo es buena la aproximación ji cuadrada?

Se estima el tamaño real de la prueba de bondad de ajuste de nivel nominal 0.05 cuando algunas frecuencias esperadas son pequeñas.

```python
B = 20_000
p0 = np.array([0.7, 0.1, 0.1, 0.1])
for n in [10, 20, 50, 200]:
    N = rng.multinomial(n, p0, size=B)
    E = n * p0
    X2 = ((N - E) ** 2 / E).sum(axis=1)
    tam = np.mean(X2 > stats.chi2.isf(0.05, len(p0) - 1))
    print(f"n = {n:3d}, mínima esperada = {E.min():5.1f}, tamaño estimado = {tam:.4f}")
```

**Actividad.** Repita con \\(p\_0 = (0.25, 0.25, 0.25, 0.25)\\). ¿Qué tan conservadora resulta la regla de Cochran de la sección 6.1?

---

## Práctica 6.3. Potencia de las pruebas de rangos frente a la prueba t

Se compara la potencia de Mann-Whitney y de la prueba \\(t\\) (Welch) para detectar un desplazamiento \\(\Delta\\) entre dos poblaciones, primero normales y después con colas pesadas (\\(t\\) con 3 grados de libertad).

```python
B = 2_000
n1 = n2 = 20
deltas = [0.0, 0.4, 0.8, 1.2]
for nombre, generador in [("normal", lambda s: rng.normal(size=s)),
                          ("t con 3 gl", lambda s: rng.standard_t(3, size=s))]:
    print(nombre)
    for d in deltas:
        x = generador((B, n1)) + d
        y = generador((B, n2))
        p_t = stats.ttest_ind(x, y, axis=1, equal_var=False).pvalue
        p_mw = stats.mannwhitneyu(x, y, axis=1, method="asymptotic").pvalue
        print(f"  Δ = {d:.1f}: potencia t = {np.mean(p_t < 0.05):.3f}, "
              f"Mann-Whitney = {np.mean(p_mw < 0.05):.3f}")
```

**Actividad.** Relacione los resultados con las eficiencias relativas asintóticas de la sección 6.2. Repita con datos exponenciales.

---

## Práctica 6.4. Cómo se ven los gráficos QQ

Se grafican muestras de tamaño 50 de cuatro poblaciones contra la normal estándar.

```python
n = 50
muestras = {
    "normal": rng.normal(10, 2, n),
    "t con 3 gl (colas pesadas)": rng.standard_t(3, n),
    "exponencial (asimétrica)": rng.exponential(1, n),
    "uniforme (colas ligeras)": rng.uniform(0, 1, n),
}
fig, ejes = plt.subplots(2, 2, figsize=(8, 7))
for eje, (nombre, x) in zip(ejes.ravel(), muestras.items()):
    stats.probplot(x, dist="norm", plot=eje)
    eje.set_title(nombre)
fig.tight_layout()
plt.show()
```

Para educar el ojo, conviene ver cuánto varían los gráficos de muestras que sí son normales:

```python
fig, ejes = plt.subplots(3, 3, figsize=(8, 8))
for eje in ejes.ravel():
    stats.probplot(rng.normal(size=15), dist="norm", plot=eje)
    eje.set_title("")
    eje.set_xlabel("")
    eje.set_ylabel("")
fig.suptitle("Nueve muestras normales de tamaño 15")
fig.tight_layout()
plt.show()
```

**Actividad.** Compare cada gráfico de la primera figura con la tabla de formas de la sección 6.3.1. Elabore el gráfico QQ de los tiempos de secado del ejemplo 6.11 y decida si se parece más a los de la segunda figura o a los de la primera.

---

## Práctica 6.5. Potencia de la prueba de Shapiro-Wilk

```python
B = 1_000
for n in [10, 30, 100, 500]:
    rech_t = np.mean([stats.shapiro(rng.standard_t(5, n)).pvalue < 0.05 for _ in range(B)])
    rech_e = np.mean([stats.shapiro(rng.exponential(size=n)).pvalue < 0.05 for _ in range(B)])
    rech_n = np.mean([stats.shapiro(rng.normal(size=n)).pvalue < 0.05 for _ in range(B)])
    print(f"n = {n:3d}: normal {rech_n:.3f}, t5 {rech_t:.3f}, exponencial {rech_e:.3f}")
```

**Actividad.** Con base en estos resultados y en lo dicho en la sección 4.2.1 sobre la robustez del intervalo \\(t\\), redacte un párrafo que explique por qué no conviene decidir entre la prueba \\(t\\) y la de Mann-Whitney únicamente con el valor p de Shapiro-Wilk.
