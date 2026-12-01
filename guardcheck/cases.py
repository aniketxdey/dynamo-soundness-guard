# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""The case catalog: object kind x use site.

A case is a pair of values (a, b) of one kind and a body that uses the value
in one way (the use site). The body always does tensor work, so every frame
produces a graph. A pair is only informative when eager gives different
results for a and b; the oracle checks this and reports VACUOUS otherwise.

Cases that mutate state provide ``reset``, which the oracle calls before every
eager and compiled call so both start from the same state.
"""

from __future__ import annotations

import collections
import dataclasses
import functools
import math
import operator
import types
from typing import Any, Callable

import torch
import torch.nn.functional as F

T = torch.Tensor
X = torch.tensor([[1.0, -2.0, 3.0], [4.0, 5.0, -6.0]])
Y = torch.tensor([[2.0, 2.0, 2.0], [3.0, 3.0, 3.0]])


class Holder:
    """A __slots__ class: its fields are member_descriptor objects."""

    __slots__ = ("first", "second")


HOLDER = Holder()


def _reset_holder() -> None:
    HOLDER.first, HOLDER.second = 3.0, 7.0


_reset_holder()


class Config:
    """A __slots__ hyperparameter record, as in an optimizer or a model config."""

    __slots__ = ("lr", "weight_decay")


CFG = Config()
CFG.lr, CFG.weight_decay = 0.1, 0.9


class WithProps:
    @property
    def lo(self) -> float:
        return 2.0

    @property
    def hi(self) -> float:
        return 5.0


PROPS = WithProps()


class WithMethods:
    @staticmethod
    def double(t: torch.Tensor) -> torch.Tensor:
        return t * 2

    @staticmethod
    def negate(t: torch.Tensor) -> torch.Tensor:
        return -t

    @classmethod
    def plus_one(cls, t: torch.Tensor) -> torch.Tensor:
        return t + 1

    @classmethod
    def minus_one(cls, t: torch.Tensor) -> torch.Tensor:
        return t - 1


Pair = collections.namedtuple("Pair", ["left", "right"])
PAIR = Pair(10.0, 20.0)
SLICE = slice(1, 3, None)


def _sample_fn(a: int = 1, b: int = 2) -> int:
    return a + b


@dataclasses.dataclass(frozen=True)
class Case:
    id: str
    kind: str
    use_site: str
    a: Any
    b: Any
    body: Callable[[Any], Any]
    reset: Callable[[], None] | None = None
    note: str = ""


CASES: list[Case] = []

# Stale results in this class come from comparing objects that reached the frame
# through different sources, not from a missing guard on one value.
ALIASING = "identity across sources: pytorch/pytorch#196173"


def _add(kind: str, use_site: str, a: Any, b: Any, body: Callable[[Any], Any], **kw: Any) -> None:
    case_id = f"{kind}.{use_site}"
    suffix = kw.pop("suffix", "")
    if suffix:
        case_id += f".{suffix}"
    CASES.append(Case(case_id, kind, use_site, a, b, body, **kw))


# Use sites that apply to any object: they read identity-derived facts.
def _identity_sites(kind: str, a: Any, b: Any, suffix: str = "") -> None:
    _add(kind, "name", a, b, lambda v: (X + 1, v.__name__), suffix=suffix)
    _add(kind, "is", a, b, lambda v: X + (1 if v is a else 2), suffix=suffix)
    _add(kind, "eq", a, b, lambda v: X + (1 if v == a else 2), suffix=suffix)
    _add(kind, "hash", a, b, lambda v: X + (1 if hash(v) == hash(a) else 2), suffix=suffix)
    _add(kind, "dict_key", a, b, lambda v: X + {a: 1, b: 2}[v], suffix=suffix)
    _add(kind, "repr", a, b, lambda v: (X + 1, repr(v)), suffix=suffix)


# ---------------------------------------------------------------- method_descriptor
_add("method_descriptor", "call", T.add, T.mul, lambda v: v(X, Y), suffix="Tensor")
_add(
    "method_descriptor",
    "call",
    T.__add__,
    T.__mul__,
    lambda v: v(X, Y),
    suffix="Tensor.dunder",
    note="pytorch/pytorch#197811",
)
_add("method_descriptor", "call", T.relu, T.tanh, lambda v: v(X), suffix="Tensor.unary")
_add("method_descriptor", "call", T.numel, T.dim, lambda v: (X + 1, v(X)), suffix="Tensor.int")
_add("method_descriptor", "call", str.upper, str.lower, lambda v: (X + 1, v("aB")), suffix="str")
_add("method_descriptor", "call", list.count, list.index, lambda v: X + v([5, 5, 7], 5), suffix="list")
_identity_sites("method_descriptor", T.add, T.mul, suffix="Tensor")

# ---------------------------------------------------------------- wrapper_descriptor
_add("wrapper_descriptor", "call", int.__add__, int.__mul__, lambda v: X * v(2, 3))
_add("wrapper_descriptor", "call", float.__add__, float.__sub__, lambda v: X * v(2.0, 3.0), suffix="float")
_identity_sites("wrapper_descriptor", int.__add__, int.__mul__)

# ---------------------------------------------------------------- classmethod_descriptor
_CM_A, _CM_B = dict.__dict__["fromkeys"], bytes.__dict__["fromhex"]
_identity_sites("classmethod_descriptor", _CM_A, _CM_B)

# ---------------------------------------------------------------- method-wrapper
_add("method-wrapper", "call", T.shape.__get__, T.ndim.__get__, lambda v: (X + 1, v(X)), suffix="getset")
_add("method-wrapper", "call", Holder.first.__get__, Holder.second.__get__, lambda v: X + v(HOLDER), suffix="member")
_add("method-wrapper", "call", X.__add__, X.__mul__, lambda v: v(Y), suffix="bound")
_add("method-wrapper", "name", T.grad.__get__, T.grad.__set__, lambda v: (X + 1, v.__name__))

# ---------------------------------------------------------------- getset_descriptor
_add("getset_descriptor", "get", T.shape, T.ndim, lambda v: (X + 1, v.__get__(X)), suffix="Tensor")
_add("getset_descriptor", "get", T.real, T.T, lambda v: v.__get__(X) + 1, suffix="Tensor.tensor")
_add("getset_descriptor", "get_owner", T.shape, T.dtype, lambda v: (X + 1, v.__get__(X, T)), suffix="Tensor")
_add("getset_descriptor", "getattr_by_name", T.shape, T.ndim, lambda v: (X + 1, getattr(X, v.__name__)))
_add("getset_descriptor", "qualname", T.shape, T.ndim, lambda v: (X + 1, v.__qualname__))
_add(
    "getset_descriptor",
    "objclass",
    T.shape,
    torch.dtype.itemsize,
    lambda v: X + (1 if v.__objclass__ is torch._C.TensorBase else 2),
)
_add("getset_descriptor", "doc", T.shape, T.grad, lambda v: (X + 1, v.__doc__))
_add("getset_descriptor", "id", T.shape, T.ndim, lambda v: X + (1 if id(v) == id(T.shape) else 2))
_identity_sites("getset_descriptor", T.shape, T.ndim, suffix="Tensor")
_add(
    "getset_descriptor",
    "get",
    types.FunctionType.__code__,
    types.FunctionType.__defaults__,
    lambda v: (X + 1, isinstance(v.__get__(_sample_fn), tuple)),
    suffix="function",
)
_add(
    "getset_descriptor",
    "name",
    types.FunctionType.__code__,
    types.FunctionType.__defaults__,
    lambda v: (X + 1, v.__name__),
    suffix="function",
)
_add(
    "getset_descriptor",
    "get",
    torch.dtype.is_floating_point,
    torch.dtype.is_complex,
    lambda v: X + (1 if v.__get__(X.dtype) else 2),
    suffix="dtype",
)

# ---------------------------------------------------------------- member_descriptor
_add("member_descriptor", "get", Holder.first, Holder.second, lambda v: X + v.__get__(HOLDER), suffix="slots")
_add(
    "member_descriptor",
    "getattr_by_name",
    Config.lr,
    Config.weight_decay,
    lambda v: X * getattr(CFG, v.__name__),
    suffix="config",
)
_add("member_descriptor", "get", Config.lr, Config.weight_decay, lambda v: X * v.__get__(CFG), suffix="config")
_add(
    "member_descriptor",
    "set",
    Holder.first,
    Holder.second,
    lambda v: (v.__set__(HOLDER, 11.0), X + HOLDER.first - HOLDER.second)[1],
    reset=_reset_holder,
    suffix="slots",
)
_add("member_descriptor", "get", slice.start, slice.stop, lambda v: X * v.__get__(SLICE), suffix="C-struct")
_identity_sites("member_descriptor", Holder.first, Holder.second, suffix="slots")

# ---------------------------------------------------------------- property / staticmethod / classmethod objects
_PROP_A, _PROP_B = WithProps.__dict__["lo"], WithProps.__dict__["hi"]
_add("property", "get", _PROP_A, _PROP_B, lambda v: X * v.__get__(PROPS))
_add("property", "fget_name", _PROP_A, _PROP_B, lambda v: (X + 1, v.fget.__name__))
_add("property", "is", _PROP_A, _PROP_B, lambda v: X + (1 if v is _PROP_A else 2), note=ALIASING)
_SM_A, _SM_B = WithMethods.__dict__["double"], WithMethods.__dict__["negate"]
_add("staticmethod", "func_call", _SM_A, _SM_B, lambda v: v.__func__(X))
_add("staticmethod", "get_call", _SM_A, _SM_B, lambda v: v.__get__(None, WithMethods)(X))
_CLM_A, _CLM_B = WithMethods.__dict__["plus_one"], WithMethods.__dict__["minus_one"]
_add("classmethod", "get_call", _CLM_A, _CLM_B, lambda v: v.__get__(None, WithMethods)(X))

# ---------------------------------------------------------------- tuplegetter (namedtuple fields)
_add("tuplegetter", "get", Pair.left, Pair.right, lambda v: X * v.__get__(PAIR))
_add("tuplegetter", "is", Pair.left, Pair.right, lambda v: X + (1 if v is Pair.left else 2), note=ALIASING)

# ---------------------------------------------------------------- control group: plain objects
# `v is K` where K reaches the frame through a different source than v. Dynamo
# only checks aliasing between some sources; this is the known issue #196173.
_K1, _K2 = Holder(), Holder()
_add("user_object", "is", _K1, _K2, lambda v: X + (1 if v is _K1 else 2), note=ALIASING)
_add("user_object", "attr", types.SimpleNamespace(w=2.0), types.SimpleNamespace(w=5.0), lambda v: X * v.w)

# ---------------------------------------------------------------- control group: ordinary callables
_add("builtin_function", "call", torch.add, torch.mul, lambda v: v(X, Y), suffix="torch")
_add("builtin_function", "call", operator.add, operator.mul, lambda v: v(X, Y), suffix="operator")
_add("builtin_function", "call", math.sin, math.cos, lambda v: X * v(1.0), suffix="math")
_add("builtin_function", "call", max, min, lambda v: X * v(2, 3), suffix="builtins")
_add("python_function", "call", F.relu, F.gelu, lambda v: v(X))
_add("python_function", "name", F.relu, F.gelu, lambda v: (X + 1, v.__name__))
_add("bound_method", "call", X.add, X.mul, lambda v: v(Y), suffix="Tensor")
_add(
    "bound_method", "call", types.MethodType(T.add, X), types.MethodType(T.mul, X), lambda v: v(Y), suffix="MethodType"
)
_add(
    "partial", "call", functools.partial(torch.add, Y), functools.partial(torch.mul, Y), lambda v: v(X), suffix="torch"
)
_add("partial", "call", functools.partial(T.add, Y), functools.partial(T.mul, Y), lambda v: v(X), suffix="descriptor")
_add(
    "operator_object",
    "call",
    operator.attrgetter("shape"),
    operator.attrgetter("ndim"),
    lambda v: (X + 1, v(X)),
    suffix="attrgetter",
)
_add("operator_object", "call", operator.itemgetter(0), operator.itemgetter(1), lambda v: v(X), suffix="itemgetter")
_add(
    "operator_object",
    "call",
    operator.methodcaller("add", 5),
    operator.methodcaller("mul", 5),
    lambda v: v(X),
    suffix="methodcaller",
)
_add(
    "nested_closure",
    "call",
    (lambda o: (lambda p, q: o(p, q)))(T.add),
    (lambda o: (lambda p, q: o(p, q)))(T.mul),
    lambda v: v(X, Y),
)

CASES_BY_ID = {c.id: c for c in CASES}
if len(CASES_BY_ID) != len(CASES):
    raise RuntimeError("duplicate case ids in guardcheck.cases")
