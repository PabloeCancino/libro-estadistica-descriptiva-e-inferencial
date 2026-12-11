"""Figura 2.1. Densidades ji cuadrada, t de Student y F para varios grados de libertad.

Salida: src/img/unidad2/densidades-ji-t-f.svg
"""

import numpy as np
from scipy import stats

from estilo import AMARILLO, AQUA, AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(10.4, 3.4))
colores = [AZUL, NARANJA, AQUA, AMARILLO]

x = np.linspace(0.001, 16, 600)
for nu, c in zip([1, 2, 4, 8], colores):
    a1.plot(x, stats.chi2.pdf(x, nu), color=c, label=f"ν = {nu}")
a1.set_ylim(0, 0.55)
a1.set_title("Ji cuadrada χ²ᵥ", color=TEXTO)
a1.set_xlabel("x")
a1.set_ylabel("Densidad")
a1.legend(fontsize=9)

x = np.linspace(-4.5, 4.5, 600)
a2.plot(x, stats.norm.pdf(x), color=TEXTO_2, lw=1.4, ls=(0, (5, 3)), label="N(0, 1)")
for nu, c in zip([1, 3, 10], colores):
    a2.plot(x, stats.t.pdf(x, nu), color=c, label=f"ν = {nu}")
a2.set_title("t de Student tᵥ", color=TEXTO)
a2.set_xlabel("t")
a2.legend(fontsize=9)

x = np.linspace(0.001, 4.5, 600)
for (n1, n2), c in zip([(2, 10), (5, 10), (10, 30)], colores):
    a3.plot(x, stats.f.pdf(x, n1, n2), color=c, label=f"ν₁ = {n1}, ν₂ = {n2}")
a3.set_ylim(0, 1.05)
a3.set_title("F de Snedecor F(ν₁, ν₂)", color=TEXTO)
a3.set_xlabel("f")
a3.legend(fontsize=9)

fig.subplots_adjust(wspace=0.22)
guardar(fig, 2, "densidades-ji-t-f")
