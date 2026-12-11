"""Figura 5.3. Trampa frecuente: confundir significancia estadística con relevancia práctica.

Tres estudios hipotéticos con el planteamiento del ejemplo 5.20 (sigma = 12, diferencia
relevante de 5 puntos, dos grupos independientes de n alumnos). Los intervalos son
de 95 % con sigma conocida: diferencia ± 1.96·12·sqrt(2/n).
Salida: src/img/unidad5/trampa-significancia.svg
"""

import numpy as np
from scipy import stats

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

sigma, relevante = 12.0, 5.0
estudios = [("A", 5000, 1.0), ("B", 15, 6.0), ("C", 122, 6.0)]

fig, ax = plt.subplots(figsize=(7.6, 3.4))
ax.axvspan(relevante, 20, color="#eef5fe", zorder=0)
ax.text(19.6, 2.72, "diferencias relevantes (≥ 5 puntos)", ha="right", va="center",
        fontsize=9, color=TEXTO_2)
ax.axvline(0, color=TEXTO_2, lw=1.2)
for fila, (nombre, n, dif) in enumerate(estudios):
    y = len(estudios) - 1 - fila
    ee = sigma * np.sqrt(2 / n)
    lo, hi = dif - 1.96 * ee, dif + 1.96 * ee
    p = 2 * stats.norm.sf(abs(dif) / ee)
    color = AZUL if p < 0.05 else NARANJA
    ax.hlines(y, lo, hi, color=color, lw=3)
    ax.scatter([dif], [y], s=50, color=color, zorder=3)
    texto_p = "p < 0.001" if p < 0.001 else f"p = {p:.2f}"
    ax.text(max(hi, 1.6) + 0.4, y, f"n = {n} por grupo · {texto_p}", va="center",
            fontsize=9.5, color=TEXTO)
ax.set_yticks(range(len(estudios)), [f"Estudio {e[0]}" for e in estudios][::-1])
ax.tick_params(axis="y", length=0)
ax.spines["left"].set_visible(False)
ax.set_xlim(-6, 20)
ax.set_ylim(-0.6, 2.95)
ax.set_xlabel("Diferencia de calificación media (puntos), intervalo de 95 %")

guardar(fig, 5, "trampa-significancia")
