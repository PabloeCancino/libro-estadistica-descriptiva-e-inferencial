"""Figuras 7.1 y 7.2. Recta de mínimos cuadrados del ejemplo 7.4 y sus residuos.

Salidas: src/img/unidad7/recta-residuos.svg y src/img/unidad7/residuos-ajustados.svg
"""

import numpy as np

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

x = np.array([2, 3, 4, 5, 6, 6, 7, 8, 9, 10], dtype=float)
y = np.array([58, 62, 65, 70, 68, 75, 78, 80, 85, 88], dtype=float)
sxx = ((x - x.mean()) ** 2).sum()
b1 = ((x - x.mean()) * (y - y.mean())).sum() / sxx
b0 = y.mean() - b1 * x.mean()
ajust = b0 + b1 * x
e = y - ajust
s = np.sqrt((e**2).sum() / (len(x) - 2))
h = 1 / len(x) + (x - x.mean()) ** 2 / sxx
r = e / (s * np.sqrt(1 - h))

# Figura 7.1: la recta y los residuos como segmentos verticales.
fig, ax = plt.subplots(figsize=(6.6, 4.2))
ax.plot([1.5, 10.5], [b0 + b1 * 1.5, b0 + b1 * 10.5], color=NARANJA, lw=2, zorder=2)
ax.vlines(x, ajust, y, color=TEXTO_2, lw=1.2, zorder=1)
ax.scatter(x, y, s=46, color=AZUL, edgecolor="white", linewidth=1.2, zorder=3)
ax.text(2.0, 86, f"ŷ = {b0:.1f} + {b1:.3f} x", ha="left", va="top",
        fontsize=10, color=TEXTO)
i = int(np.argmax(np.abs(e)))
ax.annotate(f"residuo e = {e[i]:+.2f}".replace("-", "−"), xy=(x[i], (y[i] + ajust[i]) / 2),
            xytext=(x[i] + 0.8, 63), fontsize=9.5, color=TEXTO,
            arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.8))
ax.set_xlabel("Horas semanales de estudio, x")
ax.set_ylabel("Calificación, y")
ax.set_xlim(1.2, 10.8)
guardar(fig, 7, "recta-residuos")

# Figura 7.2: residuos estandarizados contra valores ajustados.
fig, ax = plt.subplots(figsize=(6.6, 3.6))
ax.axhline(0, color=TEXTO_2, lw=1)
for lim in (-2, 2):
    ax.axhline(lim, color=TEXTO_2, lw=0.9, ls=(0, (4, 3)))
ax.scatter(ajust, r, s=46, color=AZUL, edgecolor="white", linewidth=1.2, zorder=3)
ax.set_ylim(-3, 3)
ax.set_xlabel("Valor ajustado ŷᵢ")
ax.set_ylabel("Residuo estandarizado rᵢ")
guardar(fig, 7, "residuos-ajustados")

print(f"b0={b0:.3f} b1={b1:.4f} s={s:.3f}")
print("e =", np.round(e, 2), "\nr =", np.round(r, 2))
