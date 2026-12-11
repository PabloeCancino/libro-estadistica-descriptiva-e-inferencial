"""Figura 1.2. La misma muestra con tres elecciones del número de clases.

Muestra: 200 datos de una exponencial de media 2, con la semilla 244; es la
misma muestra de la práctica 1.2 del laboratorio.
Salida: src/img/unidad1/histogramas-clases.svg
"""

import numpy as np
from scipy import stats

from estilo import AZUL, NARANJA, SEMILLA, TEXTO, guardar, plt

rng = np.random.default_rng(SEMILLA)
x = rng.exponential(scale=2.0, size=200)
malla = np.linspace(0, x.max(), 300)

fig, ejes = plt.subplots(1, 3, figsize=(9.6, 3.3), sharey=True)
for ax, (clases, titulo) in zip(ejes, [(5, "5 clases"), ("sturges", "Sturges"),
                                       ("fd", "Freedman-Diaconis")]):
    alturas, bordes, _ = ax.hist(x, bins=clases, density=True, color=AZUL, edgecolor="white",
                                 linewidth=1)
    ax.plot(malla, stats.expon(scale=2.0).pdf(malla), color=NARANJA, lw=2)
    ax.set_title(f"{titulo}: {len(alturas)} clases" if clases != 5 else titulo, color=TEXTO)
    ax.set_xlabel("x")
ejes[0].set_ylabel("Densidad")
ejes[0].text(2.6, 0.42, "densidad\nexponencial", color=TEXTO, fontsize=9.5, va="center")
fig.subplots_adjust(wspace=0.08)

guardar(fig, 1, "histogramas-clases")
