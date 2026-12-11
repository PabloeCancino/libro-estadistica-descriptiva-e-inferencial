"""Figura 1.3. Diagrama de caja anotado, con los cuartiles de la definición 1.20.

Datos: las once calificaciones de la sección 1.2.1 más el dato 35 (práctica 1.3).
Se dibuja a mano: Matplotlib calcula los cuartiles con otro método (ver la
advertencia de la sección 1.2.3).
Salida: src/img/unidad1/diagrama-caja.svg
"""

import numpy as np

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

calif = np.array([58, 62, 67, 67, 71, 73, 74, 78, 80, 85, 91, 35])
q1, q3 = np.quantile(calif, [0.25, 0.75], method="inverted_cdf")
mediana = np.median(calif)  # definición 1.13: promedio de los dos centrales
ric = q3 - q1
cerca_inf, cerca_sup = q1 - 1.5 * ric, q3 + 1.5 * ric
dentro = calif[(calif >= cerca_inf) & (calif <= cerca_sup)]
bigote_inf, bigote_sup = dentro.min(), dentro.max()
atipicos = calif[(calif < cerca_inf) | (calif > cerca_sup)]

fig, ax = plt.subplots(figsize=(8.4, 3.2))
y, alto = 0.0, 0.5
ax.add_patch(plt.Rectangle((q1, y - alto / 2), ric, alto, facecolor="#cce3fd", edgecolor=AZUL,
                           lw=2, zorder=2))
ax.vlines(mediana, y - alto / 2, y + alto / 2, color=AZUL, lw=3, zorder=3)
ax.hlines(y, bigote_inf, q1, color=AZUL, lw=2)
ax.hlines(y, q3, bigote_sup, color=AZUL, lw=2)
ax.vlines([bigote_inf, bigote_sup], y - alto / 4, y + alto / 4, color=AZUL, lw=2)
ax.scatter(atipicos, [y] * len(atipicos), s=70, facecolor="white", edgecolor=NARANJA,
           linewidth=2, zorder=4)
for c in (cerca_inf, cerca_sup):
    ax.vlines(c, -0.75, 0.75, color=TEXTO_2, lw=1, ls=(0, (4, 3)))

# Datos individuales arriba de la caja.
ax.scatter(calif, [0.62] * len(calif), s=18, color=TEXTO_2, zorder=3)

rotulos_arriba = [(q1, f"Q₁ = {q1:g}", q1 - 5, 0.95, "right"),
                  (mediana, f"mediana = {mediana:g}", mediana, 1.12, "center"),
                  (q3, f"Q₃ = {q3:g}", q3 + 5, 0.95, "left")]
for xv, texto, xt, yt, ha in rotulos_arriba:
    ax.annotate(texto, xy=(xv, y + alto / 2), xytext=(xt, yt), ha=ha, va="bottom",
                fontsize=9.5, color=TEXTO, arrowprops=dict(arrowstyle="-", color=TEXTO_2, lw=0.7))
abajo = [(bigote_inf, f"bigote\n{bigote_inf}"), (bigote_sup, f"bigote\n{bigote_sup}"),
         (cerca_inf, f"cerca\nQ₁ − 1.5 RIC = {cerca_inf:g}"),
         (cerca_sup, f"cerca\nQ₃ + 1.5 RIC = {cerca_sup:g}")]
ax.text(atipicos[0], -0.3, f"atípico\n{atipicos[0]}", ha="center", va="top", fontsize=9,
        color=TEXTO)
for xv, texto in abajo:
    ax.text(xv, -0.82, texto, ha="center", va="top", fontsize=9, color=TEXTO)
ax.annotate("", xy=(q3, -0.36), xytext=(q1, -0.36),
            arrowprops=dict(arrowstyle="<->", color=TEXTO_2, lw=1))
ax.text((q1 + q3) / 2, -0.4, f"RIC = {ric:g}", ha="center", va="top", fontsize=9,
        color=TEXTO_2)

ax.set_xlim(28, 108)
ax.set_ylim(-1.45, 1.45)
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.set_xlabel("Calificación")

guardar(fig, 1, "diagrama-caja")
print(q1, mediana, q3, ric, cerca_inf, cerca_sup, bigote_inf, bigote_sup, atipicos)
