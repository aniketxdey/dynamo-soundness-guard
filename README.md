# Missing guards in `torch.compile`

COSC 59 final project, Dartmouth, Fall 2026. Mithun Mahesh and Aniket Dey.

**Report:** [`report/report.pdf`](report/report.pdf) (source: [`report/report.tex`](report/report.tex)).

TorchDynamo caches compiled graphs per code object and uses *guards* to decide when a cached graph may be reused. Two closures from one factory share a code object, so guards are all that separates their environments. We started from PyTorch issue #197811 (closures capturing `Tensor.__add__` vs `Tensor.__mul__` return the same answer) and found:

- #197811 is fixed on main (commit fcba91cc) but still ships in torch 2.15.0, and it was never closure-specific: the verdict is identical through seven ways a value can reach a frame.
- On the current nightly, **getset, member and wrapper descriptors** are still unguarded. One of these (`member_descriptor ==`) regressed after 2.15.0. In a model-shaped example the nightly weights a KL loss term by 1.0 instead of 0.05 with no warning.
- The cause is two code paths that skip the guard on the premise that descriptor identity is unstable. We measured it stable for all 5,915 descriptors in a running process. A fix of about 25 lines, following the guard PyTorch already uses for method descriptors and compatible with its guard serialization, corrects all of them, with 23 new tests. It keeps PyTorch's dynamo tests passing and costs at most a few tens of nanoseconds of guard evaluation when a descriptor is an input.

## What is here

| path | contents |
|---|---|
| `guardcheck/` | **the tool**: differential tester for guard soundness (82 cases x 7 delivery channels), with guard attribution and cross-build diffs |
| `tests/` | project test suite (51 tests; strict xfail on builds that lack a fix, so it passes on every build) |
| `examples/ml_silent_wrong_answer.py` | silent wrong answers in model-shaped code |
| `bench/` | guard overhead benchmark |
| `upstream/` | the patch against PyTorch main, and drafts of the issue, comment and PR (none posted) |
| `results/` | every measurement the report cites |
| `docs/` | `PROJECT_LOG.md` (session-by-session record of the work, every result with its command and files, and AI use), course rules |
| `research/` | session-1 probes (unchanged) and the rejected design-2 prototype |
| `scripts/` | `quickstart.sh` (one-install demo), `setup_envs.sh` (all four environments), `reproduce.sh` (regenerate `results/`) |

## For Prof. Bratus: quick demo

One command, one PyTorch install: about 150 to 250 MB to download and a few minutes to run. It installs the PyTorch nightly we measured, shows the wrong answers, applies our patch to that same install, shows them fixed, and runs our test suite. Needs [uv](https://docs.astral.sh/uv/) and git; works on macOS and Linux with Python 3.13.

```bash
scripts/quickstart.sh
```

Remove it afterwards with `scripts/quickstart.sh --clean`.

## Full setup

Needs [uv](https://docs.astral.sh/uv/) and about 2.5 GB for four PyTorch environments.

```bash
scripts/setup_envs.sh
```

```bash
.venv-nightly/bin/python -m guardcheck run --kind member_descriptor --channel closure --channel arg
```

```bash
.venv-nightly/bin/python -m guardcheck explain getset_descriptor.name.Tensor --channel closure
```

```bash
.venv-patched/bin/python -m guardcheck explain getset_descriptor.name.Tensor --channel closure
```

```bash
.venv-patched/bin/python -m guardcheck diff results/guardcheck/nightly.json results/guardcheck/patched.json
```

```bash
.venv-nightly/bin/python examples/ml_silent_wrong_answer.py
```

```bash
.venv-patched/bin/python -m pytest tests
```

Regenerate everything in `results/` (the PyTorch test comparison needs a PyTorch checkout at the nightly commit with the patch applied, passed as `PYTORCH_SRC`; set `SKIP_PYTORCH_TESTS=1` to skip it):

```bash
SKIP_PYTORCH_TESTS=1 scripts/reproduce.sh
```

### guardcheck commands

| command | does |
|---|---|
| `list` | the case catalog |
| `env` | torch version and which descriptor fixes the build has, measured by behavior |
| `run [--case GLOB] [--kind K] [--channel C] [--json F] [--markdown F]` | the matrix; exits 1 if any run is STALE |
| `explain CASE [--channel C]` | one run: verdict, reuse or recompile, guards on the value, failed guard, results |
| `diff BEFORE.json AFTER.json` | cases fixed or broken between two builds, spurious recompiles, compile counts |

Verdicts: **STALE** (wrong result: a missing guard), ERROR, VACUOUS (the pair cannot show staleness), GRAPH_BREAK, RECOMPILED (a guard on the value failed), RUNTIME (one entry correctly serves both values).

## Results at a glance

| build | stale runs / 574 | stale cases / 82 |
|---|---|---|
| torch 2.15.0 | 336 | 48 |
| nightly 2.16.0.dev20261128 | 189 | 27 |
| nightly + our fix | 21 | 3 (all the known identity-across-sources issue #196173) |

## AI use

AI-aided, as proposed. Session 1 (Nov 29) used Claude Fable 5.2 (research); sessions 2 to 6 (Nov 30) used Claude Opus 5.5 in Claude Code (engineering and writing). Every AI-written file carries a header saying so; `docs/PROJECT_LOG.md` records what the model got right and wrong in each session.
