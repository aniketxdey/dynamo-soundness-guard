# Guard soundness in torch.compile: CS59 final project and PyTorch contribution

You are picking up a project for Mithun Mahesh and Aniket Dey (Dartmouth COSC 59, Prof. Sergey Bratus). One research session has been done; no project code exists yet. This file is the whole briefing. Read it, then `docs/RESEARCH_LOG.md`, before doing anything.

## Ask the team these first

1. **Deadline.** The rubric says projects are due "before December 1" (grades go to the Registrar at noon on December 2). This handoff was written just after midnight on November 30. Ask whether that deadline stands or there is an extension. Everything below is ordered so the course submission is safe first.
2. **Professor's reply.** The proposal was emailed on November 13. Ask whether he sent an ACK or suggestions; nobody has told us.
3. **The pivot.** The proposal needs to change (next section). Confirm the team agrees, and suggest they tell the professor in one short email.

## What changed since the proposal

The proposal (`docs/ORIGINAL_PROPOSAL.txt`) planned to study PyTorch issue #197811 and fix "a closure/guard case that is still unresolved". The research session found:

- **The motivating bug is fixed on main.** Commit `fcba91cc` (PR #202891, merged 2026-11-05, approved by williamwen42) guards method descriptors. It cited issue #202686, so #197811 was never closed: at the time of the session it was open, unassigned, with zero comments.
- **The bug still ships.** It reproduces on stable 2.15.0, the newest release at the time.
- **It is not a closure bug.** A 43-case battery gave the same verdict for every case whether the value arrived through a closure cell, an argument, a mutated cell, a global or a default argument. The failure follows the kind of object, not the way it reaches the frame. Closure cells holding ordinary functions are guarded correctly.
- **A residual exists on 2.15.0 plus the fix.** Raw `getset_descriptor` and `member_descriptor` objects are still unguarded. Reading `.__name__`, `is`, `==`, `hash()`, dict-key lookup, and a member descriptor's `.__get__(obj)` reuse a stale graph.
- **The residual is unverified on main.** Main's source still builds both kinds with no guard, but the descriptor code was rewritten after 2.15.0 (`torch/_dynamo/variables/descriptors.py` is new). The session could not install a nightly. This is the single most important open fact.

## Goals, in priority order

1. **A submittable course project.** A writeup (Markdown or PDF, never Word or a Google Doc link) plus code as a repo link or tarball.
2. **The novel part: a guard-soundness checker.** A tool that finds missing guards by differential testing and reports which guard decided each reuse or recompile. This is the "tool of your own" the rubric asks for.
3. **An upstream contribution.** Close #197811 with evidence, and fix the residual if it is real on main.
4. **A base for later research.** The team hopes this leads to a publication.

Be candid with the team about two of their stated hopes. A PR cannot be merged within the course deadline; see the contribution rules below. And a single guard fix is not a NeurIPS or ICLR paper. The checker, extended across all guard types with a count of bugs found, could suit a software-engineering or systems venue or a workshop. Related work has not been surveyed yet; do that before claiming novelty. Other people are filing bugs in this class (for example #201369, a missing guard on a caught `KeyError`), so being systematic is what would make this new.

## The research question, restated

A closure is code plus an environment. Dynamo's compile cache hangs off the code object, so two closures from one factory share a cache. Guards are how Dynamo tells their environments apart. A guard is attached to a *source*, a path from the frame to a value, and the builder picks which guard to install from the value's type. The question for the writeup: for which kinds of captured values does the builder pick a guard that is too weak, and how can that be detected mechanically?

## Do this first: the nightly check

It takes a few minutes and decides the shape of the project.

```bash
python -m venv .venv-nightly && source .venv-nightly/bin/activate
pip install --pre torch --index-url https://download.pytorch.org/whl/nightly/cpu
python research/probe_original_repro.py
python research/battery.py nightly
python research/probe_residual_descriptors.py
```

Record the torch version, git hash and full output in `docs/RESEARCH_LOG.md`.

- **Residual reproduces:** go down path A (tool, plus issue and fix).
- **Residual does not reproduce:** go down path B (tool, plus a table showing which commit fixed which case, plus a regression-test contribution for #197811). Do not hunt for a different bug to fix unless the team asks; the checker is the project either way.

## Deliverables

| # | Deliverable | Notes |
|---|---|---|
| 1 | Survey | How Dynamo intercepts frames, traces bytecode symbolically, builds the FX graph, and installs guards on sources. Write it from the source at a pinned commit and cite file paths. Cover the existing tools too: `TORCH_LOGS=guards,recompiles`, `torch._dynamo.explain`, compile counters. |
| 2 | `guardcheck` tool | Grow `research/battery.py` into a package with a CLI. Dimensions: object kind, delivery channel, use site. Oracle: compiled results for values a, b, a must equal eager. Report reuse vs recompile and the guard that failed. Keep the vacuity check (a pair whose eager results are equal proves nothing). |
| 3 | Test suite | Captured functions, method descriptors, getset and member descriptors, mutated cells, repeated calls. Pytest, CPU, `backend="eager"`. |
| 4 | Fix and regression tests | Path A only. See the design notes below. |
| 5 | ML example | Show a silent wrong answer in something that looks like real code. The session's example (`getattr(cfg, d.__name__)` over a `__slots__` config) is contrived. Look for a realistic one, for instance a Tensor subclass whose `__torch_function__` dispatches on the descriptor. If none exists, say so in the writeup. |
| 6 | Evaluation | Correctness before and after, on stable, nightly and patched nightly. Compilation counts. Guard overhead of the added check. PyTorch's own dynamo tests still passing. |
| 7 | Writeup | Include a limitations section and the AI log. |

Suggested layout: `guardcheck/` (tool), `tests/`, `docs/` (writeup, logs), `research/` (session 1 scripts, kept as they were), `upstream/` (drafts for GitHub, never posted by you).

## Fix design notes (path A)

Relevant code on main at commit `2c9eb074` (2026-11-29); line numbers will drift:

- `torch/_dynamo/variables/builder.py` around 2382 to 2391: `GetSetDescriptorType` and `MemberDescriptorType` return their variable with no guard. A comment claims descriptor identity is not stable across lookups.
- `torch/_dynamo/variables/torch.py` around 593: the merged fix, `BUILTIN_MATCH` for method descriptors unless the source is constant.
- `torch/_dynamo/variables/descriptors.py`: `DescriptorVariable.tp_members` reads `__name__` and `__objclass__` with no guard; comparisons constant-fold through `python_constant_richcompare_impl`; `GetSetDescriptorVariable.tp_repr_impl` already installs `ID_MATCH`.
- Tests added by the merged fix, in `test/dynamo/test_functions.py`: `test_tensor_method_descriptor_guard`, `test_tensor_getter_wrapper_guard`, `test_member_getter_wrapper_guard`, `test_member_wrapper_operation_guard`. Follow their style.

Two candidate designs. Decide by experiment, and record why.

1. Install `ID_MATCH` when a getset or member descriptor is built from a non-constant source. Precedent: the merged fix puts `ID_MATCH` on a method-wrapper's `__self__`, which is exactly such a descriptor.
2. Install guards lazily at each use site, as `tp_repr_impl` does. This matches the direction of recent work in `descriptors.py` but is easy to leave incomplete.

Known hazard: PR #200438 tried a broad guard and broke `test/dynamo/test_subclasses.py::SubclassTests::test_subclass_method_override`, because a guard source (`type(L['x']).__mro__[2].sum`) could not be evaluated. Run `test_subclasses.py`, `test_functions.py`, `test_misc.py` and the descriptor and guard tests before believing any fix.

For Python-only work on PyTorch without compiling C++, use `./tools/nightly.py checkout -b <branch>` in a PyTorch clone (see its `CONTRIBUTING.md`, "Nightly Checkout & Pull"). No C++ change is expected; do not promise one in the writeup.

## If things go wrong

| Situation | What to do |
|---|---|
| Residual is not on main | Path B. The result becomes the tool and the fix-attribution table. |
| The fix breaks existing tests | Narrow the guard to guardable sources, or switch to use-site guards. If neither holds, ship a documented bug report instead of a fix and explain the obstacle. |
| The checker finds nothing new on nightly | Report that plainly. Show what it finds on 2.15.0 and that each finding maps to a later fix. A clean result on main is still a result. |
| No maintainer responds in time | Expected. The course submission does not depend on it. Leave the drafts in `upstream/`. |
| Time runs out | Cut in this order: ML example, overhead measurement, fix. Never cut the nightly check, the writeup, the limitations section or the AI log. |

## PyTorch contribution rules

These come from PyTorch's `CONTRIBUTING.md`, `AI_POLICY.md` and PR template, read at commit `2c9eb074`. Reread them before drafting anything.

- **You never post to GitHub.** No issues, comments or PRs unless the team has reviewed and approved the exact text. Write drafts into `upstream/`. PyTorch does not accept contributions from fully autonomous agents.
- **A PR needs an issue labelled `actionable`**, or a named maintainer who agreed to it. Otherwise it is closed automatically. #197811 did not carry that label. A new issue must wait for a maintainer to triage it.
- **The PR summary must be written by a human.** AI output goes under "Agent details" or in a quote or code block, with human commentary beside it.
- **PRs open as drafts** and must pass `spin fixlint`.
- **Search for duplicates** before drafting an issue or PR.
- When working inside a PyTorch clone, that repository's own `CLAUDE.md` applies too.

The realistic upstream sequence: (1) the team comments on #197811 with the evidence that `fcba91cc` fixed it and offers a closure-cell regression test; (2) on path A, the team files a short issue for the residual with a minimal reproducer; (3) a draft PR follows only after a maintainer marks an issue `actionable`.

## How to work

- **Log every claim.** Each finding goes in `docs/RESEARCH_LOG.md` with the command, the environment (torch version and git hash, Python version) and the result. Mark each statement as measured or inferred. Never upgrade an inference to a fact in the writeup.
- **Mark AI-written code.** The proposal promised this. Put a short header comment on each AI-written file or block, and keep `docs/AI_LOG.md` current with what you got right and wrong each session. The team verifies the final fix themselves.
- **Pin versions.** Record the exact nightly used. Results on 2.15.0, on 2.15.0 plus the backport, and on nightly are three different things; keep them labelled.
- **Stay in scope.** One family: descriptor objects reaching a compiled frame. CPU only, `backend="eager"`, so graph capture is isolated from code generation.
- **Report limits plainly.** If a test fails, a result is missing or a claim could not be checked, say so in the writeup.

## Known gaps from session 1

- Residual not verified on main (above).
- Open or closed state of PR #197845 not confirmed. The PR page for #202891 was not read; its content came from the merged commit.
- One battery case is vacuous (`dict.fromkeys` vs `dict.copy`); replace it.
- Several residual probes returned correct results with a single compiled frame, unexplained. Find out whether those are graph breaks before counting them as sound.
- The 2.15.0 plus backport environment was made by applying `research/fcba91cc_torch.patch` to an installed 2.15.0 with `patch -p1` from `site-packages`. It is not main.
- No related-work search has been done.

## Files in this handoff

| Path | What it is |
|---|---|
| `docs/ORIGINAL_PROPOSAL.txt` | The proposal email, the inspiration note and the team's direction, unedited. |
| `docs/cosc59-project-rules.pdf` | The course rubric. |
| `docs/RESEARCH_LOG.md` | Session 1 sources, experiments and results. |
| `docs/AI_LOG.md` | Model successes and failures, required by the rubric. |
| `research/probe_original_repro.py` | The #197811 reproducer. |
| `research/battery.py` | The 43-case, 5-channel probe. Usage: `python battery.py <tag>`; writes `battery_<tag>.json` to the current directory. |
| `research/probe_residual_descriptors.py` | Use-site probes for raw getset and member descriptors. |
| `research/fcba91cc_torch.patch` | The `torch/` part of the merged fix, for backporting onto 2.15.0. |
| `research/results/` | Battery output for 2.15.0 and for 2.15.0 plus the backport. |
| `upstream/` | Empty. Drafts for GitHub go here. |
