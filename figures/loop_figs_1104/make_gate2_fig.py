"""Gate 2 figure: CUB long-tail K=29, tail / head accuracy, seeds 1-3. Usage: python make_gate2_fig.py <outdir>"""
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
    if x["dataset"] == "cub_lt" and x["tier"] == "final" and x["seed"] in (1, 2, 3):
        g = x.get("val_group_acc_last") or {}
        R[x["method"]].append((x["val_wga_last"], g.get("0", g.get(0)), x["val_acc_last"]))
ITEMS = [("maskedkd", "MaskedKD", "#4b5563"), ("rollout", "rollout", "#2563a8"), ("teacher_topk", "teacher\ntop-K", "#8b5cf6"),
         ("trustfilt", "v0\nregion", "#c2410c"), ("trustmask_v1", "v1\nweight", "#f59e0b"), ("tome", "ToMe", "#9ca3af")]
fig, axs = plt.subplots(1, 2, figsize=(8.2, 3.0), gridspec_kw={"wspace": 0.28})
for ax, idx, ylab, ylim, ttl in [(axs[0], 0, "tail-class acc (%)", (20, 60), "CUB long-tail, K = 29: tail classes"),
                                   (axs[1], 1, "head-class acc (%)", (70, 90), "Head classes (same runs)")]:
    ce, full = np.mean([v[idx] for v in R["ce"]]), np.mean([v[idx] for v in R["full"]])
    ax.axhline(ce, color=MUTED, ls="--", lw=0.8); ax.axhline(full, color=MUTED, ls=":", lw=0.9)
    for i, (m, lab, c) in enumerate(ITEMS):
        x = np.array([v[idx] for v in R[m]], float)
        ax.bar(i, x.mean() - ylim[0], bottom=ylim[0], width=0.62, color=c, alpha=0.22, ec=c, lw=0.8)
        ax.scatter(np.full(len(x), i) + np.linspace(-0.12, 0.12, len(x)), x, s=10, color=c, zorder=3, lw=0)
        ax.text(i, x.max() + 0.02 * (ylim[1] - ylim[0]), f"{x.mean():.1f}", ha="center", va="bottom", fontsize=6.6, color=c, fontweight="bold")
    ax.set_xticks(range(len(ITEMS)), [l for _, l, _ in ITEMS], fontsize=6.0)
    ax.set_ylim(*ylim); ax.set_ylabel(ylab)
    ax.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE {ce:.1f}"); ax.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD {full:.1f}")
    ax.legend(fontsize=5.8, frameon=False, loc="upper left" if idx == 0 else "lower left", handlelength=1.6)
    ax.set_title(ttl, loc="left", fontsize=8.0, fontweight="bold", color=INK, pad=12)
    ax.grid(axis="y", color=RULE, lw=0.4); ax.set_axisbelow(True); ax.tick_params(labelsize=6.6, width=0.6)
axs[0].text(0, 1.015, "classes 100–199 keep 20 % of train · seeds 1–3 · v1 − MaskedKD +6.3 [+1.7, +10.9]", transform=axs[0].transAxes, fontsize=6.0, color=MUTED, va="bottom")
axs[1].text(0, 1.015, "classes 0–99, full train; no method differs", transform=axs[1].transAxes, fontsize=6.0, color=MUTED, va="bottom")
fig.savefig(OUT / "fig_gate2.png", bbox_inches="tight"); fig.savefig(OUT / "fig_gate2.pdf", bbox_inches="tight"); print("ok")
