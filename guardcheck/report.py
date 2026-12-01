# AI-assisted: written with Claude Code (Claude Opus 5.5).
"""Render observations as a terminal table, Markdown, or a kind x channel matrix."""

from __future__ import annotations

import collections
from typing import Any, Iterable

from .oracle import Observation, Verdict

SHORT = {
    Verdict.STALE: "STALE",
    Verdict.ERROR: "err",
    Verdict.VACUOUS: "vac",
    Verdict.GRAPH_BREAK: "gb",
    Verdict.RECOMPILED: "ok",
    Verdict.RUNTIME: "rt",
}


def matrix(observations: Iterable[Observation], channels: list[str]) -> str:
    """One row per case, one column per channel, short verdicts in cells."""
    rows: dict[str, dict[str, Observation]] = collections.OrderedDict()
    for o in observations:
        rows.setdefault(o.case, {})[o.channel] = o
    width = max([len(c) for c in rows] + [4])
    head = f"{'case':<{width}}  " + "  ".join(f"{c[:12]:<12}" for c in channels)
    lines = [head, "-" * len(head)]
    for case, by_channel in rows.items():
        cells = []
        for ch in channels:
            o = by_channel.get(ch)
            cells.append(f"{SHORT[o.verdict] if o else '':<12}")
        lines.append(f"{case:<{width}}  " + "  ".join(cells))
    return "\n".join(lines)


def summary(observations: list[Observation]) -> dict[str, Any]:
    by_verdict = collections.Counter(o.verdict.value for o in observations)
    stale_cases = sorted({o.case for o in observations if o.verdict is Verdict.STALE})
    known = {o.case: o.note for o in observations if o.verdict is Verdict.STALE and o.note}
    stale_by_kind = collections.Counter(o.kind for o in observations if o.verdict is Verdict.STALE)
    channel_consistent = _channel_consistency(observations)
    return {
        "runs": len(observations),
        "cases": len({o.case for o in observations}),
        "by_verdict": dict(by_verdict),
        "stale_cases": stale_cases,
        "stale_cases_with_known_cause": known,
        "stale_cases_unexplained": [c for c in stale_cases if c not in known],
        "stale_runs_by_kind": dict(stale_by_kind),
        "cases_with_channel_dependent_staleness": channel_consistent,
    }


def _channel_consistency(observations: list[Observation]) -> list[str]:
    """Cases where some channels are STALE and others are sound."""
    by_case: dict[str, set[bool]] = collections.defaultdict(set)
    for o in observations:
        if o.verdict in (Verdict.VACUOUS, Verdict.ERROR):
            continue
        by_case[o.case].add(o.verdict is Verdict.STALE)
    return sorted(c for c, s in by_case.items() if len(s) > 1)


def markdown(observations: list[Observation], channels: list[str], env: dict[str, Any]) -> str:
    out = ["# guardcheck report", ""]
    out += [f"- `{k}`: `{v}`" for k, v in env.items()]
    s = summary(observations)
    out += ["", f"{s['runs']} runs over {s['cases']} cases.", ""]
    out += ["| verdict | runs |", "|---|---|"]
    out += [f"| {k} | {v} |" for k, v in sorted(s["by_verdict"].items())]
    out += [
        "",
        "Legend: STALE = wrong result (missing guard), ok = recompiled on a guard failure, "
        "rt = one entry serves both values at run time, gb = graph break, vac = vacuous pair, err = error.",
        "",
        "| case | " + " | ".join(channels) + " |",
        "|---|" + "---|" * len(channels),
    ]
    rows: dict[str, dict[str, Observation]] = collections.OrderedDict()
    for o in observations:
        rows.setdefault(o.case, {})[o.channel] = o
    for case, by_channel in rows.items():
        cells = [SHORT[by_channel[c].verdict] if c in by_channel else "" for c in channels]
        cells = [f"**{c}**" if c == "STALE" else c for c in cells]
        out.append(f"| `{case}` | " + " | ".join(cells) + " |")
    stale = [o for o in observations if o.verdict is Verdict.STALE]
    if stale:
        out += ["", "## Stale results", ""]
        for o in stale:
            note = f" ({o.note})" if o.note else ""
            out.append(
                f"- `{o.case}` via `{o.channel}`: expected `{o.expected[1]}`, got `{o.got[1]}`; "
                f"guards on the value: {', '.join(o.value_guards) or 'none'}{note}"
            )
    return "\n".join(out) + "\n"


