"""Key figure per exploration (English). Data: runs.json (harness.report.load_runs). Output: fig_e0..e3 + fig_explorations.
Dots = one seed, bar/marker = seed mean, dashed = CE, dotted = Full KD (196 tokens)."""
import json
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE, OUT = Path(__file__).parent, Path(sys.argv[1])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300})
INK, MUTED, RULE = "#1f2328", "#6a737d", "#d0d7de"
C = {"ours": "#c2410c", "interp": "#2563a8", "mk": "#4b5563", "spatial": "#a3a3a3", "budget": "#7a9e7e", "teacher": "#8b5cf6"}

R = defaultdict(list)
for r in json.loads((HERE / "runs.json").read_text()):
    if r["val_acc_last"] is None:
        continue
    R[(r["dataset"], r["tier"], r["method"], float(r["keep"]))].append((r["seed"], r["val_acc_last"], r["val_wga_last"]))


def vals(ds, tier, m, k, seeds=(1, 2, 3), wga=False):
    return np.array([(w if wga else a) for s, a, w in R[(ds, tier, m, float(k))] if s in seeds], float)


def refs(ax, ds, tier, seeds, wga=False):
    ce, full = vals(ds, tier, "ce", 0, seeds, wga).mean(), vals(ds, tier, "full", 196, seeds, wga).mean()
    ax.axhline(ce, color=MUTED, ls="--", lw=0.8)
    ax.axhline(full, color=MUTED, ls=":", lw=0.9)
    return ce, full


def bars(ax, items, ds, tier, k, seeds, ylim, wga=False, fmt="{:.1f}", rot=28, lfs=6.4):
    for i, (m, lab, c) in enumerate(items):
        v = vals(ds, tier, m, k, seeds, wga)
        if not len(v):
            continue
        ax.bar(i, v.mean() - ylim[0], bottom=ylim[0], width=0.62, color=c, alpha=0.22, ec=c, lw=0.8)
        ax.scatter(np.full(len(v), i) + np.linspace(-0.12, 0.12, len(v)), v, s=9, color=c, zorder=3, lw=0)
        ax.text(i, v.max() + 0.025 * (ylim[1] - ylim[0]), fmt.format(v.mean()), ha="center", va="bottom",
                fontsize=6.3, color=c, fontweight="bold")
    if rot:
        ax.set_xticks(range(len(items)), [lab for _, lab, _ in items], fontsize=lfs, rotation=rot, ha="right", rotation_mode="anchor")
    else:
        ax.set_xticks(range(len(items)), [lab for _, lab, _ in items], fontsize=lfs)
    ax.set_ylim(*ylim)


def title(ax, t, sub):
    ax.set_title(t, loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=13)
    ax.text(0, 1.015, sub, transform=ax.transAxes, fontsize=6.3, color=MUTED, va="bottom")


def legend_refs(ax, ce, full, loc="lower left"):
    ax.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE (no teacher) {ce:.1f}")
    ax.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD (196 tokens) {full:.1f}")
    ax.legend(fontsize=5.8, frameon=False, loc=loc, handlelength=1.6)


def finish(fig, name):
    for ax in fig.axes:
        ax.tick_params(labelsize=6.6, width=0.6)
        if ax.axison:
            ax.grid(axis="y", color=RULE, lw=0.4)
            ax.set_axisbelow(True)
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight")
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight")


F = (1, 2, 3)
S = (0, 4, 5)

# ---------------------------------------------------------------- E0: Waterbirds, K=12, WGA (the finding we set aside)
def e0(ax_w, ax_c):
    items = [("maskedkd", "MaskedKD", C["mk"]), ("random", "random", C["spatial"]), ("center", "center", C["spatial"]),
             ("tome", "ToMe", "#8b5cf6"), ("rollout", "rollout", C["interp"]), ("gradroll", "gradroll", C["interp"]),
             ("suffdisc", "suffdisc", C["ours"])]
    ce, full = refs(ax_w, "waterbirds", "final", F, wga=True)
    bars(ax_w, items, "waterbirds", "final", 12, F, (10, 75), wga=True)
    title(ax_w, "E0  Waterbirds: WGA collapses under MaskedKD", "K = 12 (6 %), final seeds 1–3, worst-group accuracy")
    ax_w.set_ylabel("worst-group acc (%)")
    legend_refs(ax_w, ce, full, "upper left")
    ce, full = refs(ax_c, "waterbirds", "final", F)
    bars(ax_c, items, "waterbirds", "final", 12, F, (80, 93))
    title(ax_c, "E0'  Same runs, clean accuracy", "the average hides the collapse")
    ax_c.set_ylabel("val acc (%)")
    legend_refs(ax_c, ce, full, "upper left")


