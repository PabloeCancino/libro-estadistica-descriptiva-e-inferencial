"""Figura 1.4. El cuarteto de Anscombe (ejemplo 1.27) con su recta común.

Datos: Anscombe (1973), como en la práctica 1.4 del laboratorio.
Salida: src/img/unidad1/anscombe.svg
"""

import numpy as np

from estilo import AZUL, NARANJA, TEXTO, guardar, plt

x = np.array([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5])
x4 = np.array([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8])
ys = [np.array([8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
      np.array([9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
      np.array([7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
      np.array([6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])]

fig, ejes = plt.subplots(1, 4, figsize=(10.4, 3.0), sharex=True, sharey=True)
for ax, xx, yy, nombre in zip(ejes, [x, x, x, x4], ys, ["I", "II", "III", "IV"]):
    b, a = np.polyfit(xx, yy, 1)
    r = np.corrcoef(xx, yy)[0, 1]
    ax.plot([3, 20], [a + 3 * b, a + 20 * b], color=NARANJA, lw=1.8, zorder=2)
    ax.scatter(xx, yy, s=34, color=AZUL, edgecolor="white", linewidth=1, zorder=3)
    ax.set_title(f"{nombre}    r = {r:.3f}", color=TEXTO)
    ax.set_xlabel("x")
    ax.set_xticks([5, 10, 15, 20])
ejes[0].set_ylabel("y")
ejes[0].set_ylim(2.5, 13.5)
fig.subplots_adjust(wspace=0.08)

guardar(fig, 1, "anscombe")