def explain(o: Observation) -> str:
    lines = [
        f"case      {o.case}",
        f"channel   {o.channel}",
        f"verdict   {o.verdict.value}" + (f"  ({o.note})" if o.note else ""),
        f"decision  call with b -> {o.decision}",
        f"frames    after each call: {o.frames_after_each_call}",
        f"breaks    {o.graph_breaks}",
        "guards on the delivered value:",
        *(f"  {g}" for g in o.value_guards or ["(none)"]),
        "guard failures that caused recompiles:",
        *(f"  {r}" for r in o.recompile_reasons or ["(none)"]),
        "expected (eager)  : " + " | ".join(o.expected),
        "got (compiled)    : " + " | ".join(o.got),
    ]
    if o.error:
        lines.append(f"error     {o.error}")
    return "\n".join(lines)


def diff(before: dict[str, Any], after: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    """Compare two ``run --json`` files run by run.

    A case is *fixed* when it was STALE before and sound after, and *broken*
    when it is STALE after and was anything else before, including an ERROR: a
    crash that becomes a silent wrong answer is a regression too. A run is a
    *spurious recompile* when it was RUNTIME before (one entry was correct for
    both values) and RECOMPILED after.
    """
    key = lambda o: (o["case"], o["channel"])  # noqa: E731
    b = {key(o): o for o in before["observations"]}
    a = {key(o): o for o in after["observations"]}
    sound = {v.value for v in Verdict if v.is_sound}
    transitions: collections.Counter[tuple[str, str]] = collections.Counter()
    fixed: dict[str, set[str]] = collections.defaultdict(set)
    broken: dict[str, set[str]] = collections.defaultdict(set)
    spurious = []
    for k in sorted(set(a) & set(b)):
        vb, va = b[k]["verdict"], a[k]["verdict"]
        transitions[(vb, va)] += 1
        if vb == "STALE" and va in sound:
            fixed[k[0]].add(k[1])
        if vb != "STALE" and va == "STALE":
            broken[k[0]].add(k[1])
        if vb == "RUNTIME" and va == "RECOMPILED":
            spurious.append(k)
    frames = lambda d: sum(o["frames_after_each_call"][-1] for o in d["observations"] if o["frames_after_each_call"])  # noqa: E731
    stats = {
        "before": before["env"]["torch"],
        "after": after["env"]["torch"],
        "transitions": {f"{x}->{y}": n for (x, y), n in sorted(transitions.items())},
        "fixed_cases": sorted(fixed),
        "broken_cases": sorted(broken),
        "spurious_recompiles": [f"{c}/{ch}" for c, ch in spurious],
        "total_frames_before": frames(before),
        "total_frames_after": frames(after),
    }
    lines = [f"before: {before['env']}", f"after:  {after['env']}", "", "verdict transitions (before -> after):"]
    lines += [f"  {x:>11} -> {y:<11} {n}" for (x, y), n in sorted(transitions.items()) if x != y]
    lines += ["", f"fixed ({len(fixed)} cases):"]
    lines += [f"  {c}  [{len(chs)} channels]" for c, chs in sorted(fixed.items())]
    lines += ["", f"broken ({len(broken)} cases):"] + [f"  {c}" for c in sorted(broken)]
    lines += [
        "",
        f"spurious recompiles: {len(spurious)}",
        f"compiled frames over the whole matrix: {stats['total_frames_before']} -> {stats['total_frames_after']}",
    ]
    return "\n".join(lines), stats
