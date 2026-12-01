# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""Environment fingerprint, so every result is labelled with what produced it.

The fix flags are measured by behavior, not by reading source, so they are
true exactly when the installed Dynamo guards that kind of descriptor.
"""

from __future__ import annotations

import platform
import sys
from typing import Any

import torch


def _guards_method_descriptors() -> bool:
    """True when Dynamo distinguishes Tensor.__add__ from Tensor.__mul__ (fcba91cc)."""
    x, y = torch.tensor(6.0), torch.tensor(3.0)

    def fn(op: Any) -> Any:
        return op(x, y)

    torch._dynamo.reset()
    c = torch.compile(fn, backend="eager")
    c(torch.Tensor.__add__)
    ok = c(torch.Tensor.__mul__).item() == 18.0
    torch._dynamo.reset()
    return ok


def _guards_getset_member_descriptors() -> bool:
    """True when Dynamo distinguishes two getset and two member descriptors."""

    class S:
        __slots__ = ("p", "q")

    s = S()
    s.p, s.q = 1.0, 2.0
    x = torch.ones(1)

    def by_name(d: Any) -> Any:
        return x + 1, d.__name__

    def by_get(d: Any) -> Any:
        return x + d.__get__(s)

    torch._dynamo.reset()
    c1 = torch.compile(by_name, backend="eager")
    c1(torch.Tensor.shape)
    ok_getset = c1(torch.Tensor.ndim)[1] == "ndim"
    torch._dynamo.reset()
    c2 = torch.compile(by_get, backend="eager")
    c2(S.p)
    ok_member = c2(S.q).item() == 3.0
    torch._dynamo.reset()
    return ok_getset and ok_member


def _guards_wrapper_descriptors() -> bool:
    """True when Dynamo distinguishes int.__add__ from int.__mul__ under hash()."""
    x = torch.ones(1)
    add = int.__add__

    def fn(d: Any) -> Any:
        return x + (1 if hash(d) == hash(add) else 2)

    torch._dynamo.reset()
    c = torch.compile(fn, backend="eager")
    c(int.__add__)
    ok = c(int.__mul__).item() == 3.0
    torch._dynamo.reset()
    return ok


def fingerprint() -> dict[str, Any]:
    return {
        "torch": torch.__version__,
        "torch_git": torch.version.git_version,
        "python": sys.version.split()[0],
        "platform": f"{platform.system()} {platform.machine()}",
        "guards_method_descriptors": _guards_method_descriptors(),
        "guards_getset_member_descriptors": _guards_getset_member_descriptors(),
        "guards_wrapper_descriptors": _guards_wrapper_descriptors(),
    }
