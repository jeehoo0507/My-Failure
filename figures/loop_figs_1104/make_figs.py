"""Paper-style figures of the MaskedKD autonomous search loop (2026-10-30 .. 11-03).

fig_loop.{png,pdf}     : how the loop is built (human, agent round, locked harness, scheduler, auditor, stages)
fig_timeline.{png,pdf} : what the loop did over time (phases + findings, GPU occupancy, incidents, human inputs)
Data: jobs.json (queue/done + runs/*/metrics.json train time), round commits; all times KST.
"""
import datetime as dt
import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).parent
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300,
})
INK, MUTED, RULE = "#1f2328", "#6a737d", "#d0d7de"
C_HUMAN, C_AGENT, C_HARN, C_GPU, C_AUD, C_DATA = "#8a5a00", "#1f5fbf", "#3b3b3b", "#2e7d4f", "#8e3b8e", "#6a737d"
DS = {"waterbirds": "#9db4c0", "cub": "#3d6e8f", "aircraft": "#c97b2a"}
KST = dt.timedelta(hours=9)


# --------------------------------------------------------------------------- figure 1: the loop
def box(ax, x, y, w, h, title, lines=(), color=INK, fill="white", lw=0.9, title_size=8.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.008,rounding_size=0.012",
                                fc=fill, ec=color, lw=lw))
    ax.text(x + 0.012, y + h - 0.022, title, ha="left", va="top", fontsize=title_size, fontweight="bold", color=color)
    for i, s in enumerate(lines):
        ax.text(x + 0.012, y + h - 0.058 - i * 0.030, s, ha="left", va="top", fontsize=7, color=INK)


def arrow(ax, p, q, label="", color=MUTED, rad=0.0, lpos=0.5, loff=(0, 0.012), ha="center", style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=8, lw=0.9, color=color,
                                 connectionstyle=f"arc3,rad={rad}", linestyle=ls, shrinkA=2, shrinkB=2))
    if label:
        x = p[0] + (q[0] - p[0]) * lpos + loff[0]
        y = p[1] + (q[1] - p[1]) * lpos + loff[1]
        ax.text(x, y, label, ha=ha, va="bottom", fontsize=6.5, color=color, style="italic")


def fig_loop():
    fig = plt.figure(figsize=(7.2, 4.6))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # human + github (top band)
    box(ax, 0.02, 0.80, 0.24, 0.17, "Human", ["QUEUE.md: direction, verdict rules", "harness / prompt changes", "decisions when STUCK"],
        color=C_HUMAN, fill="#fff8e6")
    box(ax, 0.38, 0.84, 0.24, 0.12, "GitHub repository", ["the only channel between", "human and server"], color=C_DATA)
    arrow(ax, (0.26, 0.885), (0.38, 0.90), "push", C_HUMAN)

    # agent round (center)
    box(ax, 0.30, 0.31, 0.42, 0.46, "Agent round  (Claude, agent/loop.sh)", color=C_AGENT, fill="#f2f7ff", lw=1.2)
    steps = ["1  Read  QUEUE · PROGRESS · RESULTS · AUDIT",
             "2  Pre-register hypothesis + verdict rule",
             "     (PROPOSALS.md, committed before submit)",
             "3  Submit runs / analyses  (harness.submit)",
             "4  Record results, judge by the rule once",
             "     (no seeds or K added after seeing results)",
             "5  Commit PROGRESS · RESULTS · DAILY"]
    for i, s in enumerate(steps):
        ax.text(0.318, 0.705 - i * 0.042, s, ha="left", va="top", fontsize=7, color=INK)
    ax.text(0.318, 0.345, "runs when a job ends, QUEUE changes,\nor the GPU idles for 30 min",
            ha="left", va="bottom", fontsize=6.3, color=MUTED, style="italic")
    arrow(ax, (0.55, 0.84), (0.55, 0.77), "pull / push between rounds", C_DATA, style="<|-|>", lpos=0.2, loff=(0.012, -0.005), ha="left")

    # locked harness (right)
    box(ax, 0.75, 0.47, 0.23, 0.33, "Locked harness", ["selector API: free signals", "  (student fwd) + amortized", "  (cached teacher map)",
                                                       "train with FLOP counting", "budget rules (mean K)", "tamper lock: adopts only",
                                                       "  pushed code + passing tests"],
        color=C_HARN, fill="#f6f6f6")
    arrow(ax, (0.72, 0.62), (0.75, 0.62), "jobs", C_AGENT, loff=(0, 0.008))

    # scheduler + results (right bottom)
    box(ax, 0.75, 0.24, 0.23, 0.19, "GPU scheduler (A5000)", ["≤ 4 jobs, VRAM check", "hold file, crash recovery", "re-execs on new code"],
        color=C_GPU, fill="#f0f8f3")
    arrow(ax, (0.865, 0.47), (0.865, 0.43), "", C_HARN)
    box(ax, 0.40, 0.08, 0.30, 0.15, "Results", ["runs/*/metrics.json (acc, GFLOPs)", "report.py → RESULTS_TABLE.md", "compare.py: paired 95% CI"],
        color=C_DATA, fill="white")
    arrow(ax, (0.80, 0.24), (0.70, 0.17), "metrics", C_GPU, lpos=0.3, loff=(0.035, 0.0))
    arrow(ax, (0.50, 0.23), (0.50, 0.31), "read next round", C_DATA, lpos=0.5, loff=(0.055, -0.01))

    # auditor (left)
    box(ax, 0.02, 0.42, 0.23, 0.30, "Auditor  (Codex)", ["reads an evidence bundle", "(≤ 400k chars: cited runs,", " analyses, proposals, past", " locks, full job history)",
                                                          "verdict → AUDIT.md", "PASS / NEEDS-MORE / FAIL"],
        color=C_AUD, fill="#fbf3fb")
    arrow(ax, (0.30, 0.62), (0.25, 0.62), "claim", C_AGENT, loff=(0, 0.008))
    arrow(ax, (0.25, 0.50), (0.30, 0.50), "verdict", C_AUD, loff=(0, 0.008))
    ax.text(0.135, 0.395, "only PASS claims enter RESULTS \"confirmed\"", ha="center", va="top", fontsize=6.3, color=C_AUD, style="italic")

    # datasets (bottom left)
    box(ax, 0.02, 0.06, 0.26, 0.235, "Datasets", [], color=C_DATA)
    rows = [("Stage 1 · search", DS["cub"]), ("Waterbirds → CUB-200", None),
            ("Stage 2 · check", DS["aircraft"]), ("FGVC-Aircraft; auto setup: data,", None),
            ("teacher, gate KD>CE, baselines", None)]
    for i, (a, c) in enumerate(rows):
        y = 0.218 - i * 0.032
        if c:
            ax.add_patch(FancyBboxPatch((0.035, y - 0.011), 0.011, 0.02, boxstyle="round,pad=0.002", fc=c, ec="none"))
        ax.text(0.055, y, a, ha="left", va="center", fontsize=7, fontweight="bold" if c else "normal", color=INK)
    arrow(ax, (0.28, 0.16), (0.40, 0.16), "data", C_DATA, loff=(0, 0.006))

    fig.savefig(HERE / "fig_loop.png", bbox_inches="tight")
    fig.savefig(HERE / "fig_loop.pdf", bbox_inches="tight")


