# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""Cost of the added descriptor guards.

For each workload, compile once and then measure, on the cache-hit path:

* guard evaluation alone: ``guard_manager.check(f_locals)`` on the cache entry,
* a full compiled call (guard evaluation plus running the graph),
* the number of guards in the entry's guard tree.

Workloads:
  descriptor_arg   fn(x, d) reads d.__name__; d is a getset descriptor
  member_get       fn(x, d) reads d.__get__(holder); d is a member descriptor
  mlp_control      a 3-layer MLP; no descriptors, so the fix must not change it

Usage: python bench/overhead.py [--json out.json]
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
import warnings
from pathlib import Path

import torch
import torch.nn as nn
from torch._dynamo.eval_frame import _debug_get_cache_entry_list

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from guardcheck.env import fingerprint  # noqa: E402

warnings.filterwarnings("ignore")
REPEATS, INNER = 15, 20000


class Holder:
    __slots__ = ("first", "second")


HOLDER = Holder()
HOLDER.first, HOLDER.second = 3.0, 7.0


def _per_call_ns(f) -> float:
    samples = []
    for _ in range(REPEATS):
        t0 = time.perf_counter_ns()
        for _ in range(INNER):
            f()
        samples.append((time.perf_counter_ns() - t0) / INNER)
    return statistics.median(samples)


def measure(name: str, fn, args: tuple, f_locals: dict) -> dict:
    """``args`` calls ``fn``; ``f_locals`` is its frame (arguments plus free variables)."""
    torch._dynamo.reset()
    compiled = torch.compile(fn, backend="eager")
    compiled(*args)
    entries = _debug_get_cache_entry_list(fn.__code__)
    gm = entries[0].guard_manager
    if not gm.check(f_locals):
        raise RuntimeError(f"{name}: guards fail on the inputs they were built for")
    tree = str(gm)
    return {
        "workload": name,
        "guard_check_ns": _per_call_ns(lambda: gm.check(f_locals)),
        "compiled_call_ns": _per_call_ns(lambda: compiled(*args)),
        "eager_call_ns": _per_call_ns(lambda: fn(*args)),
        "guard_lines": tree.count("\n+- ") + tree.count("| +- "),
        "id_match_guards": tree.count("ID_MATCH"),
    }


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--json")
    args = p.parse_args()
    x = torch.ones(8)

    def descriptor_arg(x, d):
        return x + 1, d.__name__

    def member_get(x, d):
        return x * d.__get__(HOLDER)

    mlp = nn.Sequential(nn.Linear(8, 16), nn.ReLU(), nn.Linear(16, 16), nn.ReLU(), nn.Linear(16, 4))

    def mlp_control(x):
        return mlp(x)

    env = fingerprint()
    rows = [
        measure("descriptor_arg", descriptor_arg, (x, torch.Tensor.shape), {"x": x, "d": torch.Tensor.shape}),
        measure("member_get", member_get, (x, Holder.first), {"x": x, "d": Holder.first}),
        measure("mlp_control", mlp_control, (x,), {"x": x, "mlp": mlp}),
    ]
    print(f"torch {env['torch']}  getset/member guarded: {env['guards_getset_member_descriptors']}")
    print(f"{'workload':<16}{'guard check':>14}{'compiled call':>16}{'eager call':>13}{'ID_MATCH':>10}")
    for r in rows:
        print(
            f"{r['workload']:<16}{r['guard_check_ns']:>11.0f} ns{r['compiled_call_ns']:>13.0f} ns"
            f"{r['eager_call_ns']:>10.0f} ns{r['id_match_guards']:>10}"
        )
    if args.json:
        with open(args.json, "w") as f:
            json.dump({"env": env, "repeats": REPEATS, "inner": INNER, "rows": rows}, f, indent=1)


if __name__ == "__main__":
    main()
