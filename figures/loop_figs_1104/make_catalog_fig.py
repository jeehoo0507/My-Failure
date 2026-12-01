"""시도한 방법 전부의 도식 카탈로그 (한국어). 그림은 설명용 합성 지도, 숫자는 RESULTS_TABLE 값.

fig_catalog.{png,pdf}: 방법마다 카드 하나 = 14×14 패치 격자(색칠 = teacher에게 보여 줄 토큰) + 한 줄 설명 + 결과 태그
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle

HERE = Path(__file__).parent
plt.rcParams.update({"font.family": "Apple SD Gothic Neo", "font.size": 7, "axes.unicode_minus": False, "savefig.dpi": 300})
INK, MUTED = "#1f2328", "#6a737d"
SEL, ALT, GREY, BLUE = "#c2410c", "#7a9e7e", "#9ca3af", "#2563a8"
TAG = {"승": ("#15803d", "#dcfce7"), "패": ("#b91c1c", "#fee2e2"), "비슷": ("#6b7280", "#f3f4f6"),
       "기준": ("#1f2328", "#e5e7eb"), "진행": ("#7c3aed", "#ede9fe"), "진단": ("#0e7490", "#cffafe")}
N, K = 14, 29
rng = np.random.default_rng(3)
yy, xx = np.mgrid[0:N, 0:N]


def blob(cy, cx, s, a=1.0):
    return a * np.exp(-((yy - cy) ** 2 + (xx - cx) ** 2) / (2 * s ** 2))


OBJ = blob(7, 7, 2.6) + blob(4.5, 9.5, 1.2, 0.9) + blob(8.5, 5, 1.3, 0.6)
HEAD, WING, BG = blob(4.5, 9.5, 1.1), blob(8.5, 5.0, 1.0), blob(11.5, 11.5, 1.0)
NOISE = rng.random((N, N))
LAST = 0.55 * OBJ + 0.35 * NOISE
LAST[1, 1] = LAST[12, 2] = LAST[2, 12] = 1.4
ROLL = 0.9 * OBJ + 0.1 * NOISE
LATE = 0.25 * OBJ + 1.0 * HEAD + 0.8 * WING + 0.06 * NOISE
GRAD = 0.4 * OBJ + 1.2 * HEAD + 0.08 * NOISE
MID = 0.5 * OBJ + 0.5 * blob(7, 7, 5) + 0.2 * NOISE
TEACH = 0.45 * OBJ + 1.0 * HEAD + 0.8 * WING + 0.05 * NOISE
CENTER = -((yy - 6.5) ** 2 + (xx - 6.5) ** 2)


def topk(m, k=K):
    out = np.zeros(N * N, bool)
    out[np.argsort(m.ravel())[::-1][:k]] = True
    return out.reshape(N, N)


def draw(ax, sel=None, color=SEL, colors=None, extra=None):
    ax.set_xlim(0, N)
    ax.set_ylim(N, 0)
    ax.set_aspect("equal")
    ax.axis("off")
    if sel is not None:
        for (i, j), v in np.ndenumerate(sel):
            if v:
                ax.add_patch(Rectangle((j, i), 1, 1, fc=colors[i, j] if colors is not None else color, ec="white", lw=0.3))
    for t in range(N + 1):
        ax.plot([0, N], [t, t], color="#eceef1", lw=0.2)
        ax.plot([t, t], [0, N], color="#eceef1", lw=0.2)
    ax.add_patch(Rectangle((0, 0), N, N, fill=False, ec="#9ca3af", lw=0.5))
    ax.contour(xx + 0.5, yy + 0.5, OBJ, levels=[0.35], colors=["#374151"], linewidths=0.45, linestyles="--")
    if extra:
        extra(ax)


def win(x, y, w=7, ls="-", c=BLUE, lw=0.9):
    return lambda ax: ax.add_patch(Rectangle((x, y), w, w, fill=False, ec=c, lw=lw, ls=ls))


def multi(*fs):
    return lambda ax: [f(ax) for f in fs]


def window_sel(x, y, w=7, base=LATE):
    m = np.zeros((N, N), bool)
    m[y:y + w, x:x + w] = True
    return topk(np.where(m, base + 1, base * 0.1))


def thumbs(counts, color):
    """이미지 4장의 토큰 수: 작은 격자 4개를 한 카드에 그린다."""
    def f(ax):
        G = N + 6                                  # 2×2 배치, 이미지 하나 = 14칸 + 아래 숫자 자리
        ax.set_xlim(0, 2 * N + 2)
        ax.set_ylim(2 * G, 0)
        ax.set_aspect("equal")
        ax.axis("off")
        for i, c in enumerate(counts):
            x0, y0 = (i % 2) * (N + 2), (i // 2) * G
            s = np.ones((N, N), bool) if c >= 196 else (topk(ROLL, c) if c else np.zeros((N, N), bool))
            for (a, b), v in np.ndenumerate(s):
                if v:
                    ax.add_patch(Rectangle((x0 + b, y0 + a), 1, 1, fc=color, ec="none"))
            ax.add_patch(Rectangle((x0, y0), N, N, fill=False, ec="#9ca3af", lw=0.5))
            ax.text(x0 + N / 2, y0 + N + 0.8, f"{c}개", ha="center", va="top", fontsize=5.2, color=INK)
    return f


def sel_tokens_merged():
    def f(ax):
        draw(ax)
        for i in range(0, N, 2):
            for j in range(0, N, 2):
                c = SEL if OBJ[i:i + 2, j:j + 2].mean() > 0.3 else "#e5e7eb"
                ax.add_patch(Rectangle((j, i), 2, 2, fc=c, ec="white", lw=0.6))
        ax.contour(xx + 0.5, yy + 0.5, OBJ, levels=[0.35], colors=["#374151"], linewidths=0.45, linestyles="--")
    return f


def sinkfree():
    def f(ax):
        draw(ax, topk(np.where(LAST > 1.3, -1, LAST)))
        for (i, j) in [(1, 1), (12, 2), (2, 12)]:
            ax.plot([j + 0.1, j + 0.9], [i + 0.1, i + 0.9], color="#b91c1c", lw=0.9)
            ax.plot([j + 0.9, j + 0.1], [i + 0.1, i + 0.9], color="#b91c1c", lw=0.9)
    return f


def concept():
    def f(ax):
        cols = np.full((N, N), None, dtype=object)
        lab = (HEAD > 0.3) * 1 + (WING > 0.3) * 2 + ((OBJ > 0.6) & (HEAD <= 0.3) & (WING <= 0.3)) * 3
        palette = {1: SEL, 2: "#f59e0b", 3: "#fdba74"}
        sel = np.zeros((N, N), bool)
        for g, kk in [(1, 10), (2, 10), (3, 9)]:
            s = topk(np.where(lab == g, OBJ + NOISE * 0.1, -1), kk)
            sel |= s
            cols[s] = palette[g]
        draw(ax, sel, colors=cols)
    return f


def trust_v0():
    allowed = topk(TEACH, int(1.5 * K))
    pick = topk(np.where(allowed, LATE + 0.6 * BG, -1))
    def outline(ax):
        for (i, j), v in np.ndenumerate(allowed):
            if v:
                ax.add_patch(Rectangle((j, i), 1, 1, fc="#fed7aa", ec="none", zorder=0))
    def f(ax):
        draw(ax, extra=outline)
        draw(ax, pick)
    return f


def trust_v1():
    def f(ax):
        draw(ax, topk(LATE))
        ax.add_patch(Rectangle((0.6, 11.6), 12.8 * 0.8, 1.6, fc="#7c3aed", ec="none", alpha=0.85))
        ax.add_patch(Rectangle((0.6, 11.6), 12.8, 1.6, fill=False, ec="#7c3aed", lw=0.6))
    return f


ROWS = [
    ("기준선", [
        ("MaskedKD", lambda ax: draw(ax, topk(LAST)), "student 마지막 층 CLS\nattention 상위 K", "기준", "비교 기준 (ECCV 2024)"),
        ("rollout", lambda ax: draw(ax, topk(ROLL), color=BLUE), "student 모든 층\nattention 누적", "기준", "CUB@29 80.4"),
        ("random", lambda ax: draw(ax, topk(NOISE), color=GREY), "무작위 K개", "기준", "CUB@29 74.9"),
        ("center", lambda ax: draw(ax, topk(CENTER), color=GREY), "가운데 K개\n(grid = 고른 간격)", "기준", "CUB@29 78.3"),
        ("ToMe", lambda ax: sel_tokens_merged()(ax), "버리지 않고 비슷한\n토큰끼리 병합", "기준", "연산 1.16배"),
        ("teacher top-K", lambda ax: draw(ax, topk(TEACH), color="#8b5cf6"), "teacher 캐시 지도\n상위 K", "패", "CUB 80.0 < MK 80.2"),
    ]),
    ("Waterbirds 탐색 (K = 12)", [
        ("suffdisc", lambda ax: draw(ax, window_sel(4, 3), extra=multi(win(2, 3, ls=":", lw=0.5), win(6, 3, ls=":", lw=0.5), win(4, 3))),
         "'이 토큰만으로 같은 답?'\n(충분성)로 창 ±2칸 탐색", "승", "89.6 vs MK 84.2 (1.49배)"),
        ("suffstride", lambda ax: draw(ax, window_sel(4, 3), extra=multi(*[win(x, y, ls=":", lw=0.45) for x in (0, 4, 7) for y in (0, 4, 7)], win(4, 3))),
         "충분성 탐색을 성긴\n위치에서만 (싸게)", "비슷", "89.2 (seed 1)"),
        ("jitdisc", lambda ax: draw(ax, window_sel(6, 5, base=ROLL), extra=win(6, 5, c=GREY)),
         "창을 무작위로 이동\n(suffdisc 대조군)", "진단", "88.7"),
        ("gradroll", lambda ax: draw(ax, topk(GRAD)), "기울기 가중\nrollout", "비슷", "88.0 ≈ rollout 88.1"),
        ("priorroll", lambda ax: draw(ax, topk(ROLL + 0.3 * blob(6.5, 6.5, 4)), color=SEL), "rollout + 가운데\n위치 사전분포", "비슷", "88.9 (screen)"),
        ("adaroll", lambda ax: draw(ax, topk(ROLL, 40)), "엔트로피로 이미지별\nK 조절 (rollout)", "비슷", "90.1@49 (seed 1)"),
        ("midattn", lambda ax: draw(ax, topk(MID)), "중간 층 CLS\nattention", "패", "87.7 < rollout"),
        ("gradrep", lambda ax: draw(ax, topk(GRAD) | topk(NOISE, 8), colors=np.where(topk(GRAD), SEL, GREY)), "기울기 rollout 일부를\n무작위로 교체 (대조군)", "진단", "88.0"),
        ("conceptcov", lambda ax: concept()(ax), "개념(NMF) 지도를\n고르게 덮기", "패", "81.8"),
    ]),
    ("CUB · Aircraft 탐색과 TrustMask (K = 29)", [
        ("lateroll", lambda ax: draw(ax, topk(LATE)), "뒤쪽 층(6–11)만\nrollout 누적", "승", "+1.17 vs MK (CUB만)"),
        ("sinkfree", lambda ax: sinkfree()(ax), "MaskedKD에서 튀는\n배경(sink) 토큰 제외", "패", "78.8 < MK"),
        ("TrustMask v0", lambda ax: trust_v0()(ax), "teacher 지도 상위 1.5K\n안에서 student가 고름", "비슷", "Air 65.6, MK +0.3"),
        ("TrustMask v1", lambda ax: trust_v1()(ax), "student가 고르고, teacher\n지도로 KD 가중치", "진행", "Aircraft·CUB 학습 중"),
        ("점진 배분 (다음)", lambda ax: thumbs([20, 29, 29, 38], SEL)(ax), "이미지마다 K를 조금씩\n(0.67K / K / 1.33K)", "진행", "예정"),
    ]),
    ("이미지별 예산 (몰아주기, CUB screen)", [
        ("rand_dyn", lambda ax: thumbs([196, 0, 0, 0], ALT)(ax), "무작위 이미지에\n196개 전부, 나머지 0", "비슷", "≈ CE (80.9~81.4)"),
        ("dynkd", lambda ax: thumbs([0, 196, 0, 0], "#b45309")(ax), "헷갈리는 이미지에\n몰아줌 (Dynamic KD)", "비슷", "≈ 무작위"),
        ("align_dyn", lambda ax: thumbs([0, 0, 196, 0], "#7c3aed")(ax), "teacher·student 지도\n불일치 이미지에", "비슷", "≈ 무작위"),
        ("kdhist_dyn", lambda ax: thumbs([0, 0, 0, 196], "#0e7490")(ax), "KD 손실이 컸던\n이미지에", "비슷", "≈ 무작위"),
        ("mix_dyn", lambda ax: thumbs([196, 12, 12, 12], ALT)(ax), "일부는 전부, 나머지는\n조금씩", "패", "78.6@29"),
        ("mk_halfkd", lambda ax: thumbs([29, 29, 29, 29], GREY)(ax), "MaskedKD + KD 비중\n절반 (진단)", "진단", "손실 비중 혼입 확인"),
    ]),
]

ncol = 9
fig = plt.figure(figsize=(7.6, 8.2))
y = 0.985
for title, cards in ROWS:
    fig.text(0.01, y, title, fontsize=8.4, fontweight="bold", color=INK, va="top")
    y -= 0.045
    w, h = 1 / ncol, 0.115
    for i, (name, fn, desc, tag, res) in enumerate(cards):
        r, c = divmod(i, ncol)
        x0, y0 = 0.005 + c * w, y - (r + 1) * (h + 0.095) + 0.095
        ax = fig.add_axes([x0 + 0.012, y0 + 0.012, w - 0.024, h - 0.024])
        fn(ax)
        fig.text(x0 + w / 2, y0 + h + 0.004, name, ha="center", va="bottom", fontsize=6.6, fontweight="bold", color=INK)
        fig.text(x0 + w / 2, y0 + 0.002, desc, ha="center", va="top", fontsize=5.3, color=MUTED, linespacing=1.15)
        fc, bc = TAG[tag]
        fig.text(x0 + w / 2, y0 - 0.047, f"{tag} · {res}", ha="center", va="top", fontsize=5.1, color=fc,
                 bbox=dict(boxstyle="round,pad=0.25", fc=bc, ec="none"))
    rows = (len(cards) - 1) // ncol + 1
    y -= rows * (h + 0.095) + 0.012
fig.text(0.99, y - 0.01, "※ 격자는 설명용 합성 지도(점선 = 물체), 숫자는 seed 평균 정확도(%). MK = MaskedKD, Air = Aircraft",
         ha="right", fontsize=5.6, color=MUTED, style="italic")
fig.savefig(HERE / "fig_catalog.png", bbox_inches="tight")
fig.savefig(HERE / "fig_catalog.pdf", bbox_inches="tight")
