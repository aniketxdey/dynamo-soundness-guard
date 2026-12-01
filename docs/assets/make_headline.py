# AI-assisted: written with Claude Code (Claude Opus 5.5).
"""Render the README headline chart from the committed guardcheck results.

Reads results/guardcheck/{stable,nightly,patched}.json and writes
docs/assets/headline.png: the number of cases whose compiled output differs
from eager execution, per object kind, on each build.

Run from the repository root (needs matplotlib, not part of the project's
environments):  python3 docs/assets/make_headline.py
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.transforms import blended_transform_factory  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
BUILDS = [
    ("stable", "PyTorch 2.15.0"),
    ("nightly", "Nightly 2026-11-28"),
    ("patched", "Nightly with Fix"),
]
# Validated categorical slots 1-3 (blue, orange, aqua); text stays in neutral ink.
COLORS = ["#2a78d6", "#eb6834", "#1baf7a"]
SURFACE, INK, INK_2, INK_3, GRID = "#ffffff", "#111111", "#4a4a47", "#7a7975", "#e6e5e1"

# (label, example shown under it, object kinds in the group); None = every other kind
GROUPS = [
    ("Member Descriptor", r"$\mathtt{\_\_slots\_\_}$ fields", {"member_descriptor"}),
    ("Getset Descriptor", r"$\mathtt{Tensor{.}shape}$", {"getset_descriptor"}),
    ("Wrapper Descriptor", r"$\mathtt{int{.}\_\_add\_\_}$", {"wrapper_descriptor"}),
    ("Method Descriptor", r"$\mathtt{Tensor{.}add}$, issue #197811", {"method_descriptor"}),
    ("Other Descriptors", "classmethod, method-wrapper", {"classmethod_descriptor", "method-wrapper"}),
    ("Cross-Source Identity", "issue #196173, out of scope", {"property", "tuplegetter", "user_object"}),
    ("All Other Kinds", "functions, builtins, closures", None),
]


def _register_collection(path: str) -> bool:
    """Register every face of a macOS .ttc font collection with matplotlib.

    matplotlib only reads the first face of a .ttc, so bold and medium weights
    of Helvetica Neue and Menlo are invisible to it. fontTools (a matplotlib
    dependency) splits the collection into temporary .ttf files.
    """
    import tempfile

    from fontTools.ttLib import TTCollection
    from matplotlib import font_manager

    if not Path(path).exists():
        return False
    tmp = Path(tempfile.mkdtemp(prefix="headline-fonts-"))
    for i, face in enumerate(TTCollection(path).fonts):
        out = tmp / f"face{i}.ttf"
        face.save(out)
        font_manager.fontManager.addfont(str(out))
    return True


SANS = "Helvetica Neue" if _register_collection("/System/Library/Fonts/HelveticaNeue.ttc") else "DejaVu Sans"
MONO = "Menlo" if _register_collection("/System/Library/Fonts/Menlo.ttc") else "DejaVu Sans Mono"


def stale_cases(build: str) -> dict[str, set[str]]:
    obs = json.loads((ROOT / f"results/guardcheck/{build}.json").read_text())["observations"]
    out: dict[str, set[str]] = {}
    for o in obs:
        if o["verdict"] == "STALE":
            out.setdefault(o["kind"], set()).add(o["case"])
    return out


def main() -> None:
    named = set().union(*(k for *_, k in GROUPS if k))
    counts = []
    for build, _ in BUILDS:
        stale = stale_cases(build)
        counts.append(
            [sum(len(v) for k, v in stale.items() if (k in kinds if kinds else k not in named)) for *_, kinds in GROUPS]
        )
    totals = [sum(r) for r in counts]

    plt.rcParams.update(
        {
            "font.family": SANS,
            "mathtext.fontset": "custom",
            "mathtext.rm": SANS,
            "mathtext.it": f"{SANS}:italic",
            "mathtext.bf": f"{SANS}:bold",
            "mathtext.tt": MONO,
            "font.size": 12,
            "axes.linewidth": 0.8,
        }
    )
    fig, ax = plt.subplots(figsize=(10, 5.4), dpi=150, facecolor=SURFACE)
    fig.subplots_adjust(left=0.235, right=0.975, top=0.83, bottom=0.12)
    ax.set_facecolor(SURFACE)

    n, h, gap = len(GROUPS), 0.24, 0.025
    for b, ((_, label), color) in enumerate(zip(BUILDS, COLORS, strict=True)):
        ys = [g + (b - 1) * (h + gap) for g in range(n)]
        bars = ax.barh(ys, counts[b], height=h, color=color, linewidth=0, label=f"{label} ({totals[b]})", zorder=3)
        for bar, v in zip(bars, counts[b], strict=True):
            if v:
                ax.text(v + 0.12, bar.get_y() + h / 2, str(v), va="center", fontsize=10.5, color=INK_2)

    # Two-line category labels: the kind in ink, an example in muted ink below it.
    to_label = blended_transform_factory(ax.transAxes, ax.transData)
    for g, (label, example, _) in enumerate(GROUPS):
        ax.text(-0.015, g, label, transform=to_label, ha="right", va="bottom", fontsize=12.5, color=INK)
        ax.text(-0.015, g + 0.04, example, transform=to_label, ha="right", va="top", fontsize=10.5, color=INK_3)
    ax.set_yticks(range(n), [""] * n)
    ax.set_ylim(n - 0.5, -0.55)

    ax.set_xlim(0, 14)
    ax.set_xticks(range(0, 15, 2))
    ax.set_xlabel("Cases with Incorrect Compiled Output", color=INK_2, fontsize=12)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8, zorder=0)
    ax.tick_params(axis="x", colors=INK_2, direction="out", length=3, width=0.8, labelsize=11)
    ax.tick_params(axis="y", length=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(INK_3)

    leg = ax.legend(
        loc="lower right",
        title="Build (Total Cases)",
        fontsize=11,
        title_fontsize=11,
        frameon=True,
        edgecolor=GRID,
        fancybox=False,
        borderpad=0.7,
        handlelength=1.4,
        alignment="left",
    )
    leg.get_frame().set_linewidth(0.8)
    leg.get_title().set_color(INK_2)
    for t in leg.get_texts():
        t.set_color(INK)

    fig.text(
        0.015,
        0.955,
        "Incorrect torch.compile Results by Object Kind",
        ha="left",
        va="top",
        fontsize=17,
        fontweight="bold",
        color=INK,
    )
    fig.text(
        0.015,
        0.895,
        "Number of guardcheck cases (of 82) whose compiled output differs from eager execution",
        ha="left",
        va="top",
        fontsize=12,
        color=INK_2,
    )
    out = ROOT / "docs/assets/headline.png"
    fig.savefig(out, facecolor=SURFACE)
    print(f"wrote {out.relative_to(ROOT)}; totals {dict(zip([b for b, _ in BUILDS], totals, strict=True))}")


if __name__ == "__main__":
    main()
