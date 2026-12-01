# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""Command-line interface.

    python -m guardcheck list                       # cases and channels
    python -m guardcheck run [--kind K] [--channel C] [--json out.json] [--markdown out.md]
    python -m guardcheck explain CASE [--channel C] # guards and recompile reasons for one run
    python -m guardcheck env                        # torch version and which fixes are present
    python -m guardcheck diff BEFORE.json AFTER.json # which cases a build fixed or broke

``run`` exits with status 1 when any run is STALE, so it can gate CI.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import sys
import warnings

from . import report
from .cases import CASES, CASES_BY_ID
from .channels import CHANNELS
from .env import fingerprint
from .oracle import Verdict, check


def _select(patterns: list[str] | None, kinds: list[str] | None) -> list:
    cases = CASES
    if kinds:
        cases = [c for c in cases if c.kind in kinds]
    if patterns:
        cases = [c for c in cases if any(fnmatch.fnmatch(c.id, p) for p in patterns)]
    return cases


def main(argv: list[str] | None = None) -> int:
    warnings.filterwarnings("ignore")
    p = argparse.ArgumentParser(
        prog="guardcheck", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    sub.add_parser("env")
    r = sub.add_parser("run")
    r.add_argument("--case", action="append", help="glob over case ids; repeatable")
    r.add_argument("--kind", action="append", help="object kind; repeatable")
    r.add_argument("--channel", action="append", choices=list(CHANNELS), help="repeatable; default all")
    r.add_argument("--json", help="write observations and environment to this file")
    r.add_argument("--markdown", help="write a Markdown report to this file")
    r.add_argument("--quiet", action="store_true")
    e = sub.add_parser("explain")
    e.add_argument("case", choices=sorted(CASES_BY_ID), metavar="CASE")
    e.add_argument("--channel", default="arg", choices=list(CHANNELS))
    d = sub.add_parser("diff")
    d.add_argument("before")
    d.add_argument("after")
    d.add_argument("--json", help="write the comparison to this file")
    args = p.parse_args(argv)

    if args.cmd == "list":
        for c in CASES:
            print(f"{c.id:<45} {c.kind:<24} {c.use_site}")
        print(f"\n{len(CASES)} cases; channels: {', '.join(CHANNELS)}")
        return 0
    if args.cmd == "env":
        print(json.dumps(fingerprint(), indent=2))
        return 0
    if args.cmd == "diff":
        with open(args.before) as fb, open(args.after) as fa:
            text, stats = report.diff(json.load(fb), json.load(fa))
        print(text)
        if args.json:
            with open(args.json, "w") as f:
                json.dump(stats, f, indent=1)
        return 1 if stats["broken_cases"] else 0
    if args.cmd == "explain":
        print(report.explain(check(CASES_BY_ID[args.case], args.channel)))
        return 0

    env = fingerprint()
    channels = args.channel or list(CHANNELS)
    cases = _select(args.case, args.kind)
    observations = []
    for i, case in enumerate(cases, 1):
        for ch in channels:
            observations.append(check(case, ch))
        if not args.quiet:
            print(f"\r[{i}/{len(cases)}] {case.id:<60}", end="", file=sys.stderr, flush=True)
    if not args.quiet:
        print(file=sys.stderr)
    print(json.dumps(env))
    print(report.matrix(observations, channels))
    s = report.summary(observations)
    print(json.dumps(s, indent=1))
    if args.json:
        with open(args.json, "w") as f:
            json.dump({"env": env, "summary": s, "observations": [o.to_json() for o in observations]}, f, indent=1)
    if args.markdown:
        with open(args.markdown, "w") as f:
            f.write(report.markdown(observations, channels, env))
    return 1 if any(o.verdict is Verdict.STALE for o in observations) else 0


if __name__ == "__main__":
    sys.exit(main())
