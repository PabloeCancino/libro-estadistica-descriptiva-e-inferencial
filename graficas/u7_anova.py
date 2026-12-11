"""Figura 7.3. Descomposición de la variabilidad en el ejemplo 7.19.

Salida: src/img/unidad7/anova-metodos.svg
"""

import numpy as np

from estilo import AQUA, AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

grupos = {"A": [72, 75, 70, 78, 74], "B": [80, 85, 79, 83, 82], "C": [71, 68, 74, 70, 69]}
colores = [AZUL, NARANJA, AQUA]
todos = np.concatenate([np.array(v, float) for v in grupos.values()])
media_global = todos.mean()

fig, ax = plt.subplots(figsize=(6.8, 4.3))
ax.axhline(media_global, color=TEXTO_2, lw=1.2, ls=(0, (5, 4)), zorder=1)
ax.text(2.75, media_global + 0.25, f"media general {media_global:.2f}", ha="right",
        va="bottom", fontsize=9.5, color=TEXTO)
desplaz = np.linspace(-0.2, 0.2, 5)
for i, ((nombre, v), color) in enumerate(zip(grupos.items(), colores)):
    v = np.array(v, float)
    m = v.mean()
    ax.scatter(i + desplaz, v, s=48, color=color, edgecolor="white", linewidth=1.2, zorder=3)
    ax.hlines(m, i - 0.3, i + 0.3, color=TEXTO, lw=2, zorder=4)
    ax.text(i + 0.34, m, f"{m:.1f}", va="center", ha="left", fontsize=9.5, color=TEXTO)

# Una observación descompuesta: entre métodos y dentro del método.
v = np.array(grupos["B"], float)
j = int(np.argmax(v))
x0, y0, m0 = 1 + desplaz[j], v[j], v.mean()
xa = 1 - 0.42
ax.annotate("", xy=(xa, m0), xytext=(xa, media_global),
            arrowprops=dict(arrowstyle="-|>", color=TEXTO, lw=1.4, shrinkA=0, shrinkB=0))
ax.annotate("", xy=(xa, y0), xytext=(xa, m0),
            arrowprops=dict(arrowstyle="-|>", color=TEXTO_2, lw=1.4, shrinkA=0, shrinkB=0))
ax.hlines(y0, xa, x0, color=TEXTO_2, lw=0.8, ls=":")
ax.text(xa - 0.05, (media_global + m0) / 2, "entre\nmétodos", ha="right", va="center",
        fontsize=9.5, color=TEXTO)
ax.text(xa - 0.05, (m0 + y0) / 2, "dentro", ha="right", va="center", fontsize=9.5,
        color=TEXTO_2)

ax.set_xticks(range(3), [f"Método {k}" for k in grupos])
ax.tick_params(axis="x", length=0)
ax.set_xlim(-0.6, 2.8)
ax.set_ylabel("Promedio del grupo en el examen")
ax.yaxis.grid(True)
ax.set_axisbelow(True)

guardar(fig, 7, "anova-metodos")
