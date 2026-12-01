"""단계별 핵심 방법 5개 비교 그림 (논문용, 한국어). 데이터: runs.json (harness.report.load_runs, 현재 epoch·lr 기준).

fig_phases.{png,pdf}: (a) Waterbirds  (b) CUB 토큰 선택  (c) 이미지별 예산  (d) Aircraft 이전  (e) TrustMask 기본형
점 = seed 하나, 막대/마름모 = seed 평균, 파선 = CE(teacher 없음), 점선 = Full KD(토큰 196개).
"""
import json
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
plt.rcParams.update({
    "font.family": "Apple SD Gothic Neo", "font.size": 7.5, "axes.linewidth": 0.6, "axes.unicode_minus": False,
    "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300,
})
INK, MUTED, RULE = "#1f2328", "#6a737d", "#d0d7de"
COL = {"ours": "#c2410c", "interp": "#2563a8", "maskedkd": "#4b5563", "spatial": "#a3a3a3", "budget": "#7a9e7e"}

runs = json.loads((HERE / "runs.json").read_text())
R = defaultdict(list)
for r in runs:
    R[(r["dataset"], r["tier"], r["method"], float(r["keep"]))].append((r["seed"], r["val_acc_last"]))


def vals(ds, tier, m, k, seeds=None):
    v = [a for s, a in R[(ds, tier, m, float(k))] if seeds is None or s in seeds]
    return np.array(v, float)


def ref_lines(ax, ds, tier, seeds):
    ce, full = vals(ds, tier, "ce", 0, seeds).mean(), vals(ds, tier, "full", 196, seeds).mean()
    ax.axhline(ce, color=MUTED, ls="--", lw=0.8)
    ax.axhline(full, color=MUTED, ls=":", lw=0.9)
    return ce, full


def dots(ax, items, ds, tier, k, seeds, ylim):
    """items: [(method, label, color)] → 막대(평균) + seed 점."""
    for i, (m, lab, c) in enumerate(items):
        v = vals(ds, tier, m, k, seeds)
        ax.bar(i, v.mean() - ylim[0], bottom=ylim[0], width=0.62, color=c, alpha=0.22, ec=c, lw=0.8)
        ax.scatter(np.full(len(v), i) + np.linspace(-0.12, 0.12, len(v)), v, s=9, color=c, zorder=3, lw=0)
        ax.text(i, v.max() + 0.03 * (ylim[1] - ylim[0]), f"{v.mean():.1f}", ha="center", va="bottom",
                fontsize=6.3, color=c, fontweight="bold")
    ax.set_xticks(range(len(items)), [lab for _, lab, _ in items], fontsize=6.4, rotation=30, ha="right",
                  rotation_mode="anchor")
    ax.set_ylim(*ylim)


def title(ax, t, sub):
    ax.set_title(t, loc="left", fontsize=8.2, fontweight="bold", color=INK, pad=13)
    ax.text(0, 1.015, sub, transform=ax.transAxes, fontsize=6.4, color=MUTED, va="bottom")


fig, axs = plt.subplots(2, 3, figsize=(7.4, 5.8), gridspec_kw={"hspace": 0.78, "wspace": 0.34})
F = (1, 2, 3)

# (a) Waterbirds, final, K=12
ax = axs[0, 0]
ce, full = ref_lines(ax, "waterbirds", "final", F)
dots(ax, [("suffdisc", "suffdisc", COL["ours"]), ("rollout", "rollout", COL["interp"]),
          ("gradroll", "gradroll", COL["interp"]), ("maskedkd", "MaskedKD", COL["maskedkd"]),
          ("random", "random", COL["spatial"])], "waterbirds", "final", 12, F, (82, 92))
title(ax, "a  Waterbirds · 토큰 선택", "K = 12 (6%), final seed 1–3")
ax.set_ylabel("val 정확도 (%)")

# (b) CUB, final, K curve
ax = axs[0, 1]
ce, full = ref_lines(ax, "cub", "final", F)
for m, lab, c, mk in [("lateroll", "lateroll", COL["ours"], "o"), ("rollout", "rollout", COL["interp"], "s"),
                      ("maskedkd", "MaskedKD", COL["maskedkd"], "D"), ("center", "center", COL["spatial"], "^"),
                      ("random", "random", "#cfcfcf", "v")]:
    ks = [12, 29, 49]
    mu = [vals("cub", "final", m, k, F).mean() for k in ks]
    sd = [vals("cub", "final", m, k, F).std() for k in ks]
    ax.errorbar(ks, mu, yerr=sd, color=c, marker=mk, ms=3.6, lw=1.1, capsize=1.5, elinewidth=0.6, label=lab)
ax.set_xticks([12, 29, 49])
ax.set_xlabel("teacher 토큰 수 K")
ax.legend(fontsize=5.6, frameon=False, loc="lower right", ncol=3, handlelength=1.2, columnspacing=0.6, bbox_to_anchor=(1.03, -0.01))
ax.set_ylim(71.5, 83.5)
title(ax, "b  CUB-200 · 토큰 선택", "final seed 1–3, 평균 ± 표준편차")

