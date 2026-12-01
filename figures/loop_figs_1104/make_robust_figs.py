"""Robustness section: one main figure per experiment. R1 gate 3 (loop), R2 gate 1 (who picks), R3 v0 decomposition
(cost vs WGA, seeds 4-6), R4 gate 2 (long-tail). Usage: python make_robust_figs.py <outdir>"""
import json, sys
from collections import defaultdict
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
HERE, OUT = Path(__file__).parent, Path(sys.argv[1])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.linewidth": 0.6, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.dpi": 300})
INK, MUTED, RULE = "#1f2328", "#6a737d", "#d0d7de"
R = defaultdict(dict); FL = defaultdict(dict); KP = defaultdict(dict)
for x in sorted(json.loads((HERE / "runs.json").read_text()), key=lambda x: x["tier"] == "final"):
    if x["tier"] in ("final", "screen") and x["val_wga_last"] is not None:
        key = (x["dataset"], x["method"], float(x["keep"]))
        R[key][x["seed"]] = x["val_wga_last"]
        if x["flops"]: FL[key][x["seed"]] = x["flops"]["total_gflops_per_img"]
        if x.get("mean_kept") is not None: KP[key][x["seed"]] = x["mean_kept"]
def v(d, m, k, seeds): return np.array([R[(d, m, float(k))][s] for s in seeds if s in R[(d, m, float(k))]])
def ci(a, b): x = a - b; return x.mean(), 4.303 * x.std(ddof=1) / 3 ** 0.5
def finish(fig, ax_list, name):
    for ax in ax_list:
        ax.grid(axis="y", color=RULE, lw=0.4); ax.set_axisbelow(True); ax.tick_params(labelsize=6.6, width=0.6)
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight"); fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight")
S13 = (1, 2, 3); S46 = (4, 5, 6)

# ---------------- R1: gate 3, paired per seed
fig, ax = plt.subplots(figsize=(4.2, 3.0))
on, fr = v("waterbirds", "maskedkd", 29, S13), v("waterbirds", "maskedkd_frozen", 29, S13)
ce, full = v("waterbirds", "ce", 0, S13).mean(), v("waterbirds", "full", 196, S13).mean()
ax.axhline(ce, color=MUTED, ls="--", lw=0.8); ax.axhline(full, color=MUTED, ls=":", lw=0.9)
for i in range(3):
    ax.plot([0, 1], [on[i], fr[i]], color="#9ca3af", lw=0.9, zorder=2)
ax.scatter([0] * 3, on, s=28, color="#4b5563", zorder=3, label="online: attention of the student being trained")
ax.scatter([1] * 3, fr, s=28, color="#2563a8", zorder=3, label="frozen: attention of the step-0 student")
ax.text(0, on.mean() - 4, f"{on.mean():.1f}", ha="center", fontsize=7.5, fontweight="bold", color="#4b5563")
ax.text(1.12, fr.mean(), f"{fr.mean():.1f}", ha="left", va="center", fontsize=7.5, fontweight="bold", color="#2563a8")
mu, h = ci(on, fr)
ax.annotate("", xy=(0.5, fr.mean()), xytext=(0.5, on.mean()), arrowprops=dict(arrowstyle="-|>", color="#c2410c", lw=1.2))
ax.text(0.55, (on.mean() + fr.mean()) / 2, f"online − frozen\n{mu:+.1f} [{mu-h:+.1f}, {mu+h:+.1f}]", fontsize=6.8, color="#c2410c", va="center")
ax.set_xticks([0, 1], ["MaskedKD\nonline", "MaskedKD\nfrozen (step-0)"], fontsize=7); ax.set_xlim(-0.5, 1.6)
ax.set_ylim(30, 82); ax.set_ylabel("worst-group acc (%)")
ax.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE {ce:.1f}"); ax.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD {full:.1f}")
ax.legend(fontsize=5.6, frameon=False, loc="upper left", handlelength=1.6)
ax.set_title("R1  Same rule, same K — whose attention?", loc="left", fontsize=8.4, fontweight="bold", color=INK, pad=12)
ax.text(0, 1.015, "Waterbirds K = 29, final seeds 1–3 (lines join the same seed)", transform=ax.transAxes, fontsize=6.0, color=MUTED, va="bottom")
finish(fig, [ax], "fig_r1_loop")

# ---------------- R2: gate 1 bars K=29
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ITEMS = [("maskedkd", "MaskedKD\n(block 11)", "#4b5563"), ("rollout", "rollout\n(blocks 0–11)", "#2563a8"),
         ("trustmask_v1", "v1\nstudent picks +\nteacher weight", "#f59e0b"), ("teacher_topk", "teacher\ntop-K", "#8b5cf6"),
         ("tome", "ToMe\n(merge)", "#9ca3af"), ("trustfilt", "v0\nteacher region ∩\nstudent picks", "#c2410c")]