# --------------------------------------------------------------------------- figure 2: the process over time
def kst(s):
    return dt.datetime.fromisoformat(s) + KST


def T(m, d, h, mi=0):
    return dt.datetime(2026, m, d, h, mi)


PHASES = [  # (start, end, label, finding) all KST
    (T(10, 30, 21), T(10, 31, 19, 46), "Waterbirds\ntoken selection",
     "suffdisc@12 > MaskedKD\n+5.4, at 1.49×\nteacher cost"),
    (T(10, 31, 19, 46), T(11, 1, 19, 16), "CUB\ntoken selection",
     "lateroll@29 > MaskedKD\n+1.17 [0.75, 1.58]\nonly at K = 29"),
    (T(11, 1, 19, 16), T(11, 2, 12, 35), "Per-image\nteacher budget",
     "concentrating\nteacher ≈ CE;\nno signal > random"),
    (T(11, 2, 12, 35), T(11, 3, 16, 41), "Aircraft\ntransfer check",
     "lateroll does\nnot transfer\n(−0.14 vs rollout)"),
    (T(11, 3, 16, 41), T(11, 4, 1), "Trust-\nMask", "running"),
]
INCIDENTS = [  # GPU idle gaps found in the job log, with their cause
    (T(11, 1, 4, 37), T(11, 1, 13, 57), "scheduler kept old lock rule\n(fix: re-exec on new code)"),
    (T(11, 1, 18, 27), T(11, 1, 20, 50), "zombie jobs held slots\n(fix: waitpid reaping)"),
    (T(11, 2, 14, 33), T(11, 2, 21, 32), "teacher OOM left a locked file;\nloop paused (fix: drain GPU first)"),
]
HUMAN = [T(11, 1, 14, 4), T(11, 1, 19, 16), T(11, 1, 19, 20), T(11, 1, 23, 40), T(11, 2, 12, 35), T(11, 2, 13, 44),
         T(11, 2, 14, 20), T(11, 2, 20, 54), T(11, 3, 11, 28), T(11, 3, 11, 32), T(11, 3, 15, 54), T(11, 3, 16, 41),
         T(11, 3, 16, 46), T(11, 3, 17, 13), T(11, 3, 17, 17)]
X0, X1 = T(10, 30, 20), T(11, 4, 1)


