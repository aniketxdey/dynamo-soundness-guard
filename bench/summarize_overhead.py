# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""Summarize bench/overhead.py trials: per-workload medians for nightly vs patched.

Usage: python bench/summarize_overhead.py results/overhead
Expects <dir>/{nightly,patched}_<i>.json; writes <dir>/summary.json.
"""

from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

WORKLOADS = ("descriptor_arg", "member_get", "mlp_control")
METRICS = ("guard_check_ns", "compiled_call_ns")


def main(directory: str) -> None:
    d = Path(directory)
    trials = sorted({int(p.stem.split("_")[1]) for p in d.glob("nightly_*.json")})
    rows = []
    for w in WORKLOADS:
        for m in METRICS:
            vals = {
                env: [
                    next(r[m] for r in json.loads((d / f"{env}_{i}.json").read_text())["rows"] if r["workload"] == w)
                    for i in trials
                ]
                for env in ("nightly", "patched")
            }
            row = {"workload": w, "metric": m, **{f"{e}_median": statistics.median(v) for e, v in vals.items()}, **vals}
            rows.append(row)
            print(
                f"{w:<15} {m:<17} nightly {row['nightly_median']:7.0f} ns   patched {row['patched_median']:7.0f} ns"
                f"   delta {row['patched_median'] - row['nightly_median']:+6.0f} ns"
            )
    method = "bench/overhead.py; medians over trials, each trial a median of 15 x 20000 calls"
    out = {"trials": trials, "method": method, "rows": rows}
    (d / "summary.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
