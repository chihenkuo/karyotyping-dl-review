"""Quantitative overview figure (Fig. 3): model families, venues, data sources and external validation.

Usage: python scripts/make_quant_figure.py <results_dir> <out_stem> [--print]   (writes <out_stem>.pdf and .png)
Example: python scripts/make_quant_figure.py results figures/Fig3_quantitative_overview --print
The figure is drawn in the manuscript layout, 13.1 cm wide, with all text at 8 pt or larger. The --print flag is
accepted for compatibility with earlier versions and has no effect.
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

AD, STEM = Path(sys.argv[1]), sys.argv[2]
rows = list(csv.DictReader(open(AD / "coded_studies.csv", encoding="utf-8-sig")))
core = json.loads((AD / "core_coded.json").read_text(encoding="utf-8"))
P = ["2017–2020", "2021–2023", "2024–2026"]
n207 = Counter(r["period"] for r in rows)
ncore = Counter(s["period"] for s in core)

plt.rcParams.update({"font.family": "Arial", "font.size": 8.5, "axes.labelsize": 8.5, "axes.titlesize": 9,
                     "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.dpi": 600, "pdf.fonttype": 42, "axes.linewidth": 0.8})
PER_COL = ["#BBD4EA", "#5B9BD5", "#1F4E79"]

# Manuscript layout, 13.1 cm wide: (a) across the top, (b)-(d) side by side below, all text >= 8 pt.
FW, FH = 5.1, 5.25
fig = plt.figure(figsize=(FW, FH))

def axin(l, b, w, h):
    return fig.add_axes([l / FW, b / FH, w / FW, h / FH])

fam = ["CNN-based model", "Segmentation network", "Object detector", "Transformer", "Generative model",
       "Contrastive, SSL, foundation or language model"]
lab = ["CNN-based", "Segmentation net", "Object detector", "Transformer", "Generative model",
       "Contrastive/SSL/FM/LLM"]
ax = axin(1.2, 3.35, 3.8, 1.6); y = np.arange(len(fam))[::-1]; h = 0.26
for k, p in enumerate(P):
    v = [100 * sum(1 for r in rows if r["period"] == p and r["arch:" + f] == "True") / n207[p] for f in fam]
    ax.barh(y + (1 - k) * h, v, h, color=PER_COL[k], edgecolor="black", linewidth=0.4,
            label=f"{p} (n = {n207[p]})")
ax.set_yticks(y); ax.set_yticklabels(lab); ax.set_xlabel("Studies in period (%)"); ax.set_xlim(0, 80)
ax.set_title(f"(a) Model families, all {len(rows)} studies", loc="left", x=-0.3, fontsize=9)
ax.legend(frameon=False, loc="lower right", handlelength=1.0)
PL = ["'17–20", "'21–23", "'24–26"]

def stacked_p(ax, cats, colors, count, n_fn, title, labels, dark):
    bottom = np.zeros(3)
    for c, col, ll in zip(cats, colors, labels):
        v = np.array([100 * count(p, c) / n_fn(p) for p in P])
        ax.bar(range(3), v, 0.66, bottom=bottom, color=col, edgecolor="black", linewidth=0.4, label=ll)
        for i, (b, vv) in enumerate(zip(bottom, v)):
            if vv >= 8:
                ax.text(i, b + vv / 2, f"{vv:.0f}", ha="center", va="center", fontsize=8, color="black")
        bottom += v
    ax.set_ylim(0, 100); ax.set_ylabel("Share of studies (%)"); ax.set_title(title, loc="left", x=-0.32, fontsize=9)
    ax.set_xticks(range(3)); ax.set_xticklabels([f"{s}\nn = {n_fn(p)}" for s, p in zip(PL, P)])
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(-0.32, -0.3), ncol=1, handlelength=1.0,
              labelspacing=0.25, borderaxespad=0)

stacked_p(axin(0.45, 1.05, 1.18, 1.7), ["Journal", "Conference", "Preprint"], ["#0072B2", "#E69F00", "#999999"],
          lambda p, c: sum(1 for r in rows if r["period"] == p and r["venue"] == c), lambda p: n207[p],
          "(b) Venue, all studies", ["Journal", "Conference", "Preprint"], {"#0072B2"})
stacked_p(axin(2.15, 1.05, 1.18, 1.7), ["C", "P", "B", "U"], ["#D55E00", "#009E73", "#56B4E9", "#BBBBBB"],
          lambda p, c: sum(1 for s in core if s["period"] == p and s["data"] == c), lambda p: ncore[p],
          "(c) Data source, core studies", ["Clinical/private only", "Public only", "Both", "Not stated in abstract/synthetic"],
          {"#D55E00", "#009E73"})
ax = axin(3.85, 1.05, 1.18, 1.7); x = np.arange(3); w = 0.6
ne = [sum(1 for s in core if s["period"] == p and s["external"] == "E") for p in P]
nad = [sum(1 for s in core if s["period"] == p and s["external"] == "A") for p in P]
pe = [100 * a / ncore[p] for a, p in zip(ne, P)]; pa = [100 * a / ncore[p] for a, p in zip(nad, P)]
ax.bar(x, pe, w, color="#1F4E79", edgecolor="black", linewidth=0.4, label="Without retraining")
ax.bar(x, pa, w, bottom=pe, color="white", edgecolor="#1F4E79", hatch="/////", linewidth=0.4,
       label="After target adaptation")
for i in range(3):
    lab = f"{ne[i]}+{nad[i]}" if nad[i] else str(ne[i])
    ax.text(x[i], pe[i] + pa[i] + 0.4, lab, ha="center", va="bottom", fontsize=8)
top = max(e + a for e, a in zip(pe, pa))
ax.set_xticks(x); ax.set_xticklabels([f"{s}\nn = {ncore[p]}" for s, p in zip(PL, P)])
ax.set_ylabel("Tested on another site (%)")
ax.set_ylim(0, 5 * int(top / 5 + 2))
ax.set_title("(d) External testing, core", loc="left", x=-0.32, fontsize=9)
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(-0.32, -0.3), ncol=1, handlelength=1.0,
          labelspacing=0.25, borderaxespad=0)
fig.savefig(STEM + ".pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig(STEM + ".png", bbox_inches="tight", pad_inches=0.02, dpi=600)
print("saved", STEM)