def fig_timeline():
    jobs = json.loads((HERE / "jobs.json").read_text())
    fig, (a1, a2, a3) = plt.subplots(3, 1, figsize=(7.2, 4.6), sharex=True,
                                     gridspec_kw={"height_ratios": [1.2, 1.2, 0.75], "hspace": 0.42})

    # (a) phases and what each found
    phase_c = ["#9db4c0", "#3d6e8f", "#7a9e7e", "#c97b2a", "#8e3b8e"]
    for (s, e, lab, find), c in zip(PHASES, phase_c):
        a1.add_patch(FancyBboxPatch((plt.matplotlib.dates.date2num(s), 0.62), plt.matplotlib.dates.date2num(e) -
                                    plt.matplotlib.dates.date2num(s), 0.36, boxstyle="square,pad=0", fc=c, ec="white", lw=1.5))
        mid = s + (e - s) / 2
        a1.text(mid, 0.80, lab, ha="center", va="center", fontsize=6.8, color="white", fontweight="bold")
        a1.text(mid, 0.56, find, ha="center", va="top", fontsize=6.3, color=INK, linespacing=1.15)
    a1.set_ylim(0.05, 1)
    a1.set_yticks([])
    a1.spines["left"].set_visible(False)
    a1.set_title("a   Research phases and what each one found (CUB/Aircraft: final tier, seeds 1–3)",
                 loc="left", fontsize=8, fontweight="bold", color=INK)

    # (b) GPU occupancy by dataset (running jobs), from job start/end
    # mean number of running jobs in 15-min bins (time-weighted), stacked by dataset
    order, step = ["waterbirds", "cub", "aircraft"], dt.timedelta(minutes=15)
    bins = [X0 + i * step for i in range(int((X1 - X0) / step) + 1)]
    ys = {d: [0.0] * len(bins) for d in order}
    for j in jobs:
        s, e = kst(j["start"]), kst(j["end"])
        for i, b in enumerate(bins):
            ov = (min(e, b + step) - max(s, b)).total_seconds()
            if ov > 0:
                ys[j["dataset"]][i] += ov / step.total_seconds()
    a2.stackplot(bins, *[ys[d] for d in order], step="post", colors=[DS[d] for d in order],
                 labels=["Waterbirds", "CUB-200", "FGVC-Aircraft"], lw=0)
    for s, e, _ in INCIDENTS:
        a2.axvspan(s, e, color="#d1242f", alpha=0.10, lw=0)
    a2.set_ylim(0, 4.6)
    a2.set_yticks([0, 2, 4])
    a2.set_ylabel("running\njobs", fontsize=7)
    a2.legend(loc="upper left", fontsize=6.3, frameon=False, ncol=3, bbox_to_anchor=(0.0, 1.02))
    n_train = sum(j["kind"] == "train" for j in jobs)
    a2.set_title(f"b   GPU occupancy ({len(jobs)} jobs: {n_train} training, {len(jobs) - n_train} analysis); "
                 "red = GPU idle > 45 min", loc="left", fontsize=8, fontweight="bold", color=INK)

    # (c) incidents and human interventions
    for (s, e, lab), (ha, xa) in zip(INCIDENTS, (("right", "s"), ("left", "e"), ("left", "e"))):
        a3.plot([s, e], [0.62, 0.62], color="#d1242f", lw=3, solid_capstyle="butt")
        x = {"s": e, "e": s, "m": s + (e - s) / 2}[xa]
        a3.text(x, 0.45, lab, ha=ha, va="top", fontsize=5.8, color="#d1242f", linespacing=1.1)
    a3.scatter(HUMAN, [0.95] * len(HUMAN), marker="v", s=14, color=C_HUMAN, zorder=3)
    a3.text(X0 + dt.timedelta(hours=1), 0.95, "human commits", va="center", fontsize=6.3, color=C_HUMAN)
    a3.set_ylim(-0.35, 1.1)
    a3.set_yticks([])
    a3.spines["left"].set_visible(False)
    a3.set_title("c   Incidents (idle causes) and human interventions", loc="left", fontsize=8, fontweight="bold", color=INK)

    a3.set_xlim(X0, X1)
    a3.xaxis.set_major_locator(plt.matplotlib.dates.DayLocator())
    a3.xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%b %d"))
    a3.xaxis.set_minor_locator(plt.matplotlib.dates.HourLocator(byhour=[6, 12, 18]))
    a3.set_xlabel("time (KST)", fontsize=7)
    for ax in (a1, a2, a3):
        ax.tick_params(labelsize=7, width=0.6)
        ax.grid(axis="x", which="major", color=RULE, lw=0.5)
    fig.savefig(HERE / "fig_timeline.png", bbox_inches="tight")
    fig.savefig(HERE / "fig_timeline.pdf", bbox_inches="tight")


if __name__ == "__main__":
    fig_loop()
    fig_timeline()
