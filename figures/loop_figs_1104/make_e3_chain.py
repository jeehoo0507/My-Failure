"""탐구 3: 약점 진단 → 부품 추가 흐름도 (한국어)."""
import sys
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
OUT = Path(sys.argv[1])
plt.rcParams.update({"font.family": "Apple SD Gothic Neo", "font.size": 8, "axes.unicode_minus": False, "savefig.dpi": 300})
INK, MUTED = "#1f2328", "#6a737d"
C_VER, C_DIAG, C_DEAD, C_WIN = "#2563a8", "#8a5a00", "#9ca3af", "#c2410c"
fig, ax = plt.subplots(figsize=(10.5, 5.3)); ax.set_xlim(0, 10.5); ax.set_ylim(0, 5.3); ax.axis("off")

def box(x, y, w, h, title, lines, color, fill="white", lw=1.2, tsize=8.6, bsize=7.0):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fill, ec=color, lw=lw))
    ax.text(x + 0.12, y + h - 0.12, title, ha="left", va="top", fontsize=tsize, fontweight="bold", color=color)
    for i, s in enumerate(lines):
        ax.text(x + 0.12, y + h - 0.42 - i * 0.26, s, ha="left", va="top", fontsize=bsize, color=INK)

def arrow(p, q, color=MUTED, text="", dy=0.08):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=11, color=color, lw=1.0, shrinkA=2, shrinkB=2))
    if text:
        ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + dy, text, ha="center", va="bottom", fontsize=6.6, color=color, style="italic")

# 윗줄: 버전
Y, H, W = 3.75, 1.4, 2.15
box(0.2, Y, W, H, "v0 · 허락 (노션 원안)", ["teacher 지도 상위 1.5K 영역", "안에서 student가 K개 선택", "", "Aircraft 65.6 · CUB 80.9"], C_VER)
box(3.0, Y, W, H, "v1 · 가중", ["student가 K개 선택,", "teacher 지도 coverage →", "이미지별 KD 가중치", "Aircraft 67.1 · CUB 81.3 (CI 0 포함)"], C_VER, lw=1.8)
box(5.8, Y, W, H, "v2 · 집중도 배분", ["v1 + teacher 지도 집중도로", "토큰 수 ⅔·1·4/3 K 세 그룹", "", "CUB 81.2 (무작위 배분 81.3)"], C_VER)
box(8.6, Y, 1.75, H, "v3 · 오답 이력 배분", ["가린 teacher가 자주", "틀리는 이미지에 더 주기", "", "등록 안 함"], C_DEAD)
arrow((0.2 + W, Y + H / 2), (3.0, Y + H / 2)); arrow((3.0 + W, Y + H / 2), (5.8, Y + H / 2)); arrow((5.8 + W, Y + H / 2), (8.6, Y + H / 2), color=C_DEAD)

# 아랫줄: 진단
Yd, Hd = 1.25, 1.95
box(1.3, Yd, 2.4, Hd, "약점 진단 → v1", ["• 신뢰 전환 없음 (겹침 0.55 평평)", "• 필터로 고른 토큰이 student 단독보다", "  가린 teacher 출력을 덜 지킴 (H-A26)", "• coverage가 이미지별 신뢰도 예측 (H-A27)"], C_DIAG, fill="#fdf8ee")
box(4.2, Yd, 2.2, Hd, "약점 진단 → v2", ["• 토큰 수가 모든 이미지에 동일", "• 노션 '몇 개?' 미반영", "", "결과: 무작위 배분과 같음 (-0.11)", "곡선이 오목 → 재배분은 손해"], C_DIAG, fill="#fdf8ee")
box(6.9, Yd, 2.4, Hd, "진단 → v3 접음 (H-A32)", ["• 오답 이력은 지속 (상관 0.93)", "• 토큰을 더 줘도 안 고쳐짐", "• 그 이미지 55%는 Full teacher도 틀림", "", "→ 신호 2로 배분하지 않음"], C_DIAG, fill="#fdf8ee")
for xd, xv in [(1.3 + 1.2, 3.0 + W / 2), (4.2 + 1.1, 5.8 + W / 2), (6.9 + 1.2, 8.6 + 0.87)]:
    arrow((xd, Yd + Hd), (xv, Y), color=C_DIAG)

# 맨 아래: 뒤집힘
box(0.2, 0.05, 10.1, 0.85, "강건성 절에서 뒤집힘 (Waterbirds K=29, WGA)",
    ["'teacher 출력을 흐린다'고 버렸던 v0 필터가 편향 데이터에서는 teacher의 편향까지 걸러 1등: v0 72.7 · v1 62.4 · teacher 단독 64.4 · Full KD 67.4 · CE 68.4.   long-tail에서는 반대로 v1(50.3) > v0(47.3)."],
    C_WIN, fill="#fdf1ec", bsize=7.2)
fig.savefig(OUT / "fig_e3_chain.png", bbox_inches="tight"); fig.savefig(OUT / "fig_e3_chain.pdf", bbox_inches="tight"); print("ok")
