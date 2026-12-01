"""Exploration 3, intuitive version: where the cached teacher map is used (Aircraft / CUB, K=29, seeds 1-3)."""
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
    if x["tier"] == "final" and x["seed"] in (1, 2, 3):
        R[(x["dataset"], x["method"], float(x["keep"]))][x["seed"]] = x["val_acc_last"]
def v(d, m, k): return np.array([R[(d, m, float(k))][s] for s in (1, 2, 3) if s in R[(d, m, float(k))]])
ITEMS = [("maskedkd", "MaskedKD\nstudent\npicks", "#4b5563"), ("rollout", "rollout\nstudent\npicks", "#2563a8"),
         ("teacher_topk", "teacher map\nPICKS", "#8b5cf6"), ("trustfilt", "v0: teacher\nmap ALLOWS,\nstudent picks", "#a78bfa"),
         ("trustmask_v1", "v1: student\npicks, teacher\nmap WEIGHTS", "#c2410c")]
fig, axs = plt.subplots(1, 2, figsize=(9.0, 3.1), gridspec_kw={"wspace": 0.28})
for ax, d, ylim, ttl in [(axs[0], "aircraft", (62, 70.5), "FGVC-Aircraft, K = 29"), (axs[1], "cub", (77, 84.5), "CUB-200, K = 29")]:
    ce, full = v(d, "ce", 0).mean(), v(d, "full", 196).mean()
    ax.axhline(ce, color=MUTED, ls="--", lw=0.8); ax.axhline(full, color=MUTED, ls=":", lw=0.9)
    for i, (m, lab, c) in enumerate(ITEMS):
        x = v(d, m, 29)
        if not len(x): ax.text(i, ylim[0] + 0.3, "not run", ha="center", fontsize=6, color=MUTED); continue
        ax.bar(i, x.mean() - ylim[0], bottom=ylim[0], width=0.62, color=c, alpha=0.22, ec=c, lw=0.8)
        ax.scatter(np.full(len(x), i) + np.linspace(-0.12, 0.12, len(x)), x, s=10, color=c, zorder=3, lw=0)
        ax.text(i, x.max() + 0.02 * (ylim[1] - ylim[0]), f"{x.mean():.1f}", ha="center", va="bottom", fontsize=6.8, color=c, fontweight="bold")
    ax.set_xticks(range(len(ITEMS)), [l for _, l, _ in ITEMS], fontsize=6.2, linespacing=1.3)
    ax.set_ylim(*ylim); ax.set_ylabel("val acc (%)")
    ax.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE (no teacher) {ce:.1f}"); ax.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD (196) {full:.1f}")
    ax.legend(fontsize=5.8, frameon=False, loc="upper left", handlelength=1.6)
    ax.set_title(ttl, loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=12)
    ax.grid(axis="y", color=RULE, lw=0.4); ax.set_axisbelow(True); ax.tick_params(labelsize=6.6, width=0.6)
axs[0].text(0, 1.015, "final seeds 1–3 · v1 − MaskedKD +1.76 [−2.50, +6.03]", transform=axs[0].transAxes, fontsize=6.0, color=MUTED, va="bottom")
axs[1].text(0, 1.015, "final seeds 1–3 · v1 − MaskedKD +1.06 [−1.03, +3.14] · same ordering, nothing significant", transform=axs[1].transAxes, fontsize=6.0, color=MUTED, va="bottom")
fig.savefig(OUT / "fig_e3_simple.png", bbox_inches="tight"); fig.savefig(OUT / "fig_e3_simple.pdf", bbox_inches="tight"); print("ok")
