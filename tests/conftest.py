# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""Shared fixtures. The environment fingerprint is measured once per session.

Soundness tests are expected to fail on builds that lack a fix. Rather than
skip them, they are marked ``xfail(strict=True)`` on such builds, so the suite
passes on every build and a build that gains or loses a fix shows up as an
XPASS or a FAIL.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from guardcheck.env import fingerprint  # noqa: E402

ENV = fingerprint()


def requires(flag: str, why: str) -> pytest.MarkDecorator:
    """xfail(strict) when the installed build lacks the named fix."""
    return pytest.mark.xfail(not ENV[flag], reason=f"{why} (missing on torch {ENV['torch']})", strict=True)


def pytest_report_header(config: pytest.Config) -> str:
    return "guardcheck env: " + ", ".join(f"{k}={v}" for k, v in ENV.items())


@pytest.fixture(autouse=True)
def _reset_dynamo():
    import torch

    torch._dynamo.reset()
    yield
    torch._dynamo.reset()
