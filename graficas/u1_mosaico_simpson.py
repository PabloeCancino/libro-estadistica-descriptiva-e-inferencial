"""Figura 1.1. Datos de Charig et al. (1986): mosaico de la tabla agregada y paradoja de Simpson.

Datos: ejemplo 1.8 y sección 1.1.3.
Salida: src/img/unidad1/mosaico-simpson.svg
"""

from matplotlib.patches import Rectangle

from estilo import AZUL, NARANJA, TEXTO, TEXTO_2, guardar, plt

exitos = {"A": {"pequeño": (81, 87), "grande": (192, 263)},
          "B": {"pequeño": (234, 270), "grande": (55, 80)}}
total = {t: (sum(e for e, _ in g.values()), sum(n for _, n in g.values())) for t, g in exitos.items()}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 4.0), gridspec_kw={"width_ratios": [1, 1.25]})

# Mosaico: franjas de ancho f_j· (tratamiento) divididas en alturas f_l|j (resultado).
N = sum(n for _, n in total.values())
x, hueco = 0.0, 0.03
for trat in ("A", "B"):
    e, n = total[trat]
    ancho = n / N - hueco / 2
    alto_e = e / n
    ax1.add_patch(Rectangle((x, 0), ancho, alto_e, facecolor=AZUL, edgecolor="white", lw=2))
    ax1.add_patch(Rectangle((x, alto_e + hueco / 2), ancho, 1 - alto_e - hueco / 2,
                            facecolor=NARANJA, edgecolor="white", lw=2))
    ax1.text(x + ancho / 2, alto_e / 2, f"éxito\n{e}  ({100 * e / n:.1f} %)", ha="center",
             va="center", fontsize=10, color="white", fontweight="bold")
    ax1.text(x + ancho / 2, alto_e + (1 - alto_e) / 2, f"fracaso\n{n - e}", ha="center",
             va="center", fontsize=9.5, color=TEXTO)
    ax1.text(x + ancho / 2, -0.04, f"Tratamiento {trat}", ha="center", va="top", fontsize=10.5,
             color=TEXTO)
    x += ancho + hueco
ax1.set_xlim(0, 1 + hueco / 2)
ax1.set_ylim(-0.12, 1.02)
ax1.axis("off")
ax1.set_title("Tabla agregada (mosaico)", color=TEXTO)

# Proporción de éxito por tamaño del cálculo y en total.
grupos = [("Cálculo\npequeño", "pequeño"), ("Cálculo\ngrande", "grande"), ("Total", None)]
for i, (rotulo, clave) in enumerate(grupos):
    for trat, color, marca, dx in [("A", AZUL, "o", -0.12), ("B", NARANJA, "s", 0.12)]:
        e, n = exitos[trat][clave] if clave else total[trat]
        p = 100 * e / n
        ax2.scatter([i + dx], [p], s=70, marker=marca, color=color, edgecolor="white",
                    linewidth=1.3, zorder=3, label=f"Tratamiento {trat}" if i == 0 else None)
        ax2.text(i + dx + (0.1 if dx > 0 else -0.1), p, f"{p:.1f}", va="center",
                 ha="left" if dx > 0 else "right", fontsize=9.5, color=TEXTO)
ax2.axvline(1.5, color=TEXTO_2, lw=0.8, ls=":")
ax2.set_xticks(range(3), [g[0] for g in grupos])
ax2.tick_params(axis="x", length=0)
ax2.set_xlim(-0.6, 2.6)
ax2.set_ylim(64, 97)
ax2.set_ylabel("Porcentaje de éxito")
ax2.yaxis.grid(True)
ax2.set_axisbelow(True)
ax2.legend(loc="upper right", fontsize=9.5)
ax2.set_title("Éxito por tamaño del cálculo", color=TEXTO)

fig.subplots_adjust(wspace=0.18)
guardar(fig, 1, "mosaico-simpson")
