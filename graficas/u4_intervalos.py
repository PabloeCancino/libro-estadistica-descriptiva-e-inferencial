"""Figura 4.1. Cien intervalos t de 95 % para mu = 50 (práctica 4.1 del laboratorio).

Se reproducen las mismas cien muestras de la práctica: semilla 244, n = 15, N(50, 10²).
Salida: src/img/unidad4/cobertura-intervalos.svg
"""

import numpy as np
from scipy import stats

from estilo import AZUL, NARANJA, SEMILLA, TEXTO, TEXTO_2, guardar, plt

rng = np.random.default_rng(SEMILLA)
mu, sigma, n, alfa = 50, 10, 15, 0.05
x = rng.normal(mu, sigma, size=(100, n))
media = x.mean(axis=1)
margen = stats.t.isf(alfa / 2, n - 1) * x.std(axis=1, ddof=1) / np.sqrt(n)
inf, sup = media - margen, media + margen
cubre = (inf <= mu) & (mu <= sup)

fig, ax = plt.subplots(figsize=(6.4, 7.6))
ax.axvline(mu, color=TEXTO_2, lw=1.2, ls=(0, (5, 3)), zorder=1)
for i in range(100):
    color = AZUL if cubre[i] else NARANJA
    ax.hlines(i + 1, inf[i], sup[i], color=color, lw=1.6 if cubre[i] else 2.4, zorder=2)
    ax.scatter([media[i]], [i + 1], s=7, color=color, zorder=3)
ax.set_ylim(0, 101.5)
ax.set_xlim(33, 67)
ax.set_xlabel("Intervalo de confianza de 95 % para μ")
ax.set_ylabel("Muestra")
ax.set_title(f"{cubre.sum()} de 100 intervalos contienen a μ", color=TEXTO)

guardar(fig, 4, "cobertura-intervalos")
print("cubren:", cubre.sum(), "fallan:", np.where(~cubre)[0] + 1)
