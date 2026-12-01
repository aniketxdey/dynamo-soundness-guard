"""Guard-soundness probe battery for Dynamo closure/descriptor captures.

Oracle: for a factory `make(v)` producing closures that share one code object,
compiled(make(a))(x) followed by compiled(make(b))(x) must equal eager results.
A mismatch on the second call = a stale graph was reused (missing guard).
Three delivery channels per value pair: closure cell, positional arg, mutated cell.
"""
import functools, json, math, operator, sys, types, warnings
warnings.filterwarnings("ignore")
import torch
import torch.nn.functional as F

T = torch.Tensor
x = torch.tensor([[1.0, -2.0, 3.0], [4.0, 5.0, -6.0]])
y = torch.tensor([[2.0, 2.0, 2.0], [3.0, 3.0, 3.0]])

class Holder:
    __slots__ = ("first", "second")
h = Holder(); h.first, h.second = 3.0, 7.0

class Sub(torch.Tensor):
    pass

def norm(v):
    if isinstance(v, torch.Tensor):
        return ("T", tuple(v.shape), str(v.dtype), v.detach().reshape(-1).tolist())
    if isinstance(v, (tuple, list)):
        return tuple(norm(i) for i in v)
    if isinstance(v, torch.Size):
        return ("Size", tuple(v))
    return repr(v)

# (name, kind-of-captured-object, value_a, value_b, body(op) -> result)
CASES = []
def case(name, a, b, body):
    CASES.append((name, a, b, body))

call2 = lambda op: op(x, y)
call1 = lambda op: op(x)

case("method_descriptor dunder  T.__add__/T.__mul__ (issue #197811)", T.__add__, T.__mul__, call2)
case("method_descriptor         T.add/T.mul", T.add, T.mul, call2)
case("method_descriptor unary   T.relu/T.tanh", T.relu, T.tanh, call1)
case("method_descriptor unary   T.numel/T.dim", T.numel, T.dim, lambda op: (x + 1, op(x)))
case("method_descriptor subclass Sub.__add__/Sub.__mul__", Sub.__add__, Sub.__mul__, call2)
case("getset_descriptor         T.shape/T.ndim  via .__get__(x)", T.shape, T.ndim, lambda d: (x + 1, d.__get__(x)))
case("getset_descriptor         T.real/T.T      via .__get__(x)", T.real, T.T, lambda d: d.__get__(x) + 1)
case("getset_descriptor         T.shape/T.dtype via .__get__(x, T)", T.shape, T.dtype, lambda d: (x + 1, d.__get__(x, T)))
case("getset_descriptor name    T.shape/T.ndim  via .__name__", T.shape, T.ndim, lambda d: (x + 1, d.__name__))
case("method-wrapper            T.shape.__get__/T.ndim.__get__", T.shape.__get__, T.ndim.__get__, lambda g: (x + 1, g(x)))
case("method-wrapper            T.real.__get__/T.T.__get__", T.real.__get__, T.T.__get__, lambda g: g(x) + 1)
case("member_descriptor         Holder.first/second via .__get__(h)", Holder.first, Holder.second, lambda d: x + d.__get__(h))
case("member-wrapper            Holder.first.__get__/second.__get__", Holder.first.__get__, Holder.second.__get__, lambda g: x + g(h))
case("wrapper_descriptor        int.__add__/int.__mul__", int.__add__, int.__mul__, lambda op: x * op(2, 3))
case("wrapper_descriptor        float.__add__/float.__sub__", float.__add__, float.__sub__, lambda op: x * op(2.0, 3.0))
case("wrapper_descriptor        object.__eq__/object.__ne__", object.__eq__, object.__ne__, lambda op: x + (1 if op(h, h) is True else 2))
case("py method_descriptor      str.upper/str.lower", str.upper, str.lower, lambda op: (x + 1, op("aB")))
case("py method_descriptor      float.__floor__/float.__ceil__", float.__floor__, float.__ceil__, lambda op: x * op(2.5))
case("py method_descriptor      list.count/list.index", list.count, list.index, lambda op: x + op([5, 5, 7], 5))
case("classmethod_descriptor    int.from_bytes/float.fromhex-ish (dict.fromkeys vs dict.copy)", dict.fromkeys, dict.copy, lambda op: x + len(op({"a": 1, "b": 2})))
case("builtin fn                torch.add/torch.mul", torch.add, torch.mul, call2)
case("builtin fn                operator.add/operator.mul", operator.add, operator.mul, call2)
case("builtin fn                math.sin/math.cos", math.sin, math.cos, lambda op: x * op(1.0))
case("builtin fn                max/min", max, min, lambda op: x * op(2, 3))
case("py function               F.relu/F.gelu", F.relu, F.gelu, call1)
case("bound tensor method       x.add/x.mul", x.add, x.mul, lambda m: m(y))
case("bound method-wrapper      x.__add__/x.__mul__", x.__add__, x.__mul__, lambda m: m(y))
case("types.MethodType          MethodType(T.add,x)/MethodType(T.mul,x)", types.MethodType(T.add, x), types.MethodType(T.mul, x), lambda m: m(y))
case("functools.partial         partial(torch.add,y)/partial(torch.mul,y)", functools.partial(torch.add, y), functools.partial(torch.mul, y), call1)
case("functools.partial descr   partial(T.add,y)/partial(T.mul,y)", functools.partial(T.add, y), functools.partial(T.mul, y), call1)
case("operator.attrgetter       attrgetter('shape')/('ndim')", operator.attrgetter("shape"), operator.attrgetter("ndim"), lambda g: (x + 1, g(x)))
case("operator.methodcaller     methodcaller('add',1)/('mul',1)", operator.methodcaller("add", 5), operator.methodcaller("mul", 5), call1)
case("operator.itemgetter       itemgetter(0)/(1)", operator.itemgetter(0), operator.itemgetter(1), call1)
case("container tuple           (T.add,)/(T.mul,)", (T.add,), (T.mul,), lambda t: t[0](x, y))
case("container list            [T.add]/[T.mul]", [T.add], [T.mul], lambda t: t[0](x, y))
case("container dict            {'op':T.add}/{'op':T.mul}", {"op": T.add}, {"op": T.mul}, lambda t: t["op"](x, y))
case("container tuple getset    (T.shape,)/(T.ndim,)", (T.shape,), (T.ndim,), lambda t: (x + 1, t[0].__get__(x)))
case("object attr               ns.op=T.add / ns.op=T.mul", types.SimpleNamespace(op=T.add), types.SimpleNamespace(op=T.mul), lambda n: n.op(x, y))
case("object attr getset        ns.d=T.shape / ns.d=T.ndim", types.SimpleNamespace(d=T.shape), types.SimpleNamespace(d=T.ndim), lambda n: (x + 1, n.d.__get__(x)))
case("nested closure            lambda:T.add / lambda:T.mul", (lambda o: (lambda a, b: o(a, b)))(T.add), (lambda o: (lambda a, b: o(a, b)))(T.mul), call2)
case("torch.Size method         torch.Size.numel / torch.Size.count-ish", torch.Size.numel, torch.Size.__len__, lambda op: x * op(x.shape))
case("dtype getset              torch.dtype.is_floating_point/is_complex", torch.dtype.is_floating_point, torch.dtype.is_complex, lambda d: x + (1 if d.__get__(x.dtype) else 2))
case("dtype getset              torch.dtype.itemsize/ (finfo-ish) is_signed", torch.dtype.itemsize, torch.dtype.is_signed, lambda d: x * int(d.__get__(x.dtype)))

