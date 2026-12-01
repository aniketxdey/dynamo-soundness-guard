# AI use log

The course rubric asks AI-aided projects to name the specific model and record where it succeeded and failed. Add an entry for every working session. Keep entries factual: what was asked, what the model did, what turned out right, what turned out wrong, and how a human checked it.

## Session 1: proposal gut check (2026-11-29, evening ET)

- **Model:** Claude Fable 5.2 (`claude-fable-5-2`), in the Claude app with a cloud Linux workspace. Not Claude Code.
- **Task:** check every claim in the proposal and say whether to pivot.
- **Human verification so far:** none. Nobody on the team has rerun the scripts yet.

### Where the model succeeded

- Found that the proposal's motivating bug was already fixed on PyTorch main. It did this by reading the current source, tracing the changed lines through git history to commit `fcba91cc` (merged 2026-11-05), and noticing that the fix cited a different issue (#202686), which is why #197811 was still open.
- Reproduced the bug on stable 2.15.0 and showed that backporting the one commit fixes it.
- Wrote a 43-case probe battery that delivers each value pair through five channels. The battery showed that the failure does not depend on closures at all: every case gave the same verdict through a closure cell, an argument, a mutated cell, a global and a default argument. This contradicts the proposal's framing.
- Found a residual: raw getset and member descriptors still give stale results on 2.15.0 plus the fix.
- Read PyTorch's contribution rules and found constraints the proposal had not accounted for (an `actionable` label is required before a PR; the PR summary must be human-written; agents may not post on GitHub).

### Where the model failed or was limited

- Could not install a PyTorch nightly, because the nightly download host was blocked in its workspace. The residual finding is therefore unverified on main.
- Tried to approximate main by copying main's `torch/_dynamo` over the 2.15.0 install. This failed at import (`No module named 'torch._higher_order_ops.reinplace_trigger'`). The attempt was reverted.
- Authenticated GitHub API calls were refused in the session, so issue and PR data came from public page reads. Some PR page reads failed. The PR page for #202891 was never read, and the open/closed state of PR #197845 was not confirmed.
- The first version of the residual probe script crashed on a missing import (`torch._dynamo.testing`). Fixed on the second run.
- One battery case was badly designed: `dict.fromkeys` vs `dict.copy` gives equal eager results, so it cannot detect a stale graph. The battery's own vacuity check caught it. The case is still in the file and should be replaced.
- Several residual probes reported the right answer with only one compiled frame (for example `.__qualname__`, `.__objclass__`, wrapper descriptor `.__name__`). The model did not find out why. They may be graph breaks or run-time attribute reads, not guards. Treat these "ok" results as unexplained.
- The model read main's source and inferred that the residual probably survives there. That is a reading, not a measurement.

## Session 2: nightly check, tool, fix, evaluation, report (2026-11-30)

- **Model:** Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code (desktop app), working in this repository on the team's Mac. One long agentic session.
- **Task:** finish the project from the session-1 handoff: nightly check, `guardcheck`, test suite, fix, ML example, evaluation, writeup.
- **Human verification so far:** <!-- HUMAN: list what you reran yourselves, e.g. `scripts/reproduce.sh`, the upstream tests, and that you read both hunks of the patch. --> The team has not yet rerun anything from this session.

### Where the model succeeded

- Ran the nightly check that session 1 could not (nightly 2.16.0.dev20261128 installs here) and settled the main open question: the residual reproduces on main, so path A.
- Built `guardcheck` (82 cases, 7 channels, an oracle with five verdicts, guard attribution through `guard_export_fn`/`guard_fail_fn`, a `diff` command for fix attribution) and a 51-test pytest suite that passes on all three builds through strict xfails.
- Found more than the known residual: wrapper descriptors (`int.__add__`) are also unguarded, through a second copy of the same mistaken comment in `functions.py`; `member_descriptor ==` regressed from graph break on 2.15.0 to a stale result on nightly.
- Tested the premise behind both no-guard comments by measurement (5,915 descriptors, all identity-stable) instead of arguing from the source.
- Compared the two candidate fix designs by experiment, as the handoff asked, and kept the one that is complete.
- Traced the 3 `test_recompiles.py` failures to a pre-existing order-dependent bug with a two-test reproducer, instead of either ignoring them or blaming the fix.
- Caught a measurement bias in its own benchmark (run order moved the control by +94 ns) and counterbalanced it.

### Where the model failed or was limited

- Several tooling mistakes cost reruns: pytest imported the sparse `torch/` directory from the PyTorch clone instead of the installed wheel; `xdist` workers silently collected nothing because of the repo's `pytest.ini`; a zsh `$FILES` variable was not word-split, so one run tested nothing; `--timeout` was passed before `pytest-timeout` was installed. Each was caught because the run reported "no tests ran", not by foresight.
- A cleanup command deleted the raw verbose test logs after writing trimmed copies; the trimmed copies (FAILED lines and summaries) are all that remain.
- Its first catalog had two vacuous pairs (`getset .__doc__`, `getset __get__` on a function); its own test caught them.
- Two of its first test expectations were wrong for 2.15.0 (the `__get__` method-wrapper guard only arrived with fcba91cc; the `__set__` case crashes rather than going stale on 2.15.0). Fixed after running the suite on stable.
- First benchmark run crashed because the MLP's frame also contains the closure variable `mlp`.
- It initially read `v is K1` going stale for plain objects as a new general bug; a duplicate search showed it is #196173.
- The related-work section is short and based on well-known papers, not a literature search.
- The ML example B is realistic in mechanism but the coding style (passing a field descriptor) is uncommon; the model did not find it in a public codebase.
- The root cause of the pre-existing `test_recompiles` flake was not found.
- `spin fixlint` was not run; only PyTorch's pinned `ruff` on the changed files.
