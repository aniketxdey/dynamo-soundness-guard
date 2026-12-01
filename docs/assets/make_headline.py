# AI-assisted: written with Claude Code (Claude Opus 5.5).
"""Render the README headline chart from the committed guardcheck results.

Reads results/guardcheck/{stable,nightly,patched}.json and writes
docs/assets/headline.png: the number of cases where torch.compile returned a
wrong answer, per object kind, on each build.

Run from the repository root (needs matplotlib, not part of the project's
environments):  python3 docs/assets/make_headline.py
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
BUILDS = [
    ("stable", "PyTorch 2.15.0"),
    ("nightly", "Nightly 2026-11-28"),
    ("patched", "Nightly with Fix"),
]
# Validated categorical slots 1-3 (blue, orange, aqua); text stays in neutral ink.
COLORS = ["#2a78d6", "#eb6834", "#1baf7a"]
SURFACE, INK, INK_2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"

GROUPS = [
    ("Member Descriptor\n(__slots__ fields)", {"member_descriptor"}),
    ("Getset Descriptor\n(Tensor.shape)", {"getset_descriptor"}),
    ("Wrapper Descriptor\n(int.__add__)", {"wrapper_descriptor"}),
    ("Method Descriptor\n(Tensor.add, Issue #197811)", {"method_descriptor"}),
    ("Other Descriptors\n(classmethod, method-wrapper)", {"classmethod_descriptor", "method-wrapper"}),
    ("Cross-Source Identity\n(Issue #196173)", {"property", "tuplegetter", "user_object"}),
    ("All Other Kinds", None),
]


def stale_cases(build: str) -> dict[str, set[str]]:
    obs = json.loads((ROOT / f"results/guardcheck/{build}.json").read_text())["observations"]
    out: dict[str, set[str]] = {}
    for o in obs:
        if o["verdict"] == "STALE":
            out.setdefault(o["kind"], set()).add(o["case"])
    return out


def main() -> None:
    named = set().union(*(k for _, k in GROUPS if k))
    counts = []
    for build, _ in BUILDS:
        stale = stale_cases(build)
        row = []
        for _, kinds in GROUPS:
            row.append(sum(len(v) for k, v in stale.items() if (k in kinds if kinds else k not in named)))
        counts.append(row)
    totals = [sum(r) for r in counts]

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
    fig, ax = plt.subplots(figsize=(11, 5.6), dpi=130, facecolor=SURFACE)
    ax.set_facecolor(SURFACE)
    n, h = len(GROUPS), 0.26
    for b, ((_, label), color) in enumerate(zip(BUILDS, COLORS, strict=True)):
        ys = [g + (b - 1) * (h + 0.02) for g in range(n)]
        bars = ax.barh(ys, counts[b], height=h, color=color, label=f"{label} ({totals[b]})", zorder=3)
        for bar, v in zip(bars, counts[b], strict=True):
            ax.text(bar.get_width() + 0.15, bar.get_y() + h / 2, str(v), va="center", fontsize=9, color=INK_2)
    ax.set_yticks(range(n), [g for g, _ in GROUPS], color=INK, fontsize=10)
    ax.invert_yaxis()
    ax.set_xlabel("Cases with Incorrect Compiled Output", color=INK_2)
    ax.xaxis.grid(True, color=GRID, zorder=0)
    ax.tick_params(axis="x", colors=INK_2)
    ax.tick_params(axis="y", length=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    leg = ax.legend(loc="lower right", frameon=False, fontsize=10, labelcolor=INK, title="Build (Total Cases)", alignment="left")
    leg.get_title().set_color(INK_2)
    fig.suptitle(
        "Incorrect torch.compile Results by Object Kind", x=0.015, ha="left", fontsize=14, color=INK
    )
    fig.text(
        0.015,
        0.905,
        "guardcheck: 82 cases, each delivered through 7 channels. CPU, eager backend.",
        ha="left",
        fontsize=10,
        color=INK_2,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    out = ROOT / "docs/assets/headline.png"
    fig.savefig(out, facecolor=SURFACE)
    print(f"wrote {out.relative_to(ROOT)}; totals {dict(zip([b for b, _ in BUILDS], totals, strict=True))}")


if __name__ == "__main__":
    main()
