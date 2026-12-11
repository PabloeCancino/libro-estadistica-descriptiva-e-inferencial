"""Figura 6.1. Formas típicas del gráfico QQ normal, sin ruido de muestreo.

Cada panel grafica los cuantiles teóricos de una distribución contra los de
la normal estándar en las posiciones p_k = (k − 0.5)/n, con n = 40. La recta
pasa por los cuartiles. El último panel usa cuantiles normales con un valor
atípico agregado. Las muestras simuladas de la práctica 6.4 se comparan con
estas formas.
Salida: src/img/unidad6/qq-formas.svg
"""

import numpy as np
from scipy import stats

from estilo import AZUL, TEXTO, TEXTO_2, guardar, plt

n = 40
p = (np.arange(1, n + 1) - 0.5) / n
z = stats.norm.ppf(p)

atipico = stats.norm.ppf(p).copy()
atipico[-1] = 4.6

casos = [
    ("Compatible con normalidad", stats.norm.ppf(p)),
    ("Colas pesadas (t con 3 gl)", stats.t.ppf(p, 3)),
    ("Colas ligeras (uniforme)", stats.uniform.ppf(p)),
    ("Asimetría positiva (χ² con 3 gl)", stats.chi2.ppf(p, 3)),
    ("Asimetría negativa (−χ² con 3 gl)", -stats.chi2.ppf(1 - p, 3)),
    ("Un valor atípico", np.sort(atipico)),
]

fig, ejes = plt.subplots(2, 3, figsize=(9.6, 6.0))
for ax, (titulo, q) in zip(ejes.ravel(), casos):
    # Recta por los cuartiles, como en la lectura usual del gráfico.
    q1, q3 = np.quantile(q, [0.25, 0.75])
    z1, z3 = stats.norm.ppf([0.25, 0.75])
    pendiente = (q3 - q1) / (z3 - z1)
    ordenada = q1 - pendiente * z1
    zz = np.array([-2.6, 2.6])
    ax.plot(zz, ordenada + pendiente * zz, color=TEXTO_2, lw=1, ls=(0, (5, 3)))
    ax.scatter(z, q, s=16, color=AZUL, zorder=3)
    ax.set_title(titulo, color=TEXTO, fontsize=10)
    ax.set_xticks([-2, 0, 2])
    ax.tick_params(labelsize=9)
for ax in ejes[1]:
    ax.set_xlabel("Cuantil normal estándar", fontsize=9.5)
for ax in ejes[:, 0]:
    ax.set_ylabel("Cuantil de los datos", fontsize=9.5)
fig.subplots_adjust(wspace=0.3, hspace=0.42)

guardar(fig, 6, "qq-formas")
