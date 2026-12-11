"""Figura 1.5. Trampa frecuente: leer r sin mirar la gráfica.

Izquierda: los pares del texto, y = x² con x = −2, …, 2, y la parábola de la que salen
(relación exacta, r = 0). Derecha: datos simulados (semilla 244) de dos grupos; dentro
de cada grupo la relación es negativa y, juntos, la correlación es positiva.
Salida: src/img/unidad1/trampa-correlacion.svg
"""

import numpy as np

from estilo import AZUL, NARANJA, SEMILLA, TEXTO, TEXTO_2, guardar, plt

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 3.6))

x = np.array([-2, -1, 0, 1, 2], dtype=float)
y = x**2
malla = np.linspace(-2.2, 2.2, 200)
a1.plot(malla, malla**2, color=TEXTO_2, lw=1, ls=(0, (4, 3)))
a1.scatter(x, y, s=60, color=AZUL, edgecolor="white", linewidth=1.3, zorder=3)
a1.set_title(f"y = x²: relación exacta, r = {np.corrcoef(x, y)[0, 1]:.0f}", color=TEXTO)
a1.set_xlabel("x")
a1.set_ylabel("y")

rng = np.random.default_rng(SEMILLA)
grupos = []
for centro_x, centro_y in [(2.0, 2.0), (6.0, 7.0)]:
    gx = rng.uniform(centro_x - 1.5, centro_x + 1.5, 25)
    gy = centro_y - 0.8 * (gx - centro_x) + rng.normal(0, 0.45, 25)
    grupos.append((gx, gy))
todos_x = np.concatenate([g[0] for g in grupos])
todos_y = np.concatenate([g[1] for g in grupos])
r_total = np.corrcoef(todos_x, todos_y)[0, 1]
for (gx, gy), color, marca, nombre in zip(grupos, [AZUL, NARANJA], ["o", "s"],
                                          ["grupo 1", "grupo 2"]):
    r = np.corrcoef(gx, gy)[0, 1]
    a2.scatter(gx, gy, s=34, marker=marca, color=color, edgecolor="white", linewidth=1,
               zorder=3, label=f"{nombre}: r = {r:.2f}".replace("-", "−"))
b, a = np.polyfit(todos_x, todos_y, 1)
a2.plot([0, 8], [a, a + 8 * b], color=TEXTO_2, lw=1.2, ls=(0, (4, 3)))
a2.set_title(f"Juntos: r = {r_total:.2f}", color=TEXTO)
a2.set_xlabel("x")
a2.legend(loc="lower right", fontsize=9)

fig.subplots_adjust(wspace=0.22)
guardar(fig, 1, "trampa-correlacion")
