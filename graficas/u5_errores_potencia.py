"""Figura 5.1. Errores tipo I y II y función de potencia del ejemplo 5.5.

alpha = 0.05, sigma = 10, n = 25, alternativa mu = mu0 + 5. Se grafica en
términos de la diferencia X̄ − mu0, cuyo error estándar es sigma/sqrt(n) = 2.
Salida: src/img/unidad5/errores-potencia.svg
"""

import numpy as np
from scipy import stats

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

alfa, sigma, n, delta = 0.05, 10, 25, 5
ee = sigma / np.sqrt(n)
c = stats.norm.isf(alfa) * ee
beta = stats.norm.cdf(c, loc=delta, scale=ee)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.0, 3.8), gridspec_kw={"width_ratios": [1.35, 1]})

x = np.linspace(-7, 12, 800)
f0 = stats.norm.pdf(x, 0, ee)
f1 = stats.norm.pdf(x, delta, ee)
a1.plot(x, f0, color=TEXTO_2, lw=1.8)
a1.plot(x, f1, color=AZUL, lw=1.8)
a1.fill_between(x, f0, where=x >= c, color=NARANJA, alpha=0.75, lw=0)
a1.fill_between(x, f1, where=x <= c, color=AZUL, alpha=0.28, lw=0)
a1.axvline(c, color=TEXTO, lw=1.2)
a1.text(c, 0.245, f"valor crítico {c:.2f}", fontsize=9, color=TEXTO, va="top", ha="center",
        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))
a1.text(-2.2, 0.185, "bajo H₀\nμ = μ₀", ha="right", fontsize=9.5, color=TEXTO_2)
a1.text(7.3, 0.185, "bajo H₁\nμ = μ₀ + 5", ha="left", fontsize=9.5, color=AZUL)
a1.annotate(f"α = {alfa:.2f}\n(error tipo I)", xy=(4.0, 0.012), xytext=(7.6, 0.08),
            fontsize=9.5, color=TEXTO, arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
a1.annotate(f"β = {beta:.3f}\n(error tipo II)", xy=(2.4, 0.05), xytext=(-6.6, 0.12),
            fontsize=9.5, color=TEXTO, arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
a1.set_ylim(0, 0.25)
a1.set_yticks([])
a1.spines["left"].set_visible(False)
a1.set_xlabel("x̄ − μ₀")
a1.set_title("Densidad de X̄ − μ₀ con n = 25", color=TEXTO)

d = np.linspace(-4, 12, 400)
for nn, color, nombre in [(25, AZUL, "n = 25"), (100, NARANJA, "n = 100")]:
    pot = stats.norm.sf(stats.norm.isf(alfa) - np.sqrt(nn) * d / sigma)
    a2.plot(d, pot, color=color, lw=2, label=nombre)
a2.axhline(alfa, color=TEXTO_2, lw=0.9, ls=":")
a2.text(11.8, alfa + 0.02, "α", ha="right", va="bottom", fontsize=9.5, color=TEXTO_2)
p5 = 1 - beta
a2.scatter([delta], [p5], s=60, facecolor="white", edgecolor=AZUL, linewidth=2, zorder=4)
a2.annotate(f"{p5:.3f}", xy=(delta, p5), xytext=(delta + 1.3, p5 - 0.12), fontsize=9.5,
            color=TEXTO, arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
a2.set_ylim(0, 1.03)
a2.set_xlabel("μ − μ₀")
a2.set_ylabel("Potencia π(μ)")
a2.yaxis.grid(True)
a2.set_axisbelow(True)
a2.legend(loc="center right", fontsize=9.5)
a2.set_title("Función de potencia", color=TEXTO)

fig.subplots_adjust(wspace=0.22)
guardar(fig, 5, "errores-potencia")
print(f"c={c:.3f} beta={beta:.4f} potencia={1 - beta:.4f}")
