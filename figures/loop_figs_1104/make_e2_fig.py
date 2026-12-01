"""Exploration 2 key figure: per-image teacher budget. Left: all-or-nothing allocation curves (CUB screen seeds 0/4/5).
Right: graded counts (Notion rule) vs random counts vs fixed K, paired differences vs fixed K (CUB final seeds 1-3)."""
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
S, F = (0, 4, 5), (1, 2, 3)
fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.0), gridspec_kw={"wspace": 0.42, "width_ratios": [1.2, 1]})
ce, full = v("screen", "ce", 0, S).mean(), v("screen", "full", 196, S).mean()
a.axhline(ce, color=MUTED, ls="--", lw=0.8); a.axhline(full, color=MUTED, ls=":", lw=0.9)
ks = [12, 29, 49, 98]
a.plot(ks, [v("screen", "maskedkd", k, S).mean() for k in ks], color="#4b5563", marker="D", ms=3.6, lw=1.1, label="fixed K for every image (MaskedKD)")
a.plot(ks, [v("screen", "rand_dyn", k, S).mean() for k in ks], color="#7a9e7e", marker="o", ms=3.6, lw=1.1, label="all-or-nothing, random images")
for m, lab, c, mk, kk in [("dynkd", "all-or-nothing by student entropy", "#b45309", "^", [12, 29]),
                          ("align_dyn", "by teacher–student disagreement", "#7c3aed", "s", [12]),
                          ("kdhist_dyn", "by KD-loss history", "#0e7490", "v", [12])]:
    a.plot(kk, [v("screen", m, k, S).mean() for k in kk], color=c, marker=mk, ms=4, lw=0.9, label=lab)
a.set_xscale("log"); a.set_xticks(ks, [str(k) for k in ks]); a.minorticks_off()
a.set_xlabel("mean teacher tokens per image K"); a.set_ylabel("val acc (%)"); a.set_ylim(73, 84)
a.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE {ce:.1f}"); a.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD {full:.1f}")
a.legend(fontsize=5.5, frameon=False, loc="lower right", handlelength=1.4)
a.set_title("All-or-nothing budgets: no signal beats random", loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=12)
a.text(0, 1.015, "CUB screen seeds 0·4·5 · some images get all 196 tokens, the rest none", transform=a.transAxes, fontsize=6.0, color=MUTED, va="bottom")
items = [("trustmask_v2", "v2: thirds by\nteacher-map\nconcentration", "#7a9e7e"), ("trustmask_v2r", "v2r: thirds\nat random", "#a3a3a3"),
         ("rand_alloc", "random\ncounts", "#cfcfcf")]
base = v("final", "trustmask_v1", 29, F)   # v2 = v1 + graded counts, so v1 is the fixed-K reference for v2/v2r
for i, (m, lab, c) in enumerate(items):
    ref = base if m != "rand_alloc" else v("final", "maskedkd", 29, F)
    d = v("final", m, 29, F) - ref; mu, h = d.mean(), 4.303 * d.std(ddof=1) / 3 ** 0.5
    b.errorbar(mu, i, xerr=h, fmt="o", color=c, ms=4, capsize=2.5, lw=1.1)
    b.text(mu + h + 0.15, i, f"{mu:+.2f}", ha="left", va="center", fontsize=6.4, color=c, fontweight="bold")
b.axvline(0, color=MUTED, lw=0.8)
b.set_yticks(range(len(items)), [l for _, l, _ in items], fontsize=6.2)
b.set_xlabel("paired difference vs fixed K = 29 (points)"); b.set_xlim(-5, 6.5); b.set_ylim(len(items) - 0.5, -0.5)
b.set_title("Graded counts ≈ random counts", loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=12)
b.text(0, 1.015, "CUB final seeds 1–3, mean K = 29 · v2/v2r vs v1 (fixed K), random counts vs MaskedKD", transform=b.transAxes, fontsize=6.0, color=MUTED, va="bottom")
for ax in (a, b):
    ax.grid(axis="y" if ax is a else "x", color=RULE, lw=0.4); ax.set_axisbelow(True); ax.tick_params(labelsize=6.6, width=0.6)
fig.savefig(OUT / "fig_e2_key.png", bbox_inches="tight"); fig.savefig(OUT / "fig_e2_key.pdf", bbox_inches="tight"); print("ok")
