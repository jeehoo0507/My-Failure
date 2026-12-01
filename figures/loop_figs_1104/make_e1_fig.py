"""Exploration 1 key figure: CUB K curve (left) and K=29 paired differences vs MaskedKD (right)."""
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
    if x["dataset"] == "cub" and x["tier"] == "final" and x["seed"] in (1, 2, 3):
        R[(x["method"], float(x["keep"]))][x["seed"]] = x["val_acc_last"]
def v(m, k): return np.array([R[(m, float(k))][s] for s in (1, 2, 3)])
fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.0), gridspec_kw={"wspace": 0.3, "width_ratios": [1.15, 1]})
ce, full = v("ce", 0).mean(), v("full", 196).mean()
a.axhline(ce, color=MUTED, ls="--", lw=0.8); a.axhline(full, color=MUTED, ls=":", lw=0.9)
ks = [12, 29, 49]
for m, lab, c, mk in [("lateroll", "lateroll (student blocks 6–11)", "#c2410c", "o"), ("rollout", "rollout (student blocks 0–11)", "#2563a8", "s"),
                      ("maskedkd", "MaskedKD (student block 11)", "#4b5563", "D"), ("center", "center (no signal)", "#a3a3a3", "^"),
                      ("random", "random", "#cfcfcf", "v")]:
    a.errorbar(ks, [v(m, k).mean() for k in ks], yerr=[v(m, k).std() for k in ks], color=c, marker=mk, ms=3.6, lw=1.1, capsize=1.5, elinewidth=0.6, label=lab)
a.set_xticks(ks); a.set_xlabel("teacher tokens K (of 196)"); a.set_ylabel("val acc (%)"); a.set_ylim(72, 84)
a.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE (no teacher) {ce:.1f}"); a.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD (196) {full:.1f}")
a.legend(fontsize=5.6, frameon=False, loc="lower right", handlelength=1.4)
a.set_title("CUB-200: attention maps barely differ", loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=12)
a.text(0, 1.015, "final seeds 1–3, mean ± sd · position-only baselines 2–5 points lower", transform=a.transAxes, fontsize=6.0, color=MUTED, va="bottom")
items = [("lateroll", "lateroll", "#c2410c"), ("rollout", "rollout", "#2563a8"), ("tome", "ToMe*", "#8b5cf6"), ("center", "center", "#a3a3a3"), ("random", "random", "#cfcfcf")]
for i, (m, lab, c) in enumerate(items):
    d = v(m, 29) - v("maskedkd", 29); mu, h = d.mean(), 4.303 * d.std(ddof=1) / 3 ** 0.5
    b.errorbar(mu, i, xerr=h, fmt="o", color=c, ms=4, capsize=2.5, lw=1.1)
    b.text(mu, i + 0.3, f"{mu:+.2f}", ha="center", va="bottom", fontsize=6.4, color=c, fontweight="bold")
b.axvline(0, color=MUTED, lw=0.8)
b.set_yticks(range(len(items)), [l for _, l, _ in items], fontsize=6.6); b.invert_yaxis()
b.set_xlabel("paired difference vs MaskedKD @ K = 29 (points)"); b.set_xlim(-8, 3)
b.set_title("K = 29: only lateroll is significant", loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=12)
b.text(0, 1.015, "same-seed difference, t 95 % CI (df 2) · *ToMe sees all 196 tokens, teacher cost 0.8×", transform=b.transAxes, fontsize=6.0, color=MUTED, va="bottom")
for ax in (a, b):
    ax.grid(axis="y" if ax is a else "x", color=RULE, lw=0.4); ax.set_axisbelow(True); ax.tick_params(labelsize=6.6, width=0.6)
fig.savefig(OUT / "fig_e1_key.png", bbox_inches="tight"); fig.savefig(OUT / "fig_e1_key.pdf", bbox_inches="tight"); print("ok")