def via_closure(a, b, body):
    def make(op):
        def fn():
            return body(op)
        return fn
    fa, fb = make(a), make(b)
    return (lambda c: c(fa)()), (lambda c: c(fb)()), fa, fb

def run_channel(channel, a, b, body):
    compile_ = lambda f: torch.compile(f, backend="eager")
    torch._dynamo.reset()
    if channel == "closure":
        def make(op):
            def fn():
                return body(op)
            return fn
        fa, fb = make(a), make(b)
        exp = (norm(fa()), norm(fb()), norm(fa()))
        got = (norm(compile_(fa)()), norm(compile_(fb)()), norm(compile_(fa)()))
    elif channel == "arg":
        def fn(op):
            return body(op)
        exp = (norm(fn(a)), norm(fn(b)), norm(fn(a)))
        c = compile_(fn)
        got = (norm(c(a)), norm(c(b)), norm(c(a)))
    elif channel == "mutated_cell":
        def make(op):
            def fn():
                return body(op)
            def set_(v):
                nonlocal op
                op = v
            return fn, set_
        fn, set_ = make(a)
        e1 = norm(fn()); set_(b); e2 = norm(fn()); set_(a); e3 = norm(fn())
        exp = (e1, e2, e3)
        c = compile_(fn)
        g1 = norm(c()); set_(b); g2 = norm(c()); set_(a); g3 = norm(c())
        got = (g1, g2, g3)
    elif channel == "global":
        g = {"body": body, "OP": a}
        exec("def fn():\n    return body(OP)\n", g)
        fn = g["fn"]
        e1 = norm(fn()); g["OP"] = b; e2 = norm(fn()); g["OP"] = a; e3 = norm(fn())
        exp = (e1, e2, e3)
        g["OP"] = a
        c = compile_(fn)
        g1 = norm(c()); g["OP"] = b; g2 = norm(c()); g["OP"] = a; g3 = norm(c())
        got = (g1, g2, g3)
    elif channel == "default_arg":
        def make(op):
            def fn(op=op):
                return body(op)
            return fn
        fa, fb = make(a), make(b)
        exp = (norm(fa()), norm(fb()), norm(fa()))
        got = (norm(compile_(fa)()), norm(compile_(fb)()), norm(compile_(fa)()))
    return exp, got

results = []
for name, a, b, body in CASES:
    row = {"case": name}
    for ch in ("closure", "arg", "mutated_cell", "global", "default_arg"):
        try:
            exp, got = run_channel(ch, a, b, body)
            if exp[0] == exp[1]:
                row[ch] = "VACUOUS"      # eager results equal: pair cannot detect staleness
            elif got == exp:
                row[ch] = "ok"
            else:
                row[ch] = "WRONG"
                row.setdefault("detail", {})[ch] = {"expected": exp, "got": got}
        except Exception as e:
            row[ch] = "ERR:" + type(e).__name__
            row.setdefault("detail", {})[ch] = str(e).strip().splitlines()[0][:160]
    results.append(row)

tag = sys.argv[1]
json.dump({"torch": torch.__version__, "git": torch.version.git_version, "tag": tag, "results": results}, open(f"battery_{tag}.json", "w"), indent=1, default=str)
w = max(len(r["case"]) for r in results)
print(f"{'case':<{w}}  closure  arg      mutcell  global   default")
for r in results:
    print(f"{r['case']:<{w}}  " + "  ".join(f"{r[c][:7]:<7}" for c in ("closure", "arg", "mutated_cell", "global", "default_arg")))
