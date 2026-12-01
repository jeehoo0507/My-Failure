"""Exploration 3 result graph: paired difference vs MaskedKD with 95% CI, Aircraft and CUB (K=29, seeds 1-3)."""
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
ITEMS = [("full", 196, "Full KD (196 tokens, 3.3× cost)", MUTED), ("ce", 0, "CE (no teacher)", MUTED),
         ("trustmask_v1", 29, "v1: student picks, teacher map weights", "#c2410c"),
         ("trustmask_v2", 29, "v2: v1 + graded counts", "#7a9e7e"),
         ("trustfilt", 29, "v0: teacher map allows, student picks", "#a78bfa"),
         ("teacher_topk", 29, "teacher map picks", "#8b5cf6"),
         ("rollout", 29, "rollout (student picks, all blocks)", "#2563a8")]
fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.0), gridspec_kw={"wspace": 0.12}, sharey=True)
for ax, d, ttl in [(axs[0], "aircraft", "FGVC-Aircraft"), (axs[1], "cub", "CUB-200")]:
    base = v(d, "maskedkd", 29)
    for i, (m, k, lab, c) in enumerate(ITEMS):
        a = v(d, m, k)
        if len(a) < 3:
            ax.text(0.1, i, "not run", va="center", fontsize=6, color=MUTED); continue
        x = a - base; mu, h = x.mean(), 4.303 * x.std(ddof=1) / 3 ** 0.5
        ax.errorbar(mu, i, xerr=h, fmt="o", color=c, ms=4.2, capsize=2.5, lw=1.2)
        ax.text(mu, i - 0.32, f"{mu:+.2f}", ha="center", va="bottom", fontsize=6.4, color=c, fontweight="bold")
    ax.axvline(0, color=INK, lw=0.9)
    ax.set_yticks(range(len(ITEMS)), [l for _, _, l, _ in ITEMS], fontsize=6.6)
    ax.set_ylim(len(ITEMS) - 0.5, -0.7); ax.set_xlim(-5, 7)
    ax.set_xlabel("difference vs MaskedKD @ K = 29 (accuracy points)")
    ax.set_title(ttl, loc="left", fontsize=8.4, fontweight="bold", color=INK, pad=12)
    ax.grid(axis="x", color=RULE, lw=0.4); ax.set_axisbelow(True); ax.tick_params(labelsize=6.6, width=0.6)
axs[0].text(0, 1.015, "same-seed paired difference, t 95 % CI (df 2), final seeds 1–3 · MaskedKD 65.3", transform=axs[0].transAxes, fontsize=6.0, color=MUTED, va="bottom")
axs[1].text(0, 1.015, "MaskedKD 80.2 · every interval crosses 0, Full KD included", transform=axs[1].transAxes, fontsize=6.0, color=MUTED, va="bottom")
fig.savefig(OUT / "fig_e3_forest.png", bbox_inches="tight"); fig.savefig(OUT / "fig_e3_forest.pdf", bbox_inches="tight"); print("ok")
