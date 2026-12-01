"""방법론 도식 (논문용, 한국어). 실제 데이터가 아니라 설명용 합성 지도다.

fig_methods.{png,pdf}
  a  공통 틀: teacher는 K개 토큰만 보고, student는 그 soft label을 따라 배운다 (teacher 연산 절감)
  b  토큰을 고르는 방법 5가지 (14×14 패치 격자, 고른 토큰 = 색칠)
  c  이미지별 예산: 모든 이미지에 K개 vs 몇 장에 몰아주기
  d  TrustMask: teacher 캐시 지도로 허용 구역 → 그 안에서 student가 고름 (shared / gap / pruned)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

HERE = Path(__file__).parent
plt.rcParams.update({"font.family": "Apple SD Gothic Neo", "font.size": 7.5, "axes.unicode_minus": False,
                     "savefig.dpi": 300})
INK, MUTED = "#1f2328", "#6a737d"
C_SEL, C_SHARED, C_GAP, C_PRUNE = "#c2410c", "#c2410c", "#2563a8", "#9ca3af"
N, K = 14, 29
rng = np.random.default_rng(3)
yy, xx = np.mgrid[0:N, 0:N]


def blob(cy, cx, s, a=1.0):
    return a * np.exp(-((yy - cy) ** 2 + (xx - cx) ** 2) / (2 * s ** 2))


# 합성 "새" 이미지: 몸통(가운데), 머리(오른쪽 위), 날개 무늬(왼쪽 아래)
OBJ = blob(7, 7, 2.6) + blob(4.5, 9.5, 1.2, 0.9) + blob(8.5, 5, 1.3, 0.6)
HEAD = blob(4.5, 9.5, 1.1)                     # 정답을 가르는 부분 (teacher가 중시)
WING = blob(8.5, 5.0, 1.0)
noise = rng.random((N, N))
M_LAST = 0.55 * OBJ + 0.35 * noise             # student 마지막 층 CLS attention: 흐리고 잡음
M_LAST[1, 1] = M_LAST[12, 2] = M_LAST[2, 12] = 1.4  # attention sink (배경 토큰이 튐)
M_ROLL = 0.9 * OBJ + 0.1 * noise               # rollout: 모든 층을 곱해 매끈, 몸통 위주
BG = blob(11.5, 11.5, 1.0)                     # 배경 무늬: student는 보지만 teacher는 무시
M_LATE = 0.25 * OBJ + 1.0 * HEAD + 0.8 * WING + 0.75 * BG + 0.06 * noise  # 뒤쪽 층: 구별 부위 (+ 배경 하나)
M_TEACH = 0.45 * OBJ + 1.0 * HEAD + 0.8 * WING + 0.05 * noise  # teacher 캐시 지도


def topk(m, k=K):
    idx = np.argsort(m.ravel())[::-1][:k]
    out = np.zeros(N * N, bool)
    out[idx] = True
    return out.reshape(N, N)


def grid_ax(ax, sel=None, heat=None, colors=None, title=None, sub=None):
    ax.set_xlim(0, N)
    ax.set_ylim(N, 0)
    ax.set_aspect("equal")
    ax.axis("off")
    if heat is not None:
        cm = LinearSegmentedColormap.from_list("h", ["#ffffff", "#fde7d6", "#f59e0b", "#c2410c"])
        ax.imshow(heat, cmap=cm, extent=(0, N, N, 0), interpolation="nearest")
    if sel is not None:
        for (i, j), v in np.ndenumerate(sel):
            if v:
                c = colors[i, j] if colors is not None else C_SEL
                ax.add_patch(Rectangle((j, i), 1, 1, fc=c, ec="white", lw=0.4))
    for t in range(N + 1):
        ax.plot([0, N], [t, t], color="#e5e7eb", lw=0.25)
        ax.plot([t, t], [0, N], color="#e5e7eb", lw=0.25)
    ax.add_patch(Rectangle((0, 0), N, N, fill=False, ec="#9ca3af", lw=0.6))
    ax.contour(xx + 0.5, yy + 0.5, OBJ, levels=[0.35], colors=["#374151"], linewidths=0.6, linestyles="--")
    if title:
        ax.set_title(title, fontsize=7.6, fontweight="bold", color=INK, pad=3)
    if sub:
        ax.text(N / 2, N + 0.6, sub, ha="center", va="top", fontsize=6.2, color=MUTED, linespacing=1.25)


def section(fig, y, text):
    fig.text(0.02, y, text, fontsize=8.6, fontweight="bold", color=INK)


fig = plt.figure(figsize=(7.4, 9.6))

# ------------------------------------------------------------------ a  공통 틀
section(fig, 0.975, "a   공통 틀: teacher에게 K개 토큰만 보여 주고, student는 그 답을 따라 배운다")
ax = fig.add_axes([0.02, 0.83, 0.96, 0.13])
ax.axis("off")
ax.set_xlim(0, 100)
ax.set_ylim(0, 20)
steps = [(1, "입력 이미지", "196개 패치\n토큰"), (21, "선택기", "어떤 토큰 K개?\n(방법마다 다름)"),
         (41, "Teacher (DeiT-B)", "K개만 봄\n→ 연산 ↓"), (61, "Soft label", "가린 teacher의\n답 분포"),
         (81, "Student (DeiT-Ti)", "이미지 전체 +\nKD 손실로 학습")]
for x, t, s in steps:
    fc = "#fff7ed" if t == "선택기" else "#f6f8fa"
    ec = C_SEL if t == "선택기" else "#9ca3af"
    ax.add_patch(FancyBboxPatch((x, 3), 17, 14, boxstyle="round,pad=0.4,rounding_size=1.2", fc=fc, ec=ec, lw=0.9))
    ax.text(x + 8.5, 13.3, t, ha="center", va="center", fontsize=7.3, fontweight="bold", color=INK)
    ax.text(x + 8.5, 7.5, s, ha="center", va="center", fontsize=6.4, color=MUTED, linespacing=1.3)
for x in (18.5, 38.5, 58.5, 78.5):
    ax.add_patch(FancyArrowPatch((x, 10), (x + 2.5, 10), arrowstyle="-|>", mutation_scale=7, color=MUTED, lw=0.8))
ax.text(50, 0.3, "평가: 같은 teacher 연산량(GFLOPs, 선택기 비용 포함)에서 student 정확도", ha="center", fontsize=6.4,
        color=MUTED, style="italic")

# ------------------------------------------------------------------ b  토큰 선택 5가지
section(fig, 0.795, "b   토큰을 고르는 방법 (K = 29 / 196, 점선 = 물체 윤곽, 색칠 = teacher에게 보여 줄 토큰)")
cards = [
    ("MaskedKD", topk(M_LAST), "student 마지막 층\nCLS attention 상위 K\n(배경 튀는 토큰 포함)"),
    ("rollout", topk(M_ROLL), "student 모든 층\nattention을 곱해 누적\n(몸통 위주로 매끈)"),
    ("lateroll", topk(M_LATE - 0.75 * BG), "뒤쪽 층(6–11)만 누적\n→ 머리·날개 같은\n구별 부위"),
    ("suffdisc", None, "'이 토큰만으로도 같은\n답이 나오나'(충분성)로\n창 위치를 ±2칸 탐색"),
    ("random · grid · center", None, "내용을 보지 않는\n위치 기반 기준선"),
]
for i, (t, sel, s) in enumerate(cards):
    ax = fig.add_axes([0.02 + i * 0.195, 0.585, 0.17, 0.17])
    if t == "suffdisc":
        base = topk(M_LATE, 20)
        win = np.zeros((N, N), bool)
        win[3:10, 4:11] = True
        sel2 = topk(np.where(win, M_LATE + 0.3, M_LATE * 0.2))
        grid_ax(ax, sel=sel2, title=t, sub=s)
        for d in (-2, 2):
            ax.add_patch(Rectangle((4 + d, 3), 7, 7, fill=False, ec="#2563a8", lw=0.6, ls=":"))
        ax.add_patch(Rectangle((4, 3), 7, 7, fill=False, ec="#2563a8", lw=1.0))
    elif t.startswith("random"):
        r = np.zeros(N * N, bool)
        r[rng.choice(N * N, K, replace=False)] = True
        g = np.zeros((N, N), bool)
        g[::3, ::2] = True
        col = np.full((N, N), "#9ca3af", dtype=object)
        sel_r = r.reshape(N, N)
        grid_ax(ax, sel=sel_r, colors=col, title=t, sub=s)
    else:
        grid_ax(ax, sel=sel, title=t, sub=s)

# ------------------------------------------------------------------ c  이미지별 예산
section(fig, 0.535, "c   이미지별 teacher 예산: 평균 토큰 수는 같고, 나누는 방식만 다르다")
for row, (name, counts, desc) in enumerate([
        ("고정 K  (MaskedKD 등)", [29, 29, 29, 29], "모든 이미지에 K개씩"),
        ("몰아주기  (rand_dyn · dynkd)", [116, 0, 0, 0], "일부 이미지에 196개 전부, 나머지는 teacher 없이 CE만\n(dynkd = 헷갈리는 이미지, rand_dyn = 무작위)")]):
    y0 = 0.425 - row * 0.105
    fig.text(0.03, y0 + 0.075, name, fontsize=7.4, fontweight="bold", color=INK)
    fig.text(0.03, y0 + 0.055, desc, fontsize=6.2, color=MUTED, va="top", linespacing=1.3)
    for j, c in enumerate(counts):
        ax = fig.add_axes([0.40 + j * 0.115, y0, 0.085, 0.085])
        c = min(c, 196)
        sel = topk(M_ROLL, c) if c else np.zeros((N, N), bool)
        if c == 116:
            sel = np.ones((N, N), bool)
        grid_ax(ax, sel=sel, colors=np.full((N, N), "#7a9e7e" if row else C_SEL, dtype=object))
        lab = "196개" if c == 116 else (f"{c}개" if c else "0개 (CE만)")
        ax.text(N / 2, N + 1.0, lab, ha="center", va="top", fontsize=6.2, color=INK)
fig.text(0.03, 0.272, "결과: 몰아주기는 CE 수준, 어떤 신호로 골라도 무작위와 같음 → 고르게 나누는 쪽이 낫다",
         fontsize=6.4, color=MUTED, style="italic")

# ------------------------------------------------------------------ d  TrustMask
section(fig, 0.245, "d   TrustMask: teacher 캐시 지도로 허용 구역을 정하고, 그 안에서 student가 고른다")
allowed = topk(M_TEACH, int(1.5 * K))
stud = M_LATE
pick = topk(np.where(allowed, stud, -1))
stud_top = topk(stud)
cat = np.full((N, N), None, dtype=object)
cat[pick] = C_SHARED
gap = allowed & ~stud_top & topk(M_TEACH, K)
cat[gap] = C_GAP
pruned = stud_top & ~allowed
cat[pruned] = C_PRUNE
panels = [
    ("① teacher 캐시 지도", None, M_TEACH, "학습 전 이미지당 1번 계산\n(상각 비용)"),
    ("② 허용 구역 (상위 1.5K)", allowed, None, "teacher가 무시하는 곳은\n후보에서 제외"),
    ("③ student 뒤쪽 층 지도", None, M_LATE, "매 step 공짜로\n얻는 신호"),
    ("④ 최종 선택과 분류", pick | gap | pruned, None, ""),
]
for i, (t, sel, heat, s) in enumerate(panels):
    ax = fig.add_axes([0.03 + i * 0.205, 0.06, 0.15, 0.15])
    if i == 3:
        grid_ax(ax, sel=sel, colors=cat, title=t)
    else:
        grid_ax(ax, sel=sel, heat=heat, colors=np.full((N, N), "#fdba74", dtype=object), title=t, sub=s)
    if i < 3:
        fig.add_artist(FancyArrowPatch((0.03 + i * 0.205 + 0.158, 0.135), (0.03 + (i + 1) * 0.205 - 0.008, 0.135),
                                       transform=fig.transFigure, arrowstyle="-|>", mutation_scale=7, color=MUTED, lw=0.8))
for k, (c, t) in enumerate([(C_SHARED, "shared: 둘 다 중요 → 유지"), (C_GAP, "gap: teacher만 중요 → 지금은 제외"),
                            (C_PRUNE, "pruned: student만 봄 → 제거")]):
    y = 0.19 - k * 0.022
    fig.patches.append(Rectangle((0.845, y), 0.012, 0.012, transform=fig.transFigure, fc=c, ec="none"))
    fig.text(0.862, y + 0.006, t, fontsize=6.0, va="center", color=INK)
fig.text(0.845, 0.113, "강화할 점: gap을 언제 넣을까,\nstudent를 언제 믿을까 (전환점)", fontsize=6.0, color=MUTED, va="top",
         linespacing=1.3)
fig.text(0.98, 0.005, "※ 설명용 합성 지도 (실제 attention 아님)", ha="right", fontsize=5.8, color=MUTED, style="italic")

fig.savefig(HERE / "fig_methods.png", bbox_inches="tight")
fig.savefig(HERE / "fig_methods.pdf", bbox_inches="tight")
