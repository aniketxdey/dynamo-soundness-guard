import inspect, types, torch, sys
print("torch", torch.__version__, torch.version.git_version, "py", sys.version.split()[0])
src = inspect.getsource(torch._dynamo.variables.torch.BaseTorchVariable.create_with_source)
print("fix fcba91cc present in installed build:", "ismethoddescriptor" in src)
for n in ["__add__","__mul__","add","numel"]:
    print(n, type(getattr(torch.Tensor,n)).__name__)
for n in ["shape","dtype","ndim","T","mT","real","imag","grad","device","is_leaf","requires_grad","data"]:
    print(n, type(inspect.getattr_static(torch.Tensor,n, None)).__name__, end=" | ")
print()

def make(op):
    def fn(x, y):
        return op(x, y)
    return fn
x = torch.tensor(6.0); y = torch.tensor(3.0)
add = make(torch.Tensor.__add__); mul = make(torch.Tensor.__mul__)
for dyn in (True, False, None):
    torch._dynamo.reset()
    kw = {} if dyn is None else {"dynamic": dyn}
    a = torch.compile(add, backend="eager", **kw)(x, y)
    m = torch.compile(mul, backend="eager", **kw)(x, y)
    print(f"#197811 repro dynamic={dyn}: add={a.item()} mul={m.item()} expected 9, 18 ->", "BUG" if m.item()!=18 else "ok")
