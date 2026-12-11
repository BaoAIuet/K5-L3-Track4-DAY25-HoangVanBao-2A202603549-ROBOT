"""Figures for the Day 25 Robot report, drawn only from ``results/*.csv``.

Run from ``src/robot/``:  python figures/plot.py
Writes ``figures/phase_heatmap.png`` and ``figures/matrix.png``.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402
from matplotlib.patches import Patch, Rectangle  # noqa: E402

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "results"

TEXT, TEXT2, GRID = "#191919", "#666666", "#e3e3e3"
# sequential blue ramp (0/5 light -> 5/5 dark), one hue
SEQ = ["#f4f8fd", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#1b64be"]
# categorical slots in fixed order: blue, orange, aqua, yellow
PLANNER_COLOR = {"astar": "#257de0", "astar_smooth": "#f47230", "rrtstar": "#00b894", "rrtstar_smooth": "#f2a600"}
PLANNER_NAME = {"astar": "A*", "astar_smooth": "A* + làm mượt", "rrtstar": "RRT*", "rrtstar_smooth": "RRT* + làm mượt"}

plt.rcParams.update({"font.size": 9, "axes.edgecolor": TEXT2, "axes.labelcolor": TEXT, "xtick.color": TEXT2,
                     "ytick.color": TEXT2, "axes.titlesize": 10, "axes.titleweight": "bold"})


def read(name):
    with open(RES / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def phase_heatmap():
    rows = read("phase")
    widths = sorted({float(r["width"]) for r in rows})
    lds = sorted({float(r["lookahead"]) for r in rows})
    chosen = {}
    for r in rows:
        if r["split"] == "eval":
            chosen[float(r["width"])] = float(r["lookahead"])
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.0), sharey=True, constrained_layout=True)
    panels = (("centerline", "Bám tâm hành lang (TN B)"), ("astar", "Bám đường A* (bonus --astar)"))
    for ax, (src, title) in zip(axes, panels):
        ok = defaultdict(int)
        for r in rows:
            if r["split"] == "tuning" and r["path_source"] == src:
                ok[(float(r["width"]), float(r["lookahead"]))] += int(r["success"])
        grid = [[ok[(W, ld)] for ld in lds] for W in widths]
        ax.imshow(grid, cmap=ListedColormap(SEQ), vmin=-0.5, vmax=5.5, origin="lower", aspect="auto")
        for i, W in enumerate(widths):
            for j, ld in enumerate(lds):
                v = grid[i][j]
                ax.text(j, i, f"{v}/5", ha="center", va="center", fontsize=8,
                        color="#ffffff" if v >= 4 else TEXT)
        if src == "centerline":
            for i, W in enumerate(widths):
                j = lds.index(chosen[W])
                ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, ec=TEXT, lw=1.8))
            xs = [w for w in widths]
            ax.plot([(w - 0.2 - lds[0]) / (lds[1] - lds[0]) + 0.5 for w in xs], range(len(xs)), ls="--",
                    color="#ec4647", lw=1.5)
        ax.set_xticks(range(len(lds)), [f"{x:.1f}" for x in lds])
        ax.set_yticks(range(len(widths)), [f"{x:.1f}" for x in widths])
        ax.set_xlabel("Khoảng nhìn trước l_d (m)")
        ax.set_title(title, color=TEXT, loc="left")
        for s in ax.spines.values():
            s.set_visible(False)
    axes[0].set_ylabel("Bề rộng hành lang W (m)")
    handles = [Patch(fc=SEQ[k], ec=GRID, label=f"{k}/5") for k in range(6)]
    handles += [Patch(fc="none", ec=TEXT, lw=1.8, label="l_d chọn trên tuning"),
                plt.Line2D([], [], color="#ec4647", ls="--", lw=1.5, label="ranh giới giữa l_d = W − 0,2 và l_d = W")]
    fig.legend(handles=handles, loc="outside lower center", ncol=8, frameon=False, fontsize=8,
               title="Số lượt tới đích trên 5 seed tuning, v_ref = 0,6 m/s", title_fontsize=8)
    fig.savefig(HERE / "phase_heatmap.png", dpi=130)
    plt.close(fig)


def matrix():
    rows = [r for r in read("matrix") if r["split"] == "tuning"]
    planners = list(PLANNER_COLOR)
    lds = sorted({float(r["lookahead"]) for r in rows})
    succ, clr = defaultdict(int), defaultdict(lambda: 9.0)
    for r in rows:
        k = (r["planner"], float(r["lookahead"]))
        succ[k] += int(r["success"])
        clr[k] = min(clr[k], float(r["min_clearance"]))
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.6), constrained_layout=True)
    bw = 0.19
    for p_i, p in enumerate(planners):
        xs = [j + (p_i - 1.5) * (bw + 0.01) for j in range(len(lds))]
        axes[0].bar(xs, [succ[(p, ld)] for ld in lds], bw, color=PLANNER_COLOR[p], label=PLANNER_NAME[p], zorder=2)
        axes[1].bar(xs, [100 * clr[(p, ld)] for ld in lds], bw, color=PLANNER_COLOR[p], zorder=2)
    axes[0].set_ylabel("Số lượt tới đích (trên 5)")
    axes[0].set_ylim(0, 5.4)
    axes[0].set_title("Tỉ lệ tới đích", color=TEXT, loc="left")
    axes[1].set_ylabel("Khoảng hở nhỏ nhất (cm)")
    axes[1].axhline(0, color=TEXT, lw=1)
    axes[1].axhline(5, color=TEXT2, lw=1, ls=":")
    axes[1].text(len(lds) - 0.5, 5.6, "biên làm phồng 5 cm", ha="right", va="bottom", fontsize=8, color=TEXT2)
    axes[1].text(-0.45, -0.4, "< 0: va chạm", ha="left", va="top", fontsize=8, color=TEXT2)
    axes[1].set_title("Khoảng hở nhỏ nhất qua 5 seed (thấp nhất)", color=TEXT, loc="left")
    for ax in axes:
        ax.set_xticks(range(len(lds)), [f"{x:.1f}" for x in lds])
        ax.set_xlabel("Khoảng nhìn trước l_d (m)")
        ax.grid(axis="y", color=GRID, zorder=0)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    fig.legend(loc="outside lower center", ncol=4, frameon=False,
               title="TN A · 5 seed tuning, v_ref = 0,6 m/s", title_fontsize=8)
    fig.savefig(HERE / "matrix.png", dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    phase_heatmap()
    matrix()
    print("wrote", HERE / "phase_heatmap.png", "and", HERE / "matrix.png")
