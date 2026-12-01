<p align="center">
  <img src="docs/assets/headline.png" alt="Incorrect torch.compile Results by Object Kind: a bar chart of guardcheck cases with incorrect compiled output on three builds. PyTorch 2.15.0 has 48, the 2026-11-28 nightly has 27 (all getset, member and wrapper descriptors apart from three cases of issue #196173), and the nightly with our fix has 3." width="900">
</p>

# Missing Guards in `torch.compile`: Differential Testing of Guard Soundness in TorchDynamo

> COSC 59 final project, Dartmouth, Fall 2026, by Mithun Mahesh and Aniket Dey. The full report is [*Missing Guards in torch.compile* (PDF)](Missing%20Guards%20in%20torch.compile%20-%20Differential%20Testing%20of%20Guard%20Soundness%20in%20TorchDynamo.pdf). The project started from PyTorch issue [#197811](https://github.com/pytorch/pytorch/issues/197811).

## Abstract

`torch.compile` speeds up PyTorch by compiling a function once and reusing the result, but only while its *guards*, runtime checks on the values the trace depended on, still pass. When a guard is missing, nothing crashes or warns: the cached code silently returns the answer for the old value.

This repo contains **guardcheck**, a differential tester that finds these errors by calling a compiled function with two values that must not share a cache entry, comparing each result with ordinary Python, and reporting which guards were installed and which one failed. With it we found that TorchDynamo never guards Python's getset, member and wrapper descriptors, because of one false assumption: that a descriptor's identity changes between lookups. **We propose a 25-line fix to TorchDynamo**, with 23 regression tests, that guards these descriptors the way PyTorch already guards method descriptors.

With the fix, cases with wrong answers fall from 27 to 3 and every descriptor case is correct. The guards survive saving and reloading the compile cache, PyTorch's existing dynamo tests still pass, and the added cost is within measurement noise.

## Quick Usage for Grading

**Note to Prof. Bratus** Run the one command below to run a single PyTorch install consisting of about 150 to 250 MB to download and a few minutes to run. It specifically uses the PyTorch nightly we measured, shows the wrong answers, applies our patch to the same install, shows them fixed, and runs our test suite. It needs [uv](https://docs.astral.sh/uv/) and git, and works on macOS and Linux with Python 3.13.

```bash
scripts/quickstart.sh
```

Before the patch, it prints a training loss of 2.06 where plain Python gives 1.08, and 24 descriptor cases with wrong answers. After the patch, the loss is correct and the count is 0. Remove the environment afterwards:

```bash
scripts/quickstart.sh --clean
```

## PyTorch Issue #197811

TorchDynamo, the part of `torch.compile` that captures Python code, keeps its cache of compiled code on the Python *code object*. Two closures made by the same factory share a code object, so they share that cache:

```python
def make(op):
    def fn(x, y):
        return op(x, y)
    return fn

add, mul = make(torch.Tensor.__add__), make(torch.Tensor.__mul__)
```

Only a guard on `op` stops `torch.compile(mul)` from reusing the code compiled for `add`. In issue [#197811](https://github.com/pytorch/pytorch/issues/197811) there was no such guard, and `mul` applied to 6 and 3 returned 9. Commit `fcba91cc` fixed that case on PyTorch main, but it cited a different issue, so #197811 is still open and the latest release, 2.15.0, still has the bug. We wanted to know which other kinds of values have the same problem, and to find them systematically rather than one bug report at a time.

## guardcheck: finding missing guards

A missing guard leaves no trace in Dynamo's logs, because nothing fails. The only evidence is a wrong answer, so [`guardcheck/`](guardcheck) looks for wrong answers directly.

Each *case* is a kind of object, an operation on it (calling it, reading `__name__`, `is`, `==`, `hash()`, a dictionary lookup, the descriptor protocol), and two objects `a` and `b` for which plain Python gives different answers. guardcheck calls a small function with `a`, `b`, `a`, once in plain Python and once compiled, and compares the results. A difference means a cached compilation was reused for a value it does not fit.

Every case runs through seven *channels*, the ways a value can reach a compiled function: a closure cell, an argument, a rebound `nonlocal` cell, a global, a default argument, an object attribute and a tuple element. The catalog has 82 cases over 17 kinds of object, so one build is 574 runs. For each run guardcheck records which guards PyTorch placed on the value and which guard failed before a recompile, so it can say *why* a result was right or wrong:

```text
$ python -m guardcheck explain member_descriptor.get.slots --channel closure
verdict   STALE                              # nightly: reused the old compilation
guards on the delivered value:
  (none)

verdict   RECOMPILED                         # with our fix
guards on the delivered value:
  BUILTIN_MATCH(L['op'])
```

`guardcheck diff` compares two builds case by case and reports which cases a change fixed, which it broke, and where it added unneeded recompiles.

### Findings

The full matrices are in [`results/guardcheck/`](results/guardcheck).

- **The bug follows the kind of value, not closures.** In all 82 cases, every channel gave the same verdict on every build. Guards are chosen by the value's type after Dynamo has worked out where the value came from, so a closure cell is just one more place.
- **Descriptors are still unguarded on the nightly.** Of the 48 cases wrong on 2.15.0, the 2026-11-28 nightly fixes 23, including #197811. The remaining wrong cases are getset descriptors (`Tensor.shape`), member descriptors (every `__slots__` field, including slotted dataclass fields) and wrapper descriptors (`int.__add__`), plus three cases of the already-reported issue [#196173](https://github.com/pytorch/pytorch/issues/196173).
- **Two regressions since 2.15.0.** Comparing two member descriptors with `==` used to fall back to plain Python, which was correct; the nightly now answers it at compile time without a guard. Writing a slot through its descriptor used to crash and now silently returns a wrong answer.
- **It can corrupt training.** In [`examples/ml_silent_wrong_answer.py`](examples/ml_silent_wrong_answer.py), a multi-task loss weights each term by a field of a slotted dataclass. On the nightly the compiled loss weights the KL term by 1.0 instead of 0.05, giving 2.06 instead of 1.08, with no warning. Passing a field descriptor around is an uncommon style, and we did not find it in public code.

## Our proposed fix

Two places in Dynamo skip the guard for these descriptors, both with a comment saying a descriptor's identity is not stable from one lookup to the next. We tested that claim: all 5,915 descriptors reachable in a running Python process with PyTorch imported returned the identical object on repeated lookup. It holds only for bound method-wrappers such as `x.__add__`, which are a different type.

The fix, [`upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch`](upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch), is about 25 lines of code in three files. It guards getset, member and wrapper descriptors with `BUILTIN_MATCH`, as PyTorch already does for method descriptors, and teaches the compile cache's pickler to save them by owner type and name, so the guards survive a save and reload. A plain identity guard, our first version, did not survive one. A design that guards each use of a descriptor lazily left `is` comparisons wrong, so we rejected it.

| Check | Nightly | Nightly with fix |
|---|---|---|
| guardcheck, 82 cases | 27 wrong | 3 wrong (all #196173) |
| Our 23 new PyTorch tests (16 guard, 7 serialization) | 18 fail | All pass |
| 14 PyTorch dynamo test files, 3 runs of 3,494 tests | Only pre-existing flaky failures, apart from the new tests | All 3,453 non-skipped tests pass in 2 runs; the same flaky test fails in 1 |
| Guard check time with a descriptor input | 275 and 308 ns | 293 and 322 ns, within measurement noise |
| Project test suite (`tests/`, 52 tests) | 36 pass, 16 expected failures | All pass |

The flaky failures are three `test_recompiles.py` tests that also fail without the fix. They depend on test order; [`docs/PROJECT_LOG.md`](docs/PROJECT_LOG.md) (session 4) has a two-test reproducer.

## Repository layout

| Path | Contents |
|---|---|
| `Missing Guards in torch.compile ... .pdf` | The report |
| `guardcheck/` | The tool: case catalog, delivery channels, comparison oracle, reports, command-line interface |
| `tests/` | Project test suite; tests for a fix the build lacks are expected failures, so it passes on every build |
| `examples/` | The wrong-loss training example |
| `bench/` | Guard overhead benchmark |
| `upstream/` | The patch against PyTorch main, and drafts of the issue, comment and pull request |
| `results/` | Every measurement in the report and this README |
| `docs/` | `PROJECT_LOG.md` (session-by-session record of the work and of AI use), the course rules, the headline chart and its script |
| `research/` | The first probe scripts and the rejected design-2 prototype |
| `scripts/` | `quickstart.sh` (one-install demo), `setup_envs.sh` (all four environments), `reproduce.sh` (regenerate `results/`) |

## Full setup and reproduction

The report compares four PyTorch environments: 2.15.0, the nightly, the nightly with our fix, and the nightly with the rejected design. Building all four takes about 2.5 GB, and on Linux the 2.15.0 install from PyPI also pulls in CUDA libraries.

```bash
scripts/setup_envs.sh
```

Explain one case on the nightly, compare the nightly with the fixed build, and run the project tests:

```bash
.venv-nightly/bin/python -m guardcheck explain getset_descriptor.name.Tensor --channel closure
```

```bash
.venv-patched/bin/python -m guardcheck diff results/guardcheck/nightly.json results/guardcheck/patched.json
```

```bash
.venv-patched/bin/python -m pytest tests
```

Regenerate everything in `results/`. The PyTorch test comparison needs a PyTorch checkout at the nightly commit with the patch applied, passed as `PYTORCH_SRC`; `SKIP_PYTORCH_TESTS=1` skips it:

```bash
SKIP_PYTORCH_TESTS=1 scripts/reproduce.sh
```

guardcheck commands (`python -m guardcheck <command>`):

| Command | Description |
|---|---|
| `list` | The case catalog |
| `env` | The PyTorch version, and which descriptor fixes the build has, detected by behavior |
| `run [--case GLOB] [--kind K] [--channel C] [--json F] [--markdown F]` | The full matrix; exits 1 if any run returns a wrong answer |
| `explain CASE [--channel C]` | One run in detail: verdict, reuse or recompile, guards on the value, the guard that failed, results |
| `diff BEFORE.json AFTER.json` | Cases fixed or broken between two builds, unneeded recompiles, compile counts |

A run's verdict is **STALE** (wrong answer: a missing guard), RECOMPILED (a guard failed and Dynamo recompiled), RUNTIME (the compiled code reads the value at run time, so one compilation is correct for both), GRAPH_BREAK (Dynamo ran part of the function in plain Python), VACUOUS (the two values give the same answer, so the case proves nothing) or ERROR.
