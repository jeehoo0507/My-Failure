"""Gate 1 + 3 figure (Waterbirds final K=29 / K=12, WGA, seeds 1-3). Usage: python make_gate_fig.py <outdir>"""
import json, sys
from collections import defaultdict
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
HERE, OUT = Path(__file__).parent, Path(sys.argv[1])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.linewidth": 0.6, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.dpi": 300})
INK, MUTED, RULE = "#1f2328", "#6a737d", "#d0d7de"
R = defaultdict(list)
for x in json.loads((HERE / "runs.json").read_text()):
    if x["dataset"] == "waterbirds" and x["tier"] == "final" and x["seed"] in (1, 2, 3) and x["val_wga_last"] is not None:
        R[(x["method"], float(x["keep"]))].append(x["val_wga_last"])
def v(m, k): return np.array(R[(m, float(k))], float)
ITEMS = [("maskedkd", "MaskedKD\nonline", "#4b5563"), ("maskedkd_frozen", "MaskedKD\nfrozen\n(step-0)", "#9ca3af"),
         ("rollout", "rollout\n(student)", "#2563a8"), ("trustmask_v1", "v1: trust\nweight", "#f59e0b"),
         ("teacher_topk", "teacher\ntop-K", "#8b5cf6"), ("trustfilt", "v0: teacher\nfilter ∩\nstudent picks", "#c2410c")]
fig, axs = plt.subplots(1, 2, figsize=(7.6, 3.0), gridspec_kw={"wspace": 0.28, "width_ratios": [1.25, 1]})
for ax, k, items, ylim in [(axs[0], 29, ITEMS, (30, 80)), (axs[1], 12, [i for i in ITEMS if i[0] != "maskedkd_frozen"], (10, 80))]:
    ce, full = v("ce", 0).mean(), v("full", 196).mean()
    ax.axhline(ce, color=MUTED, ls="--", lw=0.8); ax.axhline(full, color=MUTED, ls=":", lw=0.9)
    for i, (m, lab, c) in enumerate(items):
        x = v(m, k)
        if not len(x): continue
        ax.bar(i, x.mean() - ylim[0], bottom=ylim[0], width=0.62, color=c, alpha=0.22, ec=c, lw=0.8)
        ax.scatter(np.full(len(x), i) + np.linspace(-0.12, 0.12, len(x)), x, s=10, color=c, zorder=3, lw=0)
        ax.text(i, x.max() + 1.2, f"{x.mean():.1f}", ha="center", va="bottom", fontsize=6.6, color=c, fontweight="bold")
    ax.set_xticks(range(len(items)), [l for _, l, _ in items], fontsize=5.9)
    ax.set_ylim(*ylim); ax.set_ylabel("worst-group acc (%)")
    ax.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE (no teacher) {ce:.1f}")
    ax.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD (196 tokens) {full:.1f}")
    ax.legend(fontsize=5.8, frameon=False, loc="upper left", handlelength=1.6)
    ax.grid(axis="y", color=RULE, lw=0.4); ax.set_axisbelow(True); ax.tick_params(labelsize=6.6, width=0.6)
axs[0].set_title("Waterbirds, K = 29 (15 %): gates 1 and 3", loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=12)
axs[0].text(0, 1.015, "final seeds 1–3 · online − frozen = −22.8 [−26.7, −18.9] · v0 − teacher top-K = +8.3", transform=axs[0].transAxes, fontsize=6.2, color=MUTED, va="bottom")
axs[1].set_title("K = 12 (6 %): same ordering", loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=12)
axs[1].text(0, 1.015, "final seeds 1–3", transform=axs[1].transAxes, fontsize=6.2, color=MUTED, va="bottom")
fig.savefig(OUT / "fig_gates.png", bbox_inches="tight"); fig.savefig(OUT / "fig_gates.pdf", bbox_inches="tight")
d = v("trustfilt", 29) - v("teacher_topk", 29); print("v0-topk", d, d.mean(), d.mean() - 4.303 * d.std(ddof=1) / 3 ** 0.5, d.mean() + 4.303 * d.std(ddof=1) / 3 ** 0.5)
d = v("trustfilt", 29) - v("rollout", 29); print("v0-rollout", d.mean(), d.mean() - 4.303 * d.std(ddof=1) / 3 ** 0.5)
d = v("trustfilt", 29) - v("full", 196); print("v0-full", d.mean(), d.mean() - 4.303 * d.std(ddof=1) / 3 ** 0.5)
