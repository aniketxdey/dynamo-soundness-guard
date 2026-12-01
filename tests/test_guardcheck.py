# AI-assisted: written with Claude Code (Claude Opus 5.5).
"""Tests of the guardcheck tool itself: classifier, oracle, channels, CLI."""

from __future__ import annotations

import json
import math

import pytest

from conftest import ENV
from guardcheck import CASES, CHANNELS, Case, Verdict, check
from guardcheck.__main__ import main
from guardcheck.cases import CASES_BY_ID, X
from guardcheck.oracle import Observation, classify


def _obs(expected, got, frames, breaks=0):
    o = Observation("c", "k", "u", "arg", Verdict.ERROR, frames_after_each_call=frames, graph_breaks=breaks)
    o.expected, o.got = expected, got
    return o


@pytest.mark.parametrize(
    "expected, got, frames, breaks, verdict",
    [
        (["1", "2", "1"], ["1", "1", "1"], [1, 1, 1], 0, Verdict.STALE),
        (["1", "1", "1"], ["1", "1", "1"], [1, 1, 1], 0, Verdict.VACUOUS),
        (["1", "2", "1"], ["1", "2", "1"], [1, 2, 2], 0, Verdict.RECOMPILED),
        (["1", "2", "1"], ["1", "2", "1"], [1, 1, 1], 0, Verdict.RUNTIME),
        (["1", "2", "1"], ["1", "2", "1"], [2, 2, 2], 1, Verdict.GRAPH_BREAK),
        # A wrong result is STALE even if Dynamo also recompiled or broke the graph.
        (["1", "2", "1"], ["1", "2", "2"], [1, 2, 2], 1, Verdict.STALE),
    ],
)
def test_classify(expected, got, frames, breaks, verdict):
    assert classify(_obs(expected, got, frames, breaks)) is verdict


def test_vacuous_pair_is_detected():
    # floor and trunc agree on a positive number, so the pair proves nothing.
    case = Case("t.vacuous", "builtin_function", "call", math.floor, math.trunc, lambda v: X * v(2.5))
    assert check(case, "arg").verdict is Verdict.VACUOUS


def test_eager_error_is_reported_not_raised():
    case = Case("t.err", "x", "y", 1, 2, lambda v: v.no_such_attribute)
    obs = check(case, "arg")
    assert obs.verdict is Verdict.ERROR and obs.error.startswith("eager: AttributeError")


@pytest.mark.parametrize("channel", sorted(CHANNELS))
def test_every_channel_recompiles_for_a_guarded_function(channel):
    obs = check(CASES_BY_ID["python_function.call"], channel)
    assert obs.verdict is Verdict.RECOMPILED, obs
    assert obs.frames_after_each_call == [1, 2, 2]
    assert obs.recompile_reasons, "the failing guard should be reported"


@pytest.mark.parametrize("channel", ["arg", "closure", "global", "attr"])
def test_stale_getset_tracks_environment(channel):
    obs = check(CASES_BY_ID["getset_descriptor.name.Tensor"], channel)
    if ENV["guards_getset_member_descriptors"]:
        assert obs.verdict is Verdict.RECOMPILED
        # an identity guard: BUILTIN_MATCH (the upstream fix) or ID_MATCH
        assert any(g.startswith(("BUILTIN_MATCH", "ID_MATCH")) for g in obs.value_guards), obs.value_guards
    else:
        assert obs.verdict is Verdict.STALE
        assert obs.decision == "reuse"
        assert obs.value_guards == []


def test_state_is_reset_between_runs():
    # member_descriptor.set mutates HOLDER; without reset, eager and compiled would disagree.
    # Before the fix it is STALE on nightly and an internal Dynamo error on 2.15.0.
    obs = check(CASES_BY_ID["member_descriptor.set.slots"], "arg")
    if ENV["guards_getset_member_descriptors"]:
        assert obs.verdict is Verdict.RECOMPILED
    else:
        assert obs.verdict in (Verdict.STALE, Verdict.ERROR)


def test_catalog_has_unique_ids_and_nonvacuous_eager_pairs():
    assert len({c.id for c in CASES}) == len(CASES)
    vacuous = [c.id for c in CASES if check(c, "arg").verdict is Verdict.VACUOUS]
    assert vacuous == [], f"vacuous pairs in the catalog: {vacuous}"


def test_cli_run_writes_json(tmp_path, capsys):
    out = tmp_path / "r.json"
    code = main(["run", "--case", "python_function.*", "--channel", "arg", "--json", str(out), "--quiet"])
    data = json.loads(out.read_text())
    assert code == 0
    assert data["summary"]["runs"] == 2
    assert {o["verdict"] for o in data["observations"]} == {"RECOMPILED"}
    assert "torch" in data["env"]


def test_cli_exit_status_flags_stale(capsys):
    code = main(["run", "--case", "member_descriptor.get.slots", "--channel", "arg", "--quiet"])
    assert code == (0 if ENV["guards_getset_member_descriptors"] else 1)


def _run(verdicts):
    obs = [
        {"case": c, "channel": "arg", "verdict": v, "frames_after_each_call": [1, 1, 1]} for c, v in verdicts.items()
    ]
    return {"env": {"torch": "x"}, "observations": obs}


def test_diff_counts_every_change_to_stale_as_broken():
    from guardcheck.report import diff

    before = _run({"crash": "ERROR", "fallback": "GRAPH_BREAK", "fixed": "STALE", "same": "STALE"})
    after = _run({"crash": "STALE", "fallback": "STALE", "fixed": "RECOMPILED", "same": "STALE"})
    _, stats = diff(before, after)
    # a crash that becomes a wrong answer is a regression, like a correct case that does
    assert stats["broken_cases"] == ["crash", "fallback"]
    assert stats["fixed_cases"] == ["fixed"]
