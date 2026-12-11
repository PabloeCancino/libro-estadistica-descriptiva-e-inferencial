"""Figura 2.2. Distribución simulada de la media muestral de una exponencial de media 4.

10 000 muestras simuladas (semilla 244) para cada n; la curva es la
aproximación normal N(4, 16/n) del teorema central del límite.
Salida: src/img/unidad2/tcl-exponencial.svg
"""

import numpy as np
from scipy import stats

from estilo import AZUL, NARANJA, SEMILLA, TEXTO, guardar, plt

rng = np.random.default_rng(SEMILLA)
media, B = 4.0, 10_000

fig, ejes = plt.subplots(1, 3, figsize=(9.8, 3.3))
for ax, n in zip(ejes, [1, 5, 30]):
    xbar = rng.exponential(scale=media, size=(B, n)).mean(axis=1)
    lim = (0, 20) if n == 1 else (0, 12) if n == 5 else (1.5, 7)
    ax.hist(xbar, bins=50, range=lim, density=True, color=AZUL, edgecolor="white", linewidth=0.6)
    malla = np.linspace(*lim, 400)
    ax.plot(malla, stats.norm.pdf(malla, media, media / np.sqrt(n)), color=NARANJA, lw=2)
    ax.set_title(f"n = {n}", color=TEXTO)
    ax.set_xlabel("x̄")
ejes[0].set_ylabel("Densidad")
fig.subplots_adjust(wspace=0.25)

guardar(fig, 2, "tcl-exponencial")
