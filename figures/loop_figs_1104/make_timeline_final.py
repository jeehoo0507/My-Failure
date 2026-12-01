"""최종 실험 과정 그림 (한국어): 탐구 0~3 + 강건성 전환. 데이터: 저장소 queue/done + runs/*/metrics.json.
Usage: python make_timeline_final.py <repo> <outdir>
"""
import datetime as dt
import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

REPO, OUT = Path(sys.argv[1]), Path(sys.argv[2])
plt.rcParams.update({"font.family": "Apple SD Gothic Neo", "font.size": 8, "axes.linewidth": 0.6, "axes.unicode_minus": False,
                     "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300})
INK, MUTED, RULE, C_HUMAN = "#1f2328", "#6a737d", "#d0d7de", "#8a5a00"
DS = {"waterbirds": "#9db4c0", "cub": "#3d6e8f", "aircraft": "#c97b2a", "caltech256": "#7a9e7e", "cub_lt": "#2b4a5f"}
KST = dt.timedelta(hours=9)


def T(m, d, h, mi=0):
    return dt.datetime(2026, m, d, h, mi)


def utc(s):
    return dt.datetime.strptime(s, "%Y-%m-%d %H:%M:%S") + KST


# ---- jobs: done queue + train time -------------------------------------------------------------------------
jobs = []
for p in sorted((REPO / "queue" / "done").glob("*.json")):
    j = json.loads(p.read_text())
    if "finished" not in j:
        continue
    end = utc(j["finished"])
    m = REPO / "runs" / j["id"] / "metrics.json"
    if j["kind"] == "train" and m.exists():
        tt = json.loads(m.read_text()).get("train_time_s")
        start = end - dt.timedelta(seconds=float(tt)) if tt else utc(j["submitted"])
    else:
        start = max(utc(j["submitted"]), end - dt.timedelta(minutes=20))
    jobs.append({"start": start, "end": end, "dataset": j.get("dataset", "waterbirds"), "kind": j["kind"]})

PHASES = [  # (시작, 끝, 라벨, 결과) KST
    (T(10, 30, 21), T(10, 31, 19, 46), "탐구 0\nWaterbirds\n어떤 토큰?",
     "MaskedKD@12 WGA 22\n< random 37 < rollout 51\n(CE 68). 그때는 지나침"),
    (T(10, 31, 19, 46), T(11, 1, 19, 16), "탐구 1\nCUB\n어떤 토큰?",
     "lateroll@29 > MaskedKD\n+1.17 [0.75, 1.58]\nK=29에서만"),
    (T(11, 1, 19, 16), T(11, 2, 12, 35), "탐구 2\n몇 개?\n(이미지별 예산)",
     "전부/없음 ≈ CE\n어떤 신호도\n무작위 배분 이하"),
    (T(11, 2, 12, 35), T(11, 3, 16, 41), "Aircraft\n이전 확인",
     "lateroll 이전 안 됨\n(-0.14 vs rollout)\n편향 없으면 모두 ±1"),
    (T(11, 3, 16, 41), T(11, 4, 1, 32), "탐구 3\n얼마나\n믿을까?",
     "v1 +1.76\n/ +1.06\nCI 0 포함\nv2 ≈ 무작위"),
    (T(11, 4, 1, 32), T(11, 4, 16), "강건성\n게이트\n1·2·3", "진행 중\n(16:00 발표)"),
]
PHASE_C = ["#9db4c0", "#3d6e8f", "#7a9e7e", "#c97b2a", "#8e3b8e", "#b23a48"]
INCIDENTS = [
    (T(11, 1, 4, 37), T(11, 1, 13, 57), "스케줄러가 옛 잠금 규칙으로 돔\n(수정: 코드 바뀌면 재실행)"),
    (T(11, 1, 18, 27), T(11, 1, 20, 50), "좀비 job이 슬롯 점유\n(수정: waitpid 회수)"),
    (T(11, 2, 14, 33), T(11, 2, 21, 32), "teacher OOM이 잠긴 파일을 남김,\n루프 정지 (수정: GPU 비운 뒤 학습)"),
]
PAUSE = (T(11, 3, 23, 25), T(11, 4, 1, 32), "사람이 일시 정지:\n연구 틀 재설정")
HUMAN = [T(11, 1, 14, 4), T(11, 1, 19, 16), T(11, 1, 19, 20), T(11, 1, 23, 40), T(11, 2, 12, 35), T(11, 2, 13, 44),
         T(11, 2, 14, 20), T(11, 2, 20, 54), T(11, 3, 11, 28), T(11, 3, 11, 32), T(11, 3, 15, 54), T(11, 3, 16, 41),
         T(11, 3, 16, 46), T(11, 3, 17, 13), T(11, 3, 17, 17), T(11, 3, 17, 52), T(11, 3, 18, 25), T(11, 3, 20, 15),
         T(11, 3, 20, 20), T(11, 3, 23, 11), T(11, 3, 23, 13), T(11, 3, 23, 25), T(11, 4, 1, 32)]
X0, X1 = T(10, 30, 20), T(11, 4, 16)
d2n = plt.matplotlib.dates.date2num

fig, (a1, a2, a3) = plt.subplots(3, 1, figsize=(7.6, 5.0), sharex=True,
                                 gridspec_kw={"height_ratios": [1.35, 1.1, 0.8], "hspace": 0.45})

# (a) 단계와 결과
for (s, e, lab, find), c in zip(PHASES, PHASE_C):
    a1.add_patch(FancyBboxPatch((d2n(s), 0.60), d2n(e) - d2n(s), 0.38, boxstyle="square,pad=0", fc=c, ec="white", lw=1.5))
    mid = s + (e - s) / 2
    a1.text(mid, 0.79, lab, ha="center", va="center", fontsize=6.6, color="white", fontweight="bold", linespacing=1.15)
    a1.text(mid, 0.55, find, ha="center", va="top", fontsize=5.6 if (e - s) < dt.timedelta(hours=12) else 6.0, color=INK, linespacing=1.2)
a1.axvline(T(11, 4, 1, 32), color="#b23a48", lw=1.0, ls="--")
a1.text(T(11, 4, 1, 32), 1.02, "전환", ha="center", va="bottom", fontsize=6.5, color="#b23a48", fontweight="bold")
a1.set_ylim(0.05, 1.0)
a1.set_yticks([])
a1.spines["left"].set_visible(False)
a1.set_title("a   탐구 단계와 각 단계의 결론 (CUB·Aircraft: final seed 1–3, MaskedKD 대비 짝 차이)",
             loc="left", fontsize=8, fontweight="bold", color=INK)

# (b) GPU 점유
order, step = ["waterbirds", "cub", "aircraft", "caltech256"], dt.timedelta(minutes=15)
bins = [X0 + i * step for i in range(int((X1 - X0) / step) + 1)]
ys = {d: [0.0] * len(bins) for d in order}
for j in jobs:
    if j["dataset"] not in ys:
        continue
    for i, b in enumerate(bins):
        ov = (min(j["end"], b + step) - max(j["start"], b)).total_seconds()
        if ov > 0:
            ys[j["dataset"]][i] += ov / step.total_seconds()
a2.stackplot(bins, *[ys[d] for d in order], step="post", colors=[DS[d] for d in order],
             labels=["Waterbirds", "CUB-200", "FGVC-Aircraft", "Caltech-256"], lw=0)
for s, e, _ in INCIDENTS:
    a2.axvspan(s, e, color="#d1242f", alpha=0.10, lw=0)
a2.axvspan(PAUSE[0], PAUSE[1], color=MUTED, alpha=0.15, lw=0)
a2.set_ylim(0, 4.6)
a2.set_yticks([0, 2, 4])
a2.set_ylabel("동시 실행\njob 수", fontsize=7)
a2.legend(loc="upper left", fontsize=6.2, frameon=False, ncol=4, bbox_to_anchor=(0.0, 1.03), handlelength=1.2, columnspacing=1.0)
n_train = sum(j["kind"] == "train" for j in jobs)
a2.set_title(f"b   GPU 점유 (job {len(jobs)}개: 학습 {n_train}, 분석 {len(jobs) - n_train}); 빨강 = 45분 넘게 GPU가 논 구간, 회색 = 일시 정지",
             loc="left", fontsize=8, fontweight="bold", color=INK)

# (c) 사고와 사람 개입
for (s, e, lab), (ha, xa) in zip(INCIDENTS, (("right", "s"), ("left", "e"), ("left", "e"))):
    a3.plot([s, e], [0.62, 0.62], color="#d1242f", lw=3, solid_capstyle="butt")
    x = {"s": e, "e": s}[xa]
    a3.text(x, 0.45, lab, ha=ha, va="top", fontsize=5.6, color="#d1242f", linespacing=1.15)
a3.plot([PAUSE[0], PAUSE[1]], [0.62, 0.62], color=MUTED, lw=3, solid_capstyle="butt")
a3.text(PAUSE[1], -0.12, PAUSE[2], ha="right", va="top", fontsize=5.6, color=MUTED, linespacing=1.15)
a3.scatter(HUMAN, [0.95] * len(HUMAN), marker="v", s=14, color=C_HUMAN, zorder=3)
a3.text(X0 + dt.timedelta(hours=1), 0.95, f"사람 커밋 {len(HUMAN)}개", va="center", fontsize=6.3, color=C_HUMAN)
a3.set_ylim(-0.75, 1.1)
a3.set_yticks([])
a3.spines["left"].set_visible(False)
a3.set_title("c   루프가 멈춘 원인과 사람의 개입 (모두 GitHub 커밋으로)", loc="left", fontsize=8, fontweight="bold", color=INK)

a3.set_xlim(X0, X1)
a3.xaxis.set_major_locator(plt.matplotlib.dates.DayLocator())
a3.xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%m/%d"))
a3.xaxis.set_minor_locator(plt.matplotlib.dates.HourLocator(byhour=[6, 12, 18]))
a3.set_xlabel("시각 (KST)", fontsize=7)
for ax in (a1, a2, a3):
    ax.tick_params(labelsize=7, width=0.6)
    ax.grid(axis="x", which="major", color=RULE, lw=0.5)
fig.savefig(OUT / "fig_timeline_final.png", bbox_inches="tight")
fig.savefig(OUT / "fig_timeline_final.pdf", bbox_inches="tight")
print(len(jobs), n_train)
