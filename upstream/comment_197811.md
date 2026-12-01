<!--
DRAFT comment for https://github.com/pytorch/pytorch/issues/197811. Not posted.
A team member reviews, rewrites the first paragraph in their own words, reruns
the reproducer on the current nightly, and posts it.
-->

<!-- HUMAN: one or two sentences in your own words, e.g. why you looked at this. -->

This looks fixed on main by #202891 (commit fcba91cc, merged 2026-11-05), which guards Tensor method descriptors with `BUILTIN_MATCH` in `BaseTorchVariable.create_with_source`. That PR cites #202686, so this issue was not closed automatically.

| build | `add` closure | `mul` closure |
|---|---|---|
| torch 2.15.0 (d0f2af8b) | 9 | 9 (wrong) |
| nightly 2.16.0.dev20261128 (ddee8aab) | 9 | 18 |

The same result holds with `dynamic=True`, `dynamic=False` and the default.

Nothing here is specific to closures. The same pair goes stale on 2.15.0 and is correct on nightly whether the descriptor arrives as a closure cell, an argument, a rebound `nonlocal` cell, a global, a default argument, an attribute or a tuple element.

The tests added by #202891 pass descriptors as arguments. If useful, we can open a PR adding the closure-factory form from this issue as a regression test:

```python
def test_closure_tensor_method_descriptor_guard(self):
    # https://github.com/pytorch/pytorch/issues/197811
    def make(op):
        def fn(x, y):
            return op(x, y)

        return fn

    x, y = torch.tensor(6.0), torch.tensor(3.0)
    counter = torch._dynamo.testing.CompileCounter()
    add = torch.compile(make(torch.Tensor.__add__), backend=counter, fullgraph=True)
    mul = torch.compile(make(torch.Tensor.__mul__), backend=counter, fullgraph=True)
    self.assertEqual(add(x, y), x + y)
    self.assertEqual(mul(x, y), x * y)
    self.assertEqual(add(x, y), x + y)
    self.assertEqual(counter.frame_count, 2)
```

While checking this we found that getset, member and wrapper descriptors are still unguarded on nightly; we filed that separately as #<!-- HUMAN: new issue number -->.

### Agent details

> Measurements made with Claude Code (Claude Opus 5.5) and rerun by <!-- HUMAN: name --> on <!-- date -->.
