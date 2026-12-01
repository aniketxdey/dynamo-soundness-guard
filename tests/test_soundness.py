# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""Guard-soundness tests: compiled results must equal eager for a, b, a.

Covers the families the proposal named: captured functions, method
descriptors, getset and member descriptors, mutated closure cells, and
repeated calls. CPU only, ``backend="eager"`` through a compile counter.
Each test also checks the number of compiled frames, so a fix that is correct
but recompiles on every call would fail too.
"""

from __future__ import annotations

import functools
from typing import Any, Callable

import pytest
import torch
import torch._dynamo.testing
import torch.nn.functional as F

from conftest import requires
from guardcheck.oracle import normalize

T = torch.Tensor
X = torch.tensor([[1.0, -2.0, 3.0], [4.0, 5.0, -6.0]])
Y = torch.tensor([[2.0, 2.0, 2.0], [3.0, 3.0, 3.0]])

METHOD_FIX = requires("guards_method_descriptors", "needs pytorch/pytorch@fcba91cc")
GETSET_MEMBER_FIX = requires("guards_getset_member_descriptors", "needs the getset/member descriptor guard")
WRAPPER_FIX = requires("guards_wrapper_descriptors", "needs the wrapper descriptor guard")


class Holder:
    __slots__ = ("first", "second")


def make_holder() -> Holder:
    h = Holder()
    h.first, h.second = 3.0, 7.0
    return h


def assert_same(got: Any, expected: Any) -> None:
    assert normalize(got) == normalize(expected)


def assert_sound_as_arg(body: Callable[[Any], Any], a: Any, b: Any, frames: int = 2) -> None:
    """Pass a, b, a, b as an argument; compiled must match eager every time."""

    def fn(v: Any) -> Any:
        return body(v)

    counter = torch._dynamo.testing.CompileCounter()
    opt = torch.compile(fn, backend=counter, fullgraph=True)
    for v in (a, b, a, b):
        assert_same(opt(v), fn(v))
    assert counter.frame_count == frames


def assert_sound_as_closure(body: Callable[[Any], Any], a: Any, b: Any, frames: int = 2) -> None:
    """Two closures from one factory share a code object and so a cache."""

    def make(op: Any) -> Callable[[], Any]:
        def fn() -> Any:
            return body(op)

        return fn

    counter = torch._dynamo.testing.CompileCounter()
    fa, fb = make(a), make(b)
    ca = torch.compile(fa, backend=counter, fullgraph=True)
    cb = torch.compile(fb, backend=counter, fullgraph=True)
    for f, c in ((fa, ca), (fb, cb), (fa, ca), (fb, cb)):
        assert_same(c(), f())
    assert counter.frame_count == frames


# ----------------------------------------------------------------- captured functions


@pytest.mark.parametrize("a, b", [(F.relu, F.gelu), (torch.add, torch.mul), (torch.sin, torch.cos)])
def test_closure_captured_function(a, b):
    body = (lambda op: op(X, Y)) if a is torch.add else (lambda op: op(X))
    assert_sound_as_closure(body, a, b)


def test_closure_captured_partial():
    assert_sound_as_closure(lambda op: op(X), functools.partial(torch.add, Y), functools.partial(torch.mul, Y))


def test_closure_captured_nested_closure():
    def wrap(op):
        return lambda p, q: op(p, q)

    assert_sound_as_closure(lambda op: op(X, Y), wrap(torch.add), wrap(torch.mul))


# ----------------------------------------------------------------- method descriptors (#197811)


@METHOD_FIX
def test_issue_197811_closure_tensor_dunder():
    assert_sound_as_closure(lambda op: op(X, Y), T.__add__, T.__mul__)


@METHOD_FIX
@pytest.mark.parametrize("a, b", [(T.add, T.mul), (T.relu, T.tanh)])
def test_tensor_method_descriptor_arg(a, b):
    body = (lambda op: op(X, Y)) if a is T.add else (lambda op: op(X))
    assert_sound_as_arg(body, a, b)


@METHOD_FIX
def test_tensor_method_descriptor_name():
    assert_sound_as_arg(lambda d: (X + 1, d.__name__), T.add, T.mul)


# ----------------------------------------------------------------- getset descriptors

SHAPE, NDIM = T.shape, T.ndim
GETSET_USES = {
    "name": lambda d: (X + 1, d.__name__),
    "is": lambda d: X + (1 if d is SHAPE else 2),
    "eq": lambda d: X + (1 if d == SHAPE else 2),
    "hash": lambda d: X + (1 if hash(d) == hash(SHAPE) else 2),
    "dict_key": lambda d: X + {SHAPE: 1, NDIM: 2}[d],
    "getattr_by_name": lambda d: (X + 1, getattr(X, d.__name__)),
}


@GETSET_MEMBER_FIX
@pytest.mark.parametrize("use", sorted(GETSET_USES))
def test_getset_descriptor(use):
    assert_sound_as_arg(GETSET_USES[use], SHAPE, NDIM)


@GETSET_MEMBER_FIX
def test_getset_descriptor_closure():
    assert_sound_as_closure(GETSET_USES["name"], SHAPE, NDIM)


@METHOD_FIX
def test_getset_descriptor_get_already_sound():
    # d.__get__(x) builds a method-wrapper, which fcba91cc already guards.
    assert_sound_as_arg(lambda d: (X + 1, d.__get__(X)), SHAPE, NDIM)


# ----------------------------------------------------------------- member descriptors

HOLDER = make_holder()
MEMBER_USES = {
    "get": lambda d: X + d.__get__(HOLDER),
    "name": lambda d: (X + 1, d.__name__),
    "is": lambda d: X + (1 if d is Holder.first else 2),
    "getattr_by_name": lambda d: X * getattr(HOLDER, d.__name__),
}


@GETSET_MEMBER_FIX
@pytest.mark.parametrize("use", sorted(MEMBER_USES))
def test_member_descriptor(use):
    assert_sound_as_arg(MEMBER_USES[use], Holder.first, Holder.second)


@GETSET_MEMBER_FIX
def test_member_descriptor_c_struct():
    s = slice(1, 3)
    assert_sound_as_arg(lambda d: X * d.__get__(s), slice.start, slice.stop)


# ----------------------------------------------------------------- wrapper descriptors


@WRAPPER_FIX
@pytest.mark.parametrize("use", ["hash", "dict_key"])
def test_wrapper_descriptor(use):
    add, mul = int.__add__, int.__mul__
    body = {
        "hash": lambda d: X + (1 if hash(d) == hash(add) else 2),
        "dict_key": lambda d: X + {add: 1, mul: 2}[d],
    }[use]
    assert_sound_as_arg(body, add, mul)


# ----------------------------------------------------------------- mutated cells and repeated calls


@GETSET_MEMBER_FIX
def test_mutated_cell_member_descriptor():
    def make():
        op = Holder.first

        def fn():
            return X + op.__get__(HOLDER)

        def set_(v):
            nonlocal op
            op = v

        return fn, set_

    fn, set_ = make()
    counter = torch._dynamo.testing.CompileCounter()
    opt = torch.compile(fn, backend=counter, fullgraph=True)
    for v in (Holder.first, Holder.second, Holder.first, Holder.second):
        set_(v)
        assert_same(opt(), fn())
    assert counter.frame_count == 2


def test_mutated_cell_function():
    def make():
        op = torch.add

        def fn():
            return op(X, Y)

        def set_(v):
            nonlocal op
            op = v

        return fn, set_

    fn, set_ = make()
    counter = torch._dynamo.testing.CompileCounter()
    opt = torch.compile(fn, backend=counter, fullgraph=True)
    for v in (torch.add, torch.mul) * 3:
        set_(v)
        assert_same(opt(), fn())
    assert counter.frame_count == 2


@GETSET_MEMBER_FIX
def test_repeated_calls_reuse_cache_entries():
    # After both entries exist, alternating values must hit the cache, not recompile.
    counter = torch._dynamo.testing.CompileCounter()

    def fn(d):
        return X * d.__get__(HOLDER)

    opt = torch.compile(fn, backend=counter, fullgraph=True)
    for _ in range(10):
        for d in (Holder.first, Holder.second):
            assert_same(opt(d), fn(d))
    assert counter.frame_count == 2


def test_same_descriptor_never_recompiles():
    # The guard must not cause recompiles when the descriptor does not change.
    counter = torch._dynamo.testing.CompileCounter()

    def fn(d, t):
        return t + 1, d.__name__

    opt = torch.compile(fn, backend=counter, fullgraph=True)
    for i in range(5):
        t = torch.full((2, 3), float(i))
        assert_same(opt(SHAPE, t), fn(SHAPE, t))
    assert counter.frame_count == 1