# (c) per-image budget, CUB screen
ax = axs[0, 2]
S = (0, 4, 5)
ce, full = ref_lines(ax, "cub", "screen", S)
ks = [12, 29, 49, 98]
for m, lab, c, mk in [("rand_dyn", "rand_dyn (몰아주기)", COL["budget"], "o"),
                      ("maskedkd", "MaskedKD (고정 K)", COL["maskedkd"], "D")]:
    mu = [vals("cub", "screen", m, k, S).mean() for k in ks]
    ax.plot(ks, mu, color=c, marker=mk, ms=3.6, lw=1.1, label=lab)
for m, lab, c, mk, k in [("dynkd", "dynkd", "#b45309", "^", 12),
                         ("align_dyn", "align_dyn", "#7c3aed", "s", 12),
                         ("kdhist_dyn", "kdhist_dyn", "#0e7490", "v", 12)]:
    mu = [vals("cub", "screen", m, kk, S).mean() for kk in ([12, 29] if m == "dynkd" else [12])]
    ax.plot([12, 29][:len(mu)], mu, color=c, marker=mk, ms=3.8, lw=0.9, ls="-", label=lab)
ax.set_xscale("log")
ax.set_xticks(ks, [str(k) for k in ks])
ax.minorticks_off()
ax.set_xlabel("평균 teacher 토큰 수 K")
ax.set_ylim(73.5, 83.5)
ax.legend(fontsize=5.6, frameon=False, loc="lower right", handlelength=1.3, bbox_to_anchor=(1.02, 0.0))
title(ax, "c  CUB-200 · 이미지별 teacher 예산", "screen seed 0·4·5")

# (d) Aircraft, final, K=29
ax = axs[1, 0]
ce, full = ref_lines(ax, "aircraft", "final", F)
dots(ax, [("lateroll", "lateroll", COL["ours"]), ("rollout", "rollout", COL["interp"]),
          ("tome", "ToMe*", "#8b5cf6"), ("maskedkd", "MaskedKD", COL["maskedkd"]),
          ("random", "random", COL["spatial"])], "aircraft", "final", 29, F, (60, 70))
title(ax, "d  FGVC-Aircraft · 이전 검증", "K = 29 (15%), final seed 1–3  (*연산량 1.16배)")
ax.set_ylabel("val 정확도 (%)")

# (e) TrustMask base on CUB screen, K=29
ax = axs[1, 1]
ce, full = ref_lines(ax, "cub", "screen", S)
dots(ax, [("trustfilt", "TrustMask v0", COL["ours"]), ("lateroll", "lateroll", "#f59e0b"),
          ("rollout", "rollout", COL["interp"]), ("maskedkd", "MaskedKD", COL["maskedkd"]),
          ("teacher_topk", "teacher top-K", "#8b5cf6")], "cub", "screen", 29, S, (78, 83.5))
title(ax, "e  TrustMask 기본형 (CUB)", "K = 29, screen seed 0·4·5 · Aircraft 진행 중")

# (f) legend + 읽는 법
ax = axs[1, 2]
ax.axis("off")
ax.plot([0.02, 0.14], [0.93, 0.93], color=MUTED, ls="--", lw=0.8, transform=ax.transAxes)
ax.text(0.17, 0.93, "CE (teacher 없음)", va="center", fontsize=6.8, transform=ax.transAxes)
ax.plot([0.02, 0.14], [0.84, 0.84], color=MUTED, ls=":", lw=0.9, transform=ax.transAxes)
ax.text(0.17, 0.84, "Full KD (토큰 196개 전부)", va="center", fontsize=6.8, transform=ax.transAxes)
for y, c, t in [(0.73, COL["ours"], "우리 방법 (단계별 새 선택기)"), (0.65, COL["interp"], "해석 기반 기준선 (rollout 계열)"),
                (0.57, COL["maskedkd"], "MaskedKD (ECCV 2024)"), (0.49, COL["spatial"], "위치 기반 (random · center)"),
                (0.41, COL["budget"], "이미지별 예산 (몰아주기)")]:
    ax.scatter([0.08], [y], s=26, color=c, transform=ax.transAxes)
    ax.text(0.17, y, t, va="center", fontsize=6.8, transform=ax.transAxes)
ax.text(0.02, 0.29, "점 = seed 하나, 막대 = seed 평균", fontsize=6.5, color=MUTED, transform=ax.transAxes)
ax.text(0.02, 0.17, "K = teacher에게 보여 준 패치 토큰 수\n(전체 196개)", fontsize=6.5, color=MUTED,
        transform=ax.transAxes, va="top", linespacing=1.3)

for ax in axs.flat:
    ax.tick_params(labelsize=6.6, width=0.6)
    if ax.axison:
        ax.grid(axis="y", color=RULE, lw=0.4)
        ax.set_axisbelow(True)
fig.savefig(HERE / "fig_phases.png", bbox_inches="tight")
fig.savefig(HERE / "fig_phases.pdf", bbox_inches="tight")
