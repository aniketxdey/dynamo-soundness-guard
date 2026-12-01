<p align="center">
  <img src="docs/assets/headline.png" alt="Incorrect torch.compile Results by Object Kind: a bar chart of guardcheck cases with incorrect compiled output on three builds. PyTorch 2.15.0 has 48, the 2026-11-28 nightly has 27 (all getset, member and wrapper descriptors apart from three cases of issue #196173), and the nightly with our fix has 3." width="900">
</p>

# Missing guards in `torch.compile`

`torch.compile` reuses a compiled function only when a set of runtime checks, called guards, says the new inputs match the old ones. If a guard is missing, PyTorch reuses code that was compiled for a different value and silently returns the wrong answer. This project builds a tool that finds those missing guards, uses it to find a family of them that is still present in PyTorch's development build, and fixes them.

COSC 59 final project, Dartmouth, Fall 2026, by Mithun Mahesh and Aniket Dey. The full write-up is [`report.pdf`](report.pdf) (LaTeX source: [`report.tex`](report.tex)).

## For Prof. Bratus: quick demo

One command and one PyTorch install, about 150 to 250 MB to download and a few minutes to run. It installs the PyTorch nightly we measured, shows the wrong answers, applies our patch to that same install, shows them fixed, and runs our test suite. It needs [uv](https://docs.astral.sh/uv/) and git, and works on macOS and Linux with Python 3.13.

```bash
scripts/quickstart.sh
```

On our machine the first half prints a training loss of 2.06 where plain Python gives 1.08 and reports 24 descriptor cases with wrong answers; after the patch the loss is correct and the count is 0. Remove the environment afterwards with `scripts/quickstart.sh --clean`.

## The problem

TorchDynamo, the part of `torch.compile` that captures Python code, keeps its cache of compiled code on the Python *code object*. Two closures made by the same factory share a code object, so they share that cache:

```python
def make(op):
    def fn(x, y):
        return op(x, y)
    return fn

add, mul = make(torch.Tensor.__add__), make(torch.Tensor.__mul__)
```

The only thing that stops `torch.compile(mul)` from reusing the code compiled for `add` is a guard on `op`. In PyTorch issue [#197811](https://github.com/pytorch/pytorch/issues/197811) there was no such guard, and `mul` applied to 6 and 3 returned 9. That case was fixed on PyTorch main by commit `fcba91cc`, but the fix cited a different issue, so #197811 is still open and the latest release, 2.15.0, still has the bug. We wanted to know which other kinds of values have the same problem, and how to find them systematically instead of one bug report at a time.

## What we built: guardcheck

A missing guard leaves no trace in Dynamo's logs, because nothing fails. The only evidence is a wrong answer, so `guardcheck/` looks for wrong answers directly. Each *case* is a kind of object, an operation on it (calling it, reading `__name__`, `is`, `==`, `hash()`, a dictionary lookup, the descriptor protocol, and so on), and two objects `a` and `b` for which plain Python gives different answers. guardcheck calls a small function with `a`, `b`, `a`, once in plain Python and once compiled, and compares the results. A difference means a cached compilation was reused for a value it does not fit.

Every case runs through seven *channels*, the ways a value can reach a compiled function: a closure cell, an argument, a rebound `nonlocal` cell, a global, a default argument, an object attribute and a tuple element. The catalog has 82 cases over 17 kinds of object, so one build is 574 runs. For each run guardcheck also records which guards PyTorch placed on the value and which guard failed before a recompile, so it can say *why* a result was right or wrong:

```text
$ python -m guardcheck explain member_descriptor.get.slots --channel closure
verdict   STALE                              # nightly: reused the old compilation
guards on the delivered value:
  (none)

verdict   RECOMPILED                         # with our fix
guards on the delivered value:
  BUILTIN_MATCH(L['op'])
```

`guardcheck diff` compares two builds case by case and reports which cases a change fixed, which it broke, and where it added recompiles that were not needed.

## What we found

The chart above summarizes the three builds; the full matrices are in [`results/guardcheck/`](results/guardcheck).

- **The bug follows the kind of value, not closures.** In all 82 cases, every channel gave the same verdict on every build. Guards are chosen by the value's type after Dynamo has worked out where the value came from, so a closure cell is just one more place.
- **Descriptors are still unguarded on the nightly.** Of the 48 cases wrong on 2.15.0, the 2026-11-28 nightly fixes 23, including #197811. The remaining wrong cases are getset descriptors (`Tensor.shape`), member descriptors (every `__slots__` field, including slotted dataclass fields) and wrapper descriptors (`int.__add__`), plus three cases of the already-reported issue [#196173](https://github.com/pytorch/pytorch/issues/196173).
- **Two regressions since 2.15.0.** Comparing two member descriptors with `==` used to make Dynamo fall back to plain Python, which was correct; the nightly now answers it at compile time without a guard. Writing a slot through its descriptor used to crash and now silently returns a wrong answer.
- **It can corrupt training.** In [`examples/ml_silent_wrong_answer.py`](examples/ml_silent_wrong_answer.py), a multi-task loss weights each term by a field of a slotted dataclass. On the nightly the compiled loss weights the KL term by 1.0 instead of 0.05, giving 2.06 instead of 1.08, with no warning. Passing a field descriptor around is an uncommon style, and we did not find it in public code.

## The fix

Two places in Dynamo skip the guard for these descriptors, both with a comment saying a descriptor's identity is not stable from one lookup to the next. We tested that claim: all 5,915 descriptors reachable in a running Python process with PyTorch imported returned the identical object on repeated lookup. The comment is true only of bound method-wrappers such as `x.__add__`, which are a different type.

The fix ([`upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch`](upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch), about 25 lines of code in three files) guards getset, member and wrapper descriptors the same way PyTorch already guards method descriptors. Our first version used a plain identity guard. Checking it against the surrounding code showed that guard could not be saved by PyTorch's compile cache, because getset descriptors cannot be pickled, and a test confirmed that a reloaded guard then accepted the wrong descriptor. The final version uses `BUILTIN_MATCH` and teaches the cache's pickler to save these descriptors by owner type and name. We also built and rejected a design that guards each use of a descriptor lazily: it left `is` comparisons wrong, because Dynamo evaluates `is` without consulting the descriptor.

| Check | Nightly | Nightly with Fix |
|---|---|---|
| guardcheck, 82 cases | 27 wrong | 3 wrong (all #196173) |
| Our 23 new PyTorch tests (16 guard, 7 serialization) | 18 fail | All pass |
| 14 PyTorch dynamo test files, 3 runs of 3,494 tests | Pre-existing flaky failures only, apart from the new tests | All 3,453 non-skipped tests pass in 2 runs; the same pre-existing flaky test fails in 1 |
| Guard check time with a descriptor input | 275 and 308 ns | 293 and 322 ns, within measurement noise |
| Project test suite (`tests/`, 51 tests) | 35 pass, 16 expected failures | 51 pass |

The flaky failures are three `test_recompiles.py` tests that fail on the unpatched nightly too. They depend on test order, and we reduced them to a two-test reproducer (see [`docs/PROJECT_LOG.md`](docs/PROJECT_LOG.md), session 4). The report explains the root cause, the rejected design and the benchmark in detail.

## Limitations

Everything was measured on one Mac, on CPU, with Python 3.13 and the `eager` backend, against a nightly pinned to November 28, 2026. guardcheck finds only what its 82 hand-written cases exercise, so a clean run does not prove that guards are complete. We ran 14 of PyTorch's dynamo test files rather than its full CI. The upstream issue and pull request are drafted in [`upstream/`](upstream) but have not been posted.

## Repository layout

| Path | Contents |
|---|---|
| `report.pdf`, `report.tex` | The written report and its LaTeX source |
| `guardcheck/` | The tool: case catalog, delivery channels, the comparison oracle, reports, and the command-line interface |
| `tests/` | Project test suite; tests whose fix a build lacks are marked as expected failures, so it passes on every build |
| `examples/` | The model-shaped wrong-loss example |
| `bench/` | Guard overhead benchmark |
| `upstream/` | The patch against PyTorch main and drafts of the issue, comment and pull request |
| `results/` | Every measurement in the report and this README |
| `docs/` | `PROJECT_LOG.md`, a session-by-session record of the work and of AI use; the course rules; the headline chart and the script that draws it |
| `research/` | The first probe scripts and the rejected design-2 prototype |
| `scripts/` | `quickstart.sh` (one-install demo), `setup_envs.sh` (all four environments), `reproduce.sh` (regenerate `results/`) |

## Full setup and reproduction

The report compares four PyTorch environments: 2.15.0, the nightly, the nightly with our fix, and the nightly with the rejected design. Building all four takes about 2.5 GB, and on Linux the 2.15.0 install from PyPI also pulls in CUDA libraries.

```bash
scripts/setup_envs.sh
```

```bash
.venv-nightly/bin/python -m guardcheck explain getset_descriptor.name.Tensor --channel closure
```

```bash
.venv-patched/bin/python -m guardcheck diff results/guardcheck/nightly.json results/guardcheck/patched.json
```

```bash
.venv-patched/bin/python -m pytest tests
```

Regenerate everything in `results/` (the PyTorch test comparison needs a PyTorch checkout at the nightly commit with the patch applied, passed as `PYTORCH_SRC`; set `SKIP_PYTORCH_TESTS=1` to skip it):

```bash
SKIP_PYTORCH_TESTS=1 scripts/reproduce.sh
```

The headline chart is drawn from the committed results by `python3 docs/assets/make_headline.py` (needs matplotlib).

| Command | Description |
|---|---|
| `list` | The case catalog |
| `env` | The PyTorch version, and which descriptor fixes the build has, detected by behavior |
| `run [--case GLOB] [--kind K] [--channel C] [--json F] [--markdown F]` | The full matrix; exits 1 if any run returns a wrong answer |
| `explain CASE [--channel C]` | One run in detail: verdict, reuse or recompile, guards on the value, the guard that failed, results |
| `diff BEFORE.json AFTER.json` | Cases fixed or broken between two builds, unneeded recompiles, compile counts |

A run's verdict is **STALE** (wrong answer: a missing guard), RECOMPILED (a guard on the value failed and Dynamo recompiled), RUNTIME (the compiled code reads the value at run time, so one compilation is correct for both), GRAPH_BREAK (Dynamo ran part of the function in plain Python), VACUOUS (the two values give the same answer, so the case proves nothing) or ERROR.

## AI use

This project was AI-aided. Session 1 (November 29) used Claude Fable 5.2 for the initial research; sessions 2 to 6 (November 30) used Claude Opus 5.5 in Claude Code to write the code, run the experiments and draft the report. Every AI-written file says so in its header, and [`docs/PROJECT_LOG.md`](docs/PROJECT_LOG.md) records what the models got right and wrong in each session.