# ---------------------------------------------------------------- E1: CUB, which tokens, K curve
def e1(ax):
    ce, full = refs(ax, "cub", "final", F)
    ks = [12, 29, 49]
    for m, lab, c, mk in [("lateroll", "lateroll (blocks 6–11)", C["ours"], "o"), ("rollout", "rollout (all blocks)", C["interp"], "s"),
                          ("maskedkd", "MaskedKD (last block)", C["mk"], "D"), ("center", "center", C["spatial"], "^"),
                          ("random", "random", "#cfcfcf", "v")]:
        mu = [vals("cub", "final", m, k).mean() for k in ks]
        sd = [vals("cub", "final", m, k).std() for k in ks]
        ax.errorbar(ks, mu, yerr=sd, color=c, marker=mk, ms=3.6, lw=1.1, capsize=1.5, elinewidth=0.6, label=lab)
    ax.set_xticks(ks)
    ax.set_xlabel("teacher tokens K (of 196)")
    ax.set_ylabel("val acc (%)")
    ax.set_ylim(72, 84)
    ax.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE {ce:.1f}")
    ax.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD {full:.1f}")
    ax.legend(fontsize=5.6, frameon=False, loc="lower right", ncol=2, handlelength=1.3, columnspacing=0.8)
    ax.annotate("+1.17 [0.75, 1.58]\nonly here", xy=(29, vals("cub", "final", "lateroll", 29).mean()), xytext=(34, 79.0),
                fontsize=6, color=C["ours"], arrowprops=dict(arrowstyle="-", color=C["ours"], lw=0.6))
    title(ax, "E1  CUB: which tokens? Maps barely differ", "final seeds 1–3, mean ± sd; no bias → within noise")


# ---------------------------------------------------------------- E2: how many per image
def e2(ax_a, ax_b):
    ce, full = refs(ax_a, "cub", "screen", S)
    ks = [12, 29, 49, 98]
    for m, lab, c, mk in [("rand_dyn", "random all-or-nothing", C["budget"], "o"), ("maskedkd", "MaskedKD, fixed K", C["mk"], "D")]:
        ax_a.plot(ks, [vals("cub", "screen", m, k, S).mean() for k in ks], color=c, marker=mk, ms=3.6, lw=1.1, label=lab)
    for m, lab, c, mk, kk in [("dynkd", "student entropy", "#b45309", "^", [12, 29]), ("align_dyn", "teacher–student agreement", "#7c3aed", "s", [12]),
                              ("kdhist_dyn", "KD-loss history", "#0e7490", "v", [12])]:
        ax_a.plot(kk, [vals("cub", "screen", m, k, S).mean() for k in kk], color=c, marker=mk, ms=3.8, lw=0.9, label=lab)
    ax_a.set_xscale("log"); ax_a.set_xticks(ks, [str(k) for k in ks]); ax_a.minorticks_off()
    ax_a.set_xlabel("mean teacher tokens K"); ax_a.set_ylabel("val acc (%)"); ax_a.set_ylim(73, 84)
    ax_a.plot([], [], color=MUTED, ls="--", lw=0.8, label=f"CE {ce:.1f}")
    ax_a.plot([], [], color=MUTED, ls=":", lw=0.9, label=f"Full KD {full:.1f}")
    ax_a.legend(fontsize=5.5, frameon=False, loc="lower right", handlelength=1.3)
    title(ax_a, "E2  How many per image? No signal beats random", "all-or-nothing allocation, CUB screen seeds 0·4·5")
    ce, full = refs(ax_b, "cub", "final", F)
    bars(ax_b, [("maskedkd", "MaskedKD\nfixed K", C["mk"]), ("trustmask_v1", "v1\nfixed K", C["ours"]),
                ("trustmask_v2", "v2: teacher-\nmap thirds", C["budget"]),
                ("trustmask_v2r", "v2r: random\nthirds", C["spatial"]), ("rand_alloc", "random\ncounts", "#cfcfcf")],
         "cub", "final", 29, F, (77, 85.5), rot=0, lfs=5.6)
    title(ax_b, "E2'  Graded counts ≈ random counts", "2/3·1·4/3 K (Notion rule), CUB final seeds 1–3, mean K = 29")
    ax_b.set_ylabel("val acc (%)")
    legend_refs(ax_b, ce, full, "upper right")