ylim = (30, 80)
ax.axhline(ce, color=MUTED, ls="--", lw=0.8); ax.axhline(full, color=MUTED, ls=":", lw=0.9)
for i, (m, lab, c) in enumerate(ITEMS):
    x = v("waterbirds", m, 29, S13)
    ax.bar(i, x.mean() - ylim[0], bottom=ylim[0], width=0.62, color=c, alpha=0.22, ec=c, lw=0.8)
    ax.scatter(np.full(len(x), i) + np.linspace(-0.12, 0.12, len(x)), x, s=10, color=c, zorder=3, lw=0)
    ax.text(i, x.max() + 1.2, f"{x.mean():.1f}", ha="center", va="bottom", fontsize=6.8, color=c, fontweight="bold")
ax.set_xticks(range(len(ITEMS)), [l for _, l, _ in ITEMS], fontsize=6.2, linespacing=1.3)
ax.set_ylim(*ylim); ax.set_ylabel("worst-group acc (%)")
ax.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE (no teacher) {ce:.1f}"); ax.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD (196 tokens) {full:.1f}")
ax.legend(fontsize=5.8, frameon=False, loc="upper left", handlelength=1.6)
ax.set_title("R2  Who picks the teacher's tokens?", loc="left", fontsize=8.4, fontweight="bold", color=INK, pad=12)
ax.text(0, 1.015, "Waterbirds K = 29, final seeds 1–3 · v0 − teacher top-K +8.3 [+5.0, +11.5] · v0 − Full KD +5.3 [+3.4, +7.1]", transform=ax.transAxes, fontsize=6.0, color=MUTED, va="bottom")
finish(fig, [ax], "fig_r2_whopicks")

# ---------------- R3: decomposition, cost vs WGA (seeds 4-6)
fig, ax = plt.subplots(figsize=(5.2, 3.2))
pts = [("trustfilt", 29, "v0 @29: region ∩ lateroll (29 tokens)", "#c2410c", "o", (0.25, 0.9)),
       ("trustfilt", 20, "v0 @20 (20 tokens)", "#c2410c", "s", (-0.25, 0.9)),
       ("trustfilt_attn", 29, "region ∩ last-block attention", "#a78bfa", "o", (0.25, -1.3)),
       ("trustfilt_pure", 29, "plain intersection\n(~11 tokens)", "#7a9e7e", "D", (0.25, -3.4)),
       ("teacher_topk", 29, "teacher top-K", "#8b5cf6", "^", (0.25, -1.1))]
for m, k, lab, c, mk, (dx, dy) in pts:
    w = v("waterbirds", m, k, S46); f = np.mean([FL[("waterbirds", m, float(k))][s] for s in S46 if s in FL[("waterbirds", m, float(k))]])
    ax.errorbar(f, w.mean(), yerr=4.303 * w.std(ddof=1) / 3 ** 0.5, fmt=mk, color=c, ms=5, capsize=2, lw=1)
    ax.text(f + dx, w.mean() + dy, lab, fontsize=6.2, color=c, va="bottom", ha="left" if dx > 0 else "right")
fw = v("waterbirds", "full", 196, S46).mean()
ax.text(15.9, 74.3, f"Full KD (196 tokens): WGA {fw:.1f} at 42.8 GFLOPs — off the chart", fontsize=6.0, color=MUTED, ha="right")
ax.axhline(v("waterbirds", "ce", 0, S46).mean(), color=MUTED, ls="--", lw=0.8)
ax.text(15.9, v("waterbirds", "ce", 0, S46).mean() + 0.3, f"CE {v('waterbirds', 'ce', 0, S46).mean():.1f}", fontsize=6, color=MUTED, ha="right")
mk29 = np.mean([FL[("waterbirds", "maskedkd", 29.0)][s] for s in S13])
ax.axvline(mk29, color="#4b5563", ls=":", lw=0.9); ax.text(mk29 + 0.1, 56.0, f"MaskedKD @29 cost {mk29:.1f}", fontsize=6, color="#4b5563", rotation=90, va="bottom")
ax.set_xlim(9, 16); ax.set_ylim(55, 76)
ax.set_xlabel("train-step cost, GFLOPs / image (teacher + student + selector)"); ax.set_ylabel("worst-group acc (%)")
ax.set_title("R3  What inside v0 matters, and at what cost", loc="left", fontsize=8.4, fontweight="bold", color=INK, pad=12)
ax.text(0, 1.015, "Waterbirds K = 29, new seeds 4–6, mean ± 95 % CI", transform=ax.transAxes, fontsize=6.0, color=MUTED, va="bottom")
ax.grid(axis="x", color=RULE, lw=0.4)
finish(fig, [ax], "fig_r3_decomp")
print("ok")
