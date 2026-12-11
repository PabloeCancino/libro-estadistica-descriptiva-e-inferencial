"""Figura 5.2. El valor p como área de cola y su distribución bajo H0 y bajo H1.

Prueba del ejemplo 5.5: Z = (X̄ − mu0)/(sigma/sqrt(n)), rechazo para Z grande,
sigma = 10, n = 25. Bajo H1 (mu = mu0 + 5), Z ~ N(2.5, 1). Las barras son
probabilidades exactas de cada intervalo de ancho 0.05 (sin simulación).
Salida: src/img/unidad5/valor-p.svg
"""

import numpy as np
from scipy import stats

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

alfa, delta = 0.05, 2.5  # delta = sqrt(n)(mu − mu0)/sigma
z_obs = 2.1
p_obs = stats.norm.sf(z_obs)

fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(10.6, 3.4),
                                 gridspec_kw={"width_ratios": [1.15, 1, 1]})

z = np.linspace(-3.5, 3.5, 500)
a1.plot(z, stats.norm.pdf(z), color=TEXTO_2, lw=1.8)
a1.fill_between(z, stats.norm.pdf(z), where=z >= z_obs, color=NARANJA, alpha=0.85, lw=0)
a1.axvline(z_obs, color=TEXTO, lw=1.2)
a1.text(z_obs - 0.12, 0.43, f"z observado = {z_obs}", ha="right", va="bottom", fontsize=9.5,
        color=TEXTO)
a1.annotate(f"p = {p_obs:.3f}", xy=(2.45, 0.012), xytext=(2.35, 0.15), fontsize=10,
            color=TEXTO, arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
a1.set_ylim(0, 0.5)
a1.set_yticks([])
a1.spines["left"].set_visible(False)
a1.set_xlabel("z")
a1.set_title("Valor p: cola bajo H₀", color=TEXTO)

bordes = np.linspace(0, 1, 21)
# P = 1 − Φ(Z): P ≤ p  ⇔  Z ≥ Φ⁻¹(1 − p)
def prob_bins(desplazamiento):
    cdf = stats.norm.sf(stats.norm.isf(bordes), loc=desplazamiento)
    cdf[0], cdf[-1] = 0.0, 1.0
    return np.diff(cdf)

for ax, despl, titulo in [(a2, 0.0, "Bajo H₀: uniforme"),
                          (a3, delta, "Bajo H₁: μ = μ₀ + 5")]:
    probs = prob_bins(despl)
    colores = [NARANJA if i == 0 else AZUL for i in range(len(probs))]
    ax.bar(bordes[:-1], probs, width=0.05, align="edge", color=colores, edgecolor="white",
           linewidth=1)
    ax.text(0.06, probs[0] + 0.02, f"{probs[0]:.3f}", ha="left", va="bottom", fontsize=9.5,
            color=TEXTO)
    ax.set_ylim(0, 0.9)
    ax.set_xlim(0, 1)
    ax.set_xlabel("valor p")
    ax.set_title(titulo, color=TEXTO)
    ax.yaxis.grid(True)
    ax.set_axisbelow(True)
a2.set_ylabel("Probabilidad del intervalo")
a2.text(0.5, 0.35, "cada barra: 0.05", ha="center", fontsize=9.5, color=TEXTO_2)
a3.text(0.5, 0.35, "barra naranja: P ≤ 0.05,\nes decir, la potencia", ha="center",
        fontsize=9.5, color=TEXTO_2)

fig.subplots_adjust(wspace=0.28)
guardar(fig, 5, "valor-p")
print(f"p_obs={p_obs:.4f}  potencia={prob_bins(delta)[0]:.4f}")