# ---------------------------------------------------------------- E3: how much to trust (TrustMask versions)
def e3(ax_air, ax_cub):
    items = [("maskedkd", "MaskedKD\n(student)", C["mk"]), ("rollout", "rollout\n(student)", C["interp"]),
             ("teacher_topk", "teacher\ntop-K", C["teacher"]), ("trustfilt", "v0: teacher\nfilter", "#a78bfa"),
             ("trustmask_v1", "v1: trust\nweight", C["ours"])]
    ce, full = refs(ax_air, "aircraft", "final", F)
    bars(ax_air, items, "aircraft", "final", 29, F, (62, 70.5), rot=0, lfs=5.6)
    title(ax_air, "E3  Aircraft: trust weight > teacher picks", "K = 29, final seeds 1–3; CI includes 0")
    ax_air.set_ylabel("val acc (%)")
    legend_refs(ax_air, ce, full, "upper left")
    ce, full = refs(ax_cub, "cub", "final", F)
    bars(ax_cub, items, "cub", "final", 29, F, (77, 85.5), rot=0, lfs=5.6)
    title(ax_cub, "E3'  CUB: same ordering", "K = 29, final seeds 1–3; teacher top-K not run on CUB")
    ax_cub.set_ylabel("val acc (%)")
    legend_refs(ax_cub, ce, full, "upper left")


fig, ax = plt.subplots(1, 2, figsize=(7.4, 2.9), gridspec_kw={"wspace": 0.3}); e0(*ax); finish(fig, "fig_e0_waterbirds")
fig, ax = plt.subplots(1, 1, figsize=(3.9, 2.9)); e1(ax); finish(fig, "fig_e1_cub_tokens")
fig, ax = plt.subplots(1, 2, figsize=(7.4, 2.9), gridspec_kw={"wspace": 0.3}); e2(*ax); finish(fig, "fig_e2_budget")
fig, ax = plt.subplots(1, 2, figsize=(7.4, 2.9), gridspec_kw={"wspace": 0.3}); e3(*ax); finish(fig, "fig_e3_trustmask")

fig = plt.figure(figsize=(7.6, 10.4))
gs = fig.add_gridspec(4, 2, hspace=0.75, wspace=0.32)
e0(fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]))
e1(fig.add_subplot(gs[1, 0]))
a = fig.add_subplot(gs[1, 1]); a.axis("off")
a.text(0, 0.95, "Reading the panels", fontsize=8, fontweight="bold", va="top")
a.text(0, 0.80, "dot = one seed, bar = seed mean\ndashed = CE (no teacher), dotted = Full KD (196 tokens)\n"
                "K = patch tokens the teacher sees (of 196)\n\nE0: only place with a large effect — and only in WGA\n"
                "E1–E3: no bias → every rule within ±1 of MaskedKD\nE3: the one consistent ordering:\n"
                "   teacher picks < student picks < student picks + teacher trust", fontsize=6.6, va="top", linespacing=1.45)
e2(fig.add_subplot(gs[2, 0]), fig.add_subplot(gs[2, 1]))
e3(fig.add_subplot(gs[3, 0]), fig.add_subplot(gs[3, 1]))
finish(fig, "fig_explorations")
print("ok")
