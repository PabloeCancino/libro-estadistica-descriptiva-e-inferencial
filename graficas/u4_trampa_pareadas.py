"""Figura 4.2. Trampa frecuente: analizar datos pareados como independientes (ejemplo 4.10).

Salida: src/img/unidad4/trampa-pareadas.svg
"""

import numpy as np
from scipy import stats

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

despues = np.array([298, 312, 265, 341, 289, 305], dtype=float)
antes = np.array([276, 301, 250, 318, 280, 284], dtype=float)
n = len(antes)

d = despues - antes
ic_par = d.mean() + np.array([-1, 1]) * stats.t.isf(0.025, n - 1) * d.std(ddof=1) / np.sqrt(n)
v1, v2 = despues.var(ddof=1) / n, antes.var(ddof=1) / n
gl = (v1 + v2) ** 2 / (v1**2 / (n - 1) + v2**2 / (n - 1))
dif = despues.mean() - antes.mean()
ic_welch = dif + np.array([-1, 1]) * stats.t.isf(0.025, gl) * np.sqrt(v1 + v2)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.2, 3.8), gridspec_kw={"width_ratios": [1, 1.3]})

for i in range(n):
    a1.plot([0, 1], [antes[i], despues[i]], color=AZUL, lw=1.6, marker="o", markersize=6,
            markeredgecolor="white")
a1.set_xticks([0, 1], ["Antes", "Después"])
a1.set_xlim(-0.35, 1.35)
a1.set_ylabel("Tiempo de reacción (ms)")
a1.set_title("Cada línea es un estudiante", color=TEXTO)
a1.tick_params(axis="x", length=0)

a2.axvline(0, color=TEXTO_2, lw=1.2)
for y, (lo, hi), color, nombre in [(1, ic_par, AZUL, "Pareado (diferencias)"),
                                   (0, ic_welch, NARANJA, "Como independientes (Welch)")]:
    a2.hlines(y, lo, hi, color=color, lw=3)
    a2.scatter([(lo + hi) / 2], [y], s=50, color=color, zorder=3)
    a2.text(hi + 1.5, y, f"[{lo:.1f}, {hi:.1f}]".replace("-", "−"), va="center", fontsize=9.5,
            color=TEXTO)
a2.set_yticks([0, 1], ["Como independientes\n(Welch)", "Pareado\n(diferencias)"])
a2.tick_params(axis="y", length=0)
a2.set_ylim(-0.6, 1.6)
a2.set_xlim(-20, 68)
a2.set_xlabel("Intervalo de 95 % para el aumento medio (ms)")
a2.set_title("Mismos datos, dos análisis", color=TEXTO)
a2.spines["left"].set_visible(False)

fig.subplots_adjust(wspace=0.45)
guardar(fig, 4, "trampa-pareadas")
print(ic_par, ic_welch, gl)
