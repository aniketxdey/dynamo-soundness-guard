# AI-assisted: written with Claude Code (Claude Opus 5.5).
"""The differential oracle.

For a case (a, b, body) and a channel, run the sequence a, b, a eagerly and
then compiled, and compare. The compiled run uses ``backend="eager"`` through
a counting backend, so graph capture is isolated from code generation, and it
records three things Dynamo already exposes:

* the guards each compiled frame installed (``guard_export_fn``),
* the guard that failed before each recompile (``guard_fail_fn``),
* graph breaks (``torch._dynamo.utils.counters["graph_break"]``).

Verdicts, from worst to best:

STALE       a compiled result differs from eager: a cache entry was reused
            although it computes a different answer. This is a missing guard.
ERROR       eager or compiled raised.
VACUOUS     eager gives equal results for a and b, so the pair cannot show
            staleness. Not a finding either way.
GRAPH_BREAK correct, but Dynamo fell back to Python for part of the frame.
RECOMPILED  correct; the call with b compiled a new frame because a guard
            failed (``recompile_reasons`` says which).
RUNTIME     correct with no recompile and no graph break: the compiled code
            reads the value at run time, so one entry serves both.
"""

from __future__ import annotations

import dataclasses
import enum
from typing import Any

import torch
import torch._dynamo
import torch._dynamo.testing
import torch._dynamo.utils

from .cases import Case
from .channels import CHANNELS


class Verdict(str, enum.Enum):
    STALE = "STALE"
    ERROR = "ERROR"
    VACUOUS = "VACUOUS"
    GRAPH_BREAK = "GRAPH_BREAK"
    RECOMPILED = "RECOMPILED"
    RUNTIME = "RUNTIME"

    @property
    def is_finding(self) -> bool:
        return self is Verdict.STALE

    @property
    def is_sound(self) -> bool:
        return self in (Verdict.GRAPH_BREAK, Verdict.RECOMPILED, Verdict.RUNTIME)


@dataclasses.dataclass
class Observation:
    case: str
    kind: str
    use_site: str
    channel: str
    verdict: Verdict
    frames_after_each_call: list[int] = dataclasses.field(default_factory=list)
    graph_breaks: int = 0
    value_guards: list[str] = dataclasses.field(default_factory=list)
    recompile_reasons: list[str] = dataclasses.field(default_factory=list)
    expected: list[str] = dataclasses.field(default_factory=list)
    got: list[str] = dataclasses.field(default_factory=list)
    error: str = ""
    note: str = ""

    @property
    def decision(self) -> str:
        """How Dynamo handled the call with b: reuse, recompile, or fallback."""
        if len(self.frames_after_each_call) < 2:
            return "-"
        grew = self.frames_after_each_call[1] > self.frames_after_each_call[0]
        if self.graph_breaks:
            return "graph break"
        return "recompile" if grew else "reuse"

    def to_json(self) -> dict[str, Any]:
        d = dataclasses.asdict(self)
        d["verdict"] = self.verdict.value
        d["decision"] = self.decision
        return d


def normalize(v: Any) -> str:
    """A stable, comparable rendering of a result."""
    if isinstance(v, torch.Tensor):
        return f"T{tuple(v.shape)}{v.dtype}{v.detach().reshape(-1).tolist()}"
    if isinstance(v, (tuple, list)):
        return "(" + ", ".join(normalize(i) for i in v) + ")"
    if isinstance(v, torch.Size):
        return f"Size{tuple(v)}"
    return repr(v)


def _guard_label(guard: Any) -> str:
    fn = guard.create_fn
    fn = getattr(fn, "func", fn)
    return f"{getattr(fn, '__name__', str(fn))}({guard.name})"


def _sequence(case: Case) -> tuple[Any, Any, Any]:
    return (case.a, case.b, case.a)


def check(case: Case, channel_name: str) -> Observation:
    """Run one case through one channel and classify the result."""
    obs = Observation(case.id, case.kind, case.use_site, channel_name, Verdict.ERROR, note=case.note)
    channel_cls = CHANNELS[channel_name]

    try:
        eager_channel = channel_cls(case.body)
        for v in _sequence(case):
            if case.reset:
                case.reset()
            obs.expected.append(normalize(eager_channel.invoke(v, lambda f: f)))
    except Exception as e:  # noqa: BLE001 - any failure is reported, not raised
        obs.error = f"eager: {type(e).__name__}: {str(e).strip().splitlines()[0][:200] if str(e).strip() else ''}"
        return obs

    torch._dynamo.reset()
    torch._dynamo.utils.counters.clear()
    counter = torch._dynamo.testing.CompileCounter()
    guards: list[str] = []
    reasons: list[str] = []
    markers = channel_cls.source_markers

    def export(guard_set: Any) -> None:
        for g in guard_set:
            if any(m in g.name for m in markers):
                label = _guard_label(g)
                if label not in guards:
                    guards.append(label)

    def fail(guard_fail: Any) -> None:
        reason = str(guard_fail.reason).strip().splitlines()
        reasons.append(reason[0] if reason else "")

    ctx = torch._dynamo.optimize(counter, guard_export_fn=export, guard_fail_fn=fail)
    compiled_channel = channel_cls(case.body)
    try:
        for v in _sequence(case):
            if case.reset:
                case.reset()
            obs.got.append(normalize(compiled_channel.invoke(v, ctx)))
            obs.frames_after_each_call.append(counter.frame_count)
    except Exception as e:  # noqa: BLE001
        msg = str(e).strip().splitlines()[0][:200] if str(e).strip() else ""
        obs.error = f"compiled: {type(e).__name__}: {msg}"
        return obs
    finally:
        obs.graph_breaks = sum(torch._dynamo.utils.counters["graph_break"].values())
        obs.value_guards = guards
        obs.recompile_reasons = reasons
        torch._dynamo.reset()
        if case.reset:
            case.reset()

    obs.verdict = classify(obs)
    return obs


def classify(obs: Observation) -> Verdict:
    """Verdict for a completed run (eager and compiled both returned)."""
    if obs.expected[0] == obs.expected[1]:
        return Verdict.VACUOUS
    if obs.got != obs.expected:
        return Verdict.STALE
    if obs.graph_breaks:
        return Verdict.GRAPH_BREAK
    if obs.frames_after_each_call[1] > obs.frames_after_each_call[0]:
        return Verdict.RECOMPILED
    return Verdict.RUNTIME
