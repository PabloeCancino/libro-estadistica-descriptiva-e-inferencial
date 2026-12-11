"""Figura 7.2. Trampa frecuente: extrapolar la recta del ejemplo 7.4 fuera de los datos.

Salida: src/img/unidad7/trampa-extrapolacion.svg
"""

import numpy as np

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

x = np.array([2, 3, 4, 5, 6, 6, 7, 8, 9, 10], dtype=float)
y = np.array([58, 62, 65, 70, 68, 75, 78, 80, 85, 88], dtype=float)
b1, b0 = np.polyfit(x, y, 1)
x0 = 30
y0 = b0 + b1 * x0

fig, ax = plt.subplots(figsize=(7.2, 3.9))
ax.axvspan(x.min(), x.max(), color="#eef5fe", zorder=0)
ax.text((x.min() + x.max()) / 2, 172, "rango de los datos", ha="center", va="top",
        fontsize=9, color=TEXTO_2)
ax.axhline(100, color=TEXTO_2, lw=1, ls=":")
ax.text(31.5, 101.5, "calificación máxima: 100", ha="right", va="bottom", fontsize=9,
        color=TEXTO_2)
ax.plot([x.min(), x.max()], [b0 + b1 * x.min(), b0 + b1 * x.max()], color=NARANJA, lw=2)
ax.plot([x.max(), x0], [b0 + b1 * x.max(), y0], color=NARANJA, lw=2, ls=(0, (5, 3)))
ax.scatter(x, y, s=36, color=AZUL, edgecolor="white", linewidth=1, zorder=3)
ax.scatter([x0], [y0], s=70, facecolor="white", edgecolor=NARANJA, linewidth=2, zorder=4)
ax.annotate(f"ŷ(30) = {y0:.1f}", xy=(x0, y0), xytext=(x0 - 9, y0 + 2), fontsize=10,
            color=TEXTO, va="center", arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
ax.set_xlim(0, 32)
ax.set_ylim(50, 175)
ax.set_xlabel("Horas semanales de estudio, x")
ax.set_ylabel("Calificación")

guardar(fig, 7, "trampa-extrapolacion")
print(f"y(30) = {y0:.2f}")
