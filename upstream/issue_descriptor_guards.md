<!--
DRAFT. Not posted. A team member must review, rewrite the summary in their own
words, run the reproducer on the then-current nightly, and post it themselves.
Template: PyTorch "Bug Report" issue form.
Duplicate search done 2026-11-30 with `gh search issues --repo pytorch/pytorch`
for "getset_descriptor guard", "member_descriptor guard",
"GetSetDescriptorVariable", "MemberDescriptorVariable", "descriptor stale graph",
"__slots__ descriptor compile wrong": no match. Related but different:
#197811, #202686 (method descriptors, fixed by #202891), #196173 (identity
between two sources).
-->

**Title:** [dynamo] getset, member and wrapper descriptors reaching a frame get no guard, so a stale graph is reused

### 🐛 Describe the bug

<!-- HUMAN: one or two sentences in your own words. -->

When a `getset_descriptor`, `member_descriptor` or `wrapper_descriptor` object reaches a compiled frame (as an argument, closure cell, global, default argument, attribute or container element), Dynamo installs no guard on it. Tracing constant-folds its `__name__`, its identity, its hash and, for member descriptors, the field it reads, so calling the same code with a different descriptor silently reuses the first graph.

```python
import dataclasses, torch, torch.nn.functional as F

@dataclasses.dataclass(slots=True)
class LossWeights:
    recon: float = 1.0
    kl: float = 0.05

def make_term(field):  # field is a member_descriptor, e.g. LossWeights.kl
    def term(pred, target, w):
        return field.__get__(w) * F.mse_loss(pred, target)
    return term

pred, target, w = torch.randn(16), torch.randn(16), LossWeights()
recon, kl = make_term(LossWeights.recon), make_term(LossWeights.kl)
print(torch.compile(recon, backend="eager")(pred, target, w))
print(torch.compile(kl, backend="eager")(pred, target, w))  # weighted 1.0, eager weights 0.05
print(kl(pred, target, w))
```

Smaller forms, each compiled with `backend="eager"` and called with `a`, then `b`:

| object kind | use | a, b | nightly 2.16.0.dev20261128 |
|---|---|---|---|
| getset_descriptor | `d.__name__`, `d is A`, `d == A`, `hash(d)`, `{A: 1, B: 2}[d]`, `getattr(x, d.__name__)` | `Tensor.shape`, `Tensor.ndim` | stale |
| member_descriptor | `d.__get__(obj)`, `d.__set__(obj, v)`, `d.__name__`, `d is A`, `d == A`, `hash(d)`, `repr(d)` | `__slots__` fields; `slice.start`, `slice.stop` | stale |
| wrapper_descriptor | `d is A`, `d == A`, `hash(d)`, `{A: 1, B: 2}[d]`, `repr(d)` | `int.__add__`, `int.__mul__` | stale |

`TORCH_LOGS=guards` shows no guard on `L['d']` at all. The verdict is the same through all seven delivery channels we tried.

`member_descriptor == A` was correct on 2.15.0 (it graph-broke) and is stale on nightly, so the `variables/descriptors.py` rewrite turned a graph break into a wrong answer for that use.

Root cause: `VariableBuilder._wrap` (`torch/_dynamo/variables/builder.py`) returns `GetSetDescriptorVariable(value)` / `MemberDescriptorVariable(value)` with no guard. `SkipFunctionVariable.create_with_source` (`torch/_dynamo/variables/functions.py`) skips the guard for wrapper and member descriptors. Both have the same comment: descriptor identity "is not guaranteed to be same for different attribute accesses". In our measurement that is not so for these kinds: all 5,915 getset, member, wrapper, method, classmethod-descriptor, property and tuplegetter objects found in the type dicts of a process with torch imported returned the identical object on repeated lookup. Only bound method-wrappers (`x.__add__`) are fresh per lookup.

A fix and regression tests are ready if a maintainer agrees with the approach: an identity guard at build time for sourced getset/member/wrapper descriptors, using `BUILTIN_MATCH` on a normalized source as #202891 does for method descriptors, with method-wrappers excluded. `GuardsStatePickler` gains the same by-reference reduction for these descriptor types that it already has for method descriptors, so the guards survive serialization. That approach recompiles once per distinct descriptor in three uses (`__qualname__`, `__doc__`, wrapper `__name__`) that are read at run time today. A use-site alternative avoided those recompiles but left `is` comparisons stale.

### Versions

<!-- HUMAN: paste `python -m torch.utils.collect_env` from the machine you reproduce on. -->

Reproduced on torch 2.15.0 (d0f2af8b) and on nightly 2.16.0.dev20261128 (ddee8aab, main 579ecc58), CPU, Python 3.13.15, macOS arm64.

### Agent details

> Found by a differential checker (`guardcheck`) written with Claude Code (Claude Opus 5.5) for a course project; the table above is its output. The reproducer and every claim were rerun by <!-- HUMAN: name --> on <!-- date -->.

<!-- HUMAN: decide whether to cc anyone, e.g. `williamwen42`, who approved #202891. -->

