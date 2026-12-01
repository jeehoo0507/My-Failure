"""Exploration 2, intuitive version: bars with the per-image token pattern written under each bar."""
import json, sys
from collections import defaultdict
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
HERE, OUT = Path(__file__).parent, Path(sys.argv[1])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.linewidth": 0.6, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.dpi": 300})
INK, MUTED, RULE = "#1f2328", "#6a737d", "#d0d7de"
R = defaultdict(dict)
for x in json.loads((HERE / "runs.json").read_text()):
    if x["dataset"] == "cub":
        R[(x["tier"], x["method"], float(x["keep"]))][x["seed"]] = x["val_acc_last"]
def v(t, m, k, seeds): return np.array([R[(t, m, float(k))][s] for s in seeds if s in R[(t, m, float(k))]])
def bars(ax, items, ylim, ce, full):
    ax.axhline(ce, color=MUTED, ls="--", lw=0.8); ax.axhline(full, color=MUTED, ls=":", lw=0.9)
    for i, (x, lab, c) in enumerate(items):
        ax.bar(i, x.mean() - ylim[0], bottom=ylim[0], width=0.62, color=c, alpha=0.22, ec=c, lw=0.8)
        ax.scatter(np.full(len(x), i) + np.linspace(-0.12, 0.12, len(x)), x, s=10, color=c, zorder=3, lw=0)
        ax.text(i, x.max() + 0.02 * (ylim[1] - ylim[0]), f"{x.mean():.1f}", ha="center", va="bottom", fontsize=6.8, color=c, fontweight="bold")
    ax.set_xticks(range(len(items)), [l for _, l, _ in items], fontsize=6.3, linespacing=1.3)
    ax.set_ylim(*ylim); ax.set_ylabel("val acc (%)")
    ax.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE (no teacher) {ce:.1f}"); ax.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD (196 every image) {full:.1f}")
    ax.legend(fontsize=5.8, frameon=False, loc="upper right", handlelength=1.6)
    ax.grid(axis="y", color=RULE, lw=0.4); ax.set_axisbelow(True); ax.tick_params(labelsize=6.6, width=0.6)
S, F = (0, 4, 5), (1, 2, 3)
fig, (a, b) = plt.subplots(1, 2, figsize=(9.0, 3.1), gridspec_kw={"wspace": 0.3})
# (a) all-or-nothing at mean K = 12
bars(a, [(v("screen", "maskedkd", 12, S), "fixed K\n29·29·29·29\n(MaskedKD)", "#4b5563"),
         (v("screen", "rand_dyn", 12, S), "all-or-nothing\n196·0·196·0\nrandom images", "#7a9e7e"),
         (v("screen", "dynkd", 12, S), "all-or-nothing\nuncertain images\n(student entropy)", "#b45309"),
         (v("screen", "align_dyn", 12, S), "all-or-nothing\ndisagreeing images\n(teacher vs student)", "#7c3aed"),
         (v("screen", "kdhist_dyn", 12, S), "all-or-nothing\nhigh-KD-loss\nimages", "#0e7490")],
     (73, 85), v("screen", "ce", 0, S).mean(), v("screen", "full", 196, S).mean())
a.set_xticks(range(5), ["fixed K\n12·12·12·12", "196·0·196·0\nrandom\nimages", "196·0·196·0\nuncertain\nimages", "196·0·196·0\ndisagreeing\nimages", "196·0·196·0\nhigh-KD-loss\nimages"], fontsize=6.2, linespacing=1.3)
a.set_title("Mean K = 12: who gets the teacher?", loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=12)
a.text(0, 1.015, "CUB screen seeds 0·4·5 · numbers under each bar = teacher tokens per image", transform=a.transAxes, fontsize=6.0, color=MUTED, va="bottom")
# (b) graded at mean K = 29
bars(b, [(v("final", "maskedkd", 29, F), "MaskedKD\nfixed\n29·29·29", "#4b5563"),
         (v("final", "rand_alloc", 29, F), "random\ncounts\n7·41·39…", "#cfcfcf"),
         (v("final", "trustmask_v1", 29, F), "v1\nfixed\n29·29·29", "#f59e0b"),
         (v("final", "trustmask_v2", 29, F), "v2 graded by\nteacher map\n19·29·39", "#7a9e7e"),
         (v("final", "trustmask_v2r", 29, F), "v2r graded\nat random\n19·29·39", "#a3a3a3")],
     (77, 85.5), v("final", "ce", 0, F).mean(), v("final", "full", 196, F).mean())
b.set_title("Mean K = 29: how many per image?", loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=12)
b.text(0, 1.015, "CUB final seeds 1–3 · v2 − v2r = −0.11 [−3.3, +3.1]: the signal adds nothing over random", transform=b.transAxes, fontsize=6.0, color=MUTED, va="bottom")
fig.savefig(OUT / "fig_e2_simple.png", bbox_inches="tight"); fig.savefig(OUT / "fig_e2_simple.pdf", bbox_inches="tight"); print("ok")
