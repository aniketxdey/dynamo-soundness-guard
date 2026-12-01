# Residual probes after fcba91cc: getset/member descriptors handed to the frame directly.
import warnings; warnings.filterwarnings("ignore")
import torch, types, logging, torch._dynamo.testing
T = torch.Tensor
x = torch.ones(2, 3)
class Holder:
    __slots__ = ("first", "second")
h = Holder(); h.first, h.second = 3.0, 7.0
class Cfg:
    __slots__ = ("lr", "weight_decay")
cfg = Cfg(); cfg.lr, cfg.weight_decay = 0.1, 0.9

def run(title, fn, a, b):
    torch._dynamo.reset()
    cnt = torch._dynamo.testing.CompileCounter()
    c = torch.compile(fn, backend=cnt)
    try:
        got = [c(a), c(b), c(a)]
        exp = [fn(a), fn(b), fn(a)]
        ok = str(got) == str(exp)
        print(f"{'ok   ' if ok else 'WRONG'} frames={cnt.frame_count} {title}")
        if not ok:
            print("        expected:", exp[1], "\n        got     :", got[1])
    except Exception as e:
        print(f"ERR   {title}: {type(e).__name__}: {str(e).splitlines()[0][:140]}")

run("getset .__name__", lambda d: (x + 1, d.__name__), T.shape, T.ndim)
run("getset .__qualname__", lambda d: (x + 1, d.__qualname__), T.shape, T.ndim)
run("getset .__doc__", lambda d: (x + 1, d.__doc__ is None), T.shape, T.grad)
run("getset .__objclass__", lambda d: (x + 1, d.__objclass__ is torch.Tensor), T.shape, torch.dtype.itemsize)
run("getset .__get__(x)", lambda d: (x + 1, d.__get__(x)), T.shape, T.ndim)
run("getset is-compare", lambda d: x + (1 if d is T.shape else 2), T.shape, T.ndim)
run("getset ==-compare", lambda d: x + (1 if d == T.shape else 2), T.shape, T.ndim)
run("getset in dict key", lambda d: x + {T.shape: 1, T.ndim: 2}[d], T.shape, T.ndim)
run("getset id()", lambda d: x + (1 if id(d) == id(T.shape) else 2), T.shape, T.ndim)
run("getset hash()", lambda d: x + (1 if hash(d) == hash(T.shape) else 2), T.shape, T.ndim)
run("getset repr/str", lambda d: (x + 1, str(d)), T.shape, T.ndim)
run("getset getattr(x, d.__name__)", lambda d: (x + 1, getattr(x, d.__name__)), T.shape, T.ndim)
run("member .__get__(h)", lambda d: x + d.__get__(h), Holder.first, Holder.second)
run("member .__name__", lambda d: (x + 1, d.__name__), Holder.first, Holder.second)
run("member is-compare", lambda d: x + (1 if d is Holder.first else 2), Holder.first, Holder.second)
run("member getattr(cfg, d.__name__) [optimizer hyperparam]", lambda d: x * getattr(cfg, d.__name__), Cfg.lr, Cfg.weight_decay)
run("member d.__get__(cfg)  [optimizer hyperparam]", lambda d: x * d.__get__(cfg), Cfg.lr, Cfg.weight_decay)
run("member .__set__ then read", lambda d: (d.__set__(h, 11.0), x + h.first + h.second)[1], Holder.first, Holder.second)
run("method-wrapper of member __get__", lambda g: x + g(h), Holder.first.__get__, Holder.second.__get__)
run("method-wrapper of getset __set__ name", lambda g: (x + 1, g.__name__), T.grad.__get__, T.grad.__set__)
run("classmethod_descriptor dict.fromkeys / bytes.fromhex name", lambda d: (x + 1, d.__name__), dict.__dict__["fromkeys"], bytes.__dict__["fromhex"])
run("wrapper_descriptor name", lambda d: (x + 1, d.__name__), int.__add__, int.__mul__)
run("method_descriptor name", lambda d: (x + 1, d.__name__), T.add, T.mul)
run("numpy-style: types.GetSetDescriptorType of a python type (function.__code__)", lambda d: (x + 1, d.__name__), types.FunctionType.__code__, types.FunctionType.__defaults__)
