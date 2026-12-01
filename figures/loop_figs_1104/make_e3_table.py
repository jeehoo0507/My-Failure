"""탐구 3 결과표 (그림으로 렌더링). Aircraft·CUB final K=29 seed 1·2·3."""
import json, sys
from collections import defaultdict
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
HERE, OUT = Path(__file__).parent, Path(sys.argv[1])
plt.rcParams.update({"font.family": "Apple SD Gothic Neo", "font.size": 8, "axes.unicode_minus": False, "savefig.dpi": 300})
R = defaultdict(dict); FL = defaultdict(list)
for x in json.loads((HERE / "runs.json").read_text()):
    if x["tier"] == "final" and x["seed"] in (1, 2, 3):
        R[(x["dataset"], x["method"], float(x["keep"]))][x["seed"]] = x["val_acc_last"]
        if x["flops"]: FL[(x["dataset"], x["method"], float(x["keep"]))].append(x["flops"]["total_gflops_per_img"])
def v(d, m, k): return np.array([R[(d, m, float(k))][s] for s in (1, 2, 3) if s in R[(d, m, float(k))]])
def ci(d, m, k=29):
    a, b = v(d, m, k), v(d, "maskedkd", 29)
    if len(a) < 3: return "—"
    x = a - b; mu, h = x.mean(), 4.303 * x.std(ddof=1) / 3 ** 0.5
    return f"{mu:+.2f} [{mu-h:+.2f}, {mu+h:+.2f}]"
def acc(d, m, k): a = v(d, m, k); return f"{a.mean():.2f}" if len(a) == 3 else "—"
def fl(d, m, k): a = FL[(d, m, float(k))]; return f"{np.mean(a):.2f}" if a else "—"
rows = [("MaskedKD (기준)", "student 블록 11 attention 상위 K", "maskedkd", 29),
        ("rollout", "student 블록 0–11 rollout 상위 K", "rollout", 29),
        ("teacher top-K", "teacher 지도가 고름", "teacher_topk", 29),
        ("v0 허락 (trustfilt)", "teacher 지도 상위 1.5K 안에서 student 선택", "trustfilt", 29),
        ("v1 가중", "student 선택 + teacher 지도 coverage 가중", "trustmask_v1", 29),
        ("v2 집중도 배분", "v1 + ⅔·1·4/3 K 세 그룹", "trustmask_v2", 29),
        ("v2r (대조군)", "같은 세 그룹을 무작위로", "trustmask_v2r", 29),
        ("CE", "teacher 없음", "ce", 0),
        ("Full KD", "teacher 토큰 196 전부", "full", 196)]
cols = ["방법", "teacher 지도 / student attention", "Aircraft", "vs MaskedKD (CI)", "CUB", "vs MaskedKD (CI)", "GFLOPs/img"]
cells = []
for name, desc, m, k in rows:
    cells.append([name, desc, acc("aircraft", m, k), ci("aircraft", m, k) if m != "maskedkd" else "—",
                  acc("cub", m, k), ci("cub", m, k) if m != "maskedkd" else "—", fl("aircraft", m, k) if m != "ce" else fl("cub", m, k)])
fig, ax = plt.subplots(figsize=(11, 3.6)); ax.axis("off")
t = ax.table(cellText=cells, colLabels=cols, loc="center", cellLoc="left", colWidths=[0.14, 0.27, 0.07, 0.15, 0.07, 0.15, 0.08])
t.auto_set_font_size(False); t.set_fontsize(7.6); t.scale(1, 1.55)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#d0d7de"); cell.set_linewidth(0.6)
    if r == 0: cell.set_facecolor("#e6e8ea"); cell.set_text_props(fontweight="bold")
    elif cells[r - 1][0].startswith("v1"): cell.set_facecolor("#fdf1ec")
    elif cells[r - 1][0] in ("CE", "Full KD"): cell.set_text_props(color="#6a737d")
    if c in (2, 4, 6): cell.set_text_props(ha="right"); cell._loc = "right"
ax.set_title("탐구 3 결과 — final K=29, seed 1·2·3 평균; 짝 차이 t 95% CI (df 2); GFLOPs는 학습 1스텝 총비용(캐시 상각 포함)",
             loc="left", fontsize=8.6, fontweight="bold", pad=6)
fig.savefig(OUT / "tab_e3.png", bbox_inches="tight"); fig.savefig(OUT / "tab_e3.pdf", bbox_inches="tight"); print("ok")
for c in cells: print(" | ".join(c))
