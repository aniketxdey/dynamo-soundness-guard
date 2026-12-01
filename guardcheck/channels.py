# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
"""Delivery channels: the ways a value can reach a compiled frame.

Each channel builds fresh functions for one run, so different runs never share
a code object. ``invoke(v, wrap)`` delivers ``v`` and calls the function, with
``wrap`` either the identity (eager) or a Dynamo optimize context (compiled).
``source_markers`` are substrings of the Dynamo source names that refer to the
delivered value; the oracle uses them to pick out the guards that protect it.
"""

from __future__ import annotations

import types
from typing import Any, Callable

Wrap = Callable[[Callable[..., Any]], Callable[..., Any]]


class Channel:
    name = ""
    description = ""
    source_markers: tuple[str, ...] = ()

    def __init__(self, body: Callable[[Any], Any]) -> None:
        self.body = body
        self._wrapped: dict[tuple[int, int], Callable[..., Any]] = {}

    def _call(self, fn: Callable[..., Any], wrap: Wrap, *args: Any) -> Any:
        key = (id(fn), id(wrap))
        if key not in self._wrapped:
            self._wrapped[key] = wrap(fn)
        return self._wrapped[key](*args)

    def invoke(self, v: Any, wrap: Wrap) -> Any:
        raise NotImplementedError


class ClosureCell(Channel):
    name = "closure"
    description = "two closures from one factory, each capturing one value"
    source_markers = ("'op'",)

    def __init__(self, body: Callable[[Any], Any]) -> None:
        super().__init__(body)
        self._closures: dict[int, Callable[[], Any]] = {}

    def invoke(self, v: Any, wrap: Wrap) -> Any:
        if id(v) not in self._closures:
            body = self.body

            def make(op: Any) -> Callable[[], Any]:
                def fn() -> Any:
                    return body(op)

                return fn

            self._closures[id(v)] = make(v)
        return self._call(self._closures[id(v)], wrap)


class Argument(Channel):
    name = "arg"
    description = "positional argument of one function"
    source_markers = ("L['op']",)

    def __init__(self, body: Callable[[Any], Any]) -> None:
        super().__init__(body)

        def fn(op: Any) -> Any:
            return body(op)

        self.fn = fn

    def invoke(self, v: Any, wrap: Wrap) -> Any:
        return self._call(self.fn, wrap, v)


class MutatedCell(Channel):
    name = "mutated_cell"
    description = "one closure whose cell is rebound with nonlocal between calls"
    source_markers = ("'op'",)

    def __init__(self, body: Callable[[Any], Any]) -> None:
        super().__init__(body)

        def make() -> tuple[Callable[[], Any], Callable[[Any], None]]:
            op: Any = None

            def fn() -> Any:
                return body(op)

            def set_(value: Any) -> None:
                nonlocal op
                op = value

            return fn, set_

        self.fn, self.set_ = make()

    def invoke(self, v: Any, wrap: Wrap) -> Any:
        self.set_(v)
        return self._call(self.fn, wrap)


class Global(Channel):
    name = "global"
    description = "module global rebound between calls"
    source_markers = ("G['OP']",)

    def __init__(self, body: Callable[[Any], Any]) -> None:
        super().__init__(body)
        self.globals: dict[str, Any] = {"body": body, "OP": None}
        exec("def fn():\n    return body(OP)\n", self.globals)

    def invoke(self, v: Any, wrap: Wrap) -> Any:
        self.globals["OP"] = v
        return self._call(self.globals["fn"], wrap)


class DefaultArg(Channel):
    name = "default_arg"
    description = "default argument value of functions from one factory"
    source_markers = ("'op'", "__defaults__")

    def __init__(self, body: Callable[[Any], Any]) -> None:
        super().__init__(body)
        self._fns: dict[int, Callable[[], Any]] = {}

    def invoke(self, v: Any, wrap: Wrap) -> Any:
        if id(v) not in self._fns:
            body = self.body

            def make(value: Any) -> Callable[..., Any]:
                def fn(op: Any = value) -> Any:
                    return body(op)

                return fn

            self._fns[id(v)] = make(v)
        return self._call(self._fns[id(v)], wrap)


class Attribute(Channel):
    name = "attr"
    description = "attribute of an object passed as an argument"
    source_markers = ("L['ns'].op",)

    def __init__(self, body: Callable[[Any], Any]) -> None:
        super().__init__(body)

        def fn(ns: Any) -> Any:
            return body(ns.op)

        self.fn = fn

    def invoke(self, v: Any, wrap: Wrap) -> Any:
        return self._call(self.fn, wrap, types.SimpleNamespace(op=v))


class Container(Channel):
    name = "container"
    description = "element of a tuple passed as an argument"
    source_markers = ("L['box'][0]",)

    def __init__(self, body: Callable[[Any], Any]) -> None:
        super().__init__(body)

        def fn(box: tuple[Any, ...]) -> Any:
            return body(box[0])

        self.fn = fn

    def invoke(self, v: Any, wrap: Wrap) -> Any:
        return self._call(self.fn, wrap, (v,))


CHANNELS: dict[str, type[Channel]] = {
    c.name: c for c in (ClosureCell, Argument, MutatedCell, Global, DefaultArg, Attribute, Container)
}
