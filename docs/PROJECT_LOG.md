# Project log

Mithun Mahesh and Aniket Dey, COSC 59 final project: guard soundness in `torch.compile` (TorchDynamo).

This log records the work session by session: what we set out to do, what we did, what we measured, which files it produced, and how the AI tools we used helped or failed. Every result names the command or file behind it; anything we inferred rather than measured is marked *inferred*. Raw outputs live under `results/`.

**Starting point.** On Nov 13 we proposed to the course (email to Professor Bratus) a study of how Dynamo guards captured values, motivated by PyTorch issue #197811: two closures from one factory capture `Tensor.__add__` and `Tensor.__mul__`, and the second silently reuses the first one's compiled graph. The plan had five parts: a survey of Dynamo's capture and guard machinery, a focused test suite, an instrumentation tool reporting which guard decided each reuse or recompile, one narrowly scoped fix with regression tests and an ML example, and an evaluation of correctness, compile counts and guard overhead. Generative AI mode: AI-aided (Claude Code), with AI-written code marked and a log of where the model succeeded and failed. That log is folded into the entries below.

**Builds used throughout.**

| name | torch | git | how built |
|---|---|---|---|
| stable | 2.15.0 | d0f2af8b | PyPI wheel |
| nightly | 2.16.0.dev20261128 | ddee8aab (nightly branch; main 579ecc58) | `download.pytorch.org/whl/nightly/cpu` |
| patched | same nightly | same | `upstream/0001-*.patch` (torch/ part) applied to site-packages |
| design2 | same nightly | same | `research/design2/apply_design2.py` applied to site-packages |

`scripts/setup_envs.sh` rebuilds all four. Results from different builds are never mixed.

---

## Session 1. Thursday, Nov 26: gut check of the proposal

**Goal.** Before writing any code, check every claim in the proposal against the current state of PyTorch and decide whether to pivot.

**Setup.** Linux sandbox, CPU only, Python 3.13.18. Claude Fable 5.2 (`claude-fable-5-2`) in the Claude app with a cloud workspace, not Claude Code.

### What we did

We started from the issue and worked outward. The rubric (`docs/cosc59-project-rules.pdf`) fixed the deadline ("before December 1") and the AI-logging requirement. Then we read the issue and every PR that claims to fix it:

| What | How | Result |
|---|---|---|
| Issue #197811 | issue page + GitHub REST API | Open since 2026-09-20, 0 comments, no assignee. Labels include `module: correctness (silent)`, `module: guards`. |
| PR #197845 (AnkitNakhawa) | PR page | "Fixes #197811". Guards method/wrapper descriptors. No reviewer comments visible; open/closed state not confirmed this session. |
| PR #200438 (VimalN2005) | PR page | "Fixes #197811". Open since 2026-10-09, no reviews, 6 CI failures in `test_subclasses`; flagged low priority for lacking an `actionable` issue. |
| PR #202891 (Light-yzc) | git history of main | Merged 2026-11-05 as commit `fcba91cc`, approved by williamwen42. Says "Fixes #202686", not #197811. |
| PyTorch main | shallow clone at `2c9eb074` | Source read directly (below). |

The surprise came from reading main: **the motivating bug is already fixed.** `fcba91cc` makes `BaseTorchVariable.create_with_source` (`variables/torch.py`) install `BUILTIN_MATCH` on method descriptors. Because it cited a different issue, #197811 was never closed. We confirmed this by experiment with `research/probe_original_repro.py`:

| Environment | dynamic=True | dynamic=False | default |
|---|---|---|---|
| A: 2.15.0 | add=9, mul=9 (wrong) | wrong | wrong |
| B: 2.15.0 + `fcba91cc` (`research/fcba91cc_torch.patch`) | add=9, mul=18 (correct) | correct | correct |

Environment B is *not* main: `builder.py` on main has drifted about 320 lines, a nightly wheel could not be downloaded in the sandbox, and overlaying main's Python frontend on the 2.15.0 binary failed at import.

Next we asked whether the proposal's framing (a *closure* bug) holds. `research/battery.py` delivers 43 value pairs through 5 channels (closure cell, positional argument, mutated closure cell, global, default argument) under `backend="eager"`:

| Environment | cases wrong | notes |
|---|---|---|
| A: 2.15.0 | 22 of 43 | 1 case vacuous (pair gives equal eager results) |
| B: 2.15.0 + `fcba91cc` | 2 of 43 | getset descriptor `.__name__`; member descriptor `.__get__(obj)` |

Every case gave the same verdict on all five channels in both environments. **The failure follows the kind of object, not closures.** Closure cells holding Python functions, builtins (`torch.add`, `operator.add`, `math.sin`), partials of builtins and nested closures were correct in both.

The two survivors pointed to a residual, so we probed raw descriptors directly with `research/probe_residual_descriptors.py` (one compiled function, called with a, b, a) in environment B:

- **Wrong** (one compiled frame, stale result): getset `.__name__`, `is`, `==`, dict-key lookup, `hash()`, `str()`, `getattr(x, d.__name__)`; member `.__get__(obj)`, `.__name__`, `is`, `getattr(cfg, d.__name__)`; getset of a pure-Python type (`FunctionType.__code__` vs `.__defaults__`).
- **Correct:** getset `.__get__(x)`, `.__doc__`, `id()`, `.__qualname__`, `.__objclass__`; the `__get__` method-wrappers of both kinds.
- **Crash:** `member.__set__` then read raised an internal `AssertionError` in `store_attr`.

Finally we read main to see why. In `variables/builder.py`, `GetSetDescriptorType` and `MemberDescriptorType` become `GetSetDescriptorVariable(value)` / `MemberDescriptorVariable(value)` with **no guard**, justified by a comment that descriptor identity is not stable across lookups. `variables/descriptors.py` reads `__name__`/`__objclass__` through `getset_build` with no guard and constant-folds `==` through `python_constant_richcompare_impl`; only `GetSetDescriptorVariable.tp_repr_impl` installs `ID_MATCH`. No test on main references #197811. *Inferred:* the residual survives on main, except `str()`/`repr()` of a getset descriptor.

We also read PyTorch's contribution rules: an issue labelled `actionable` is required before a PR, the PR summary must be human-written, and agents may not post on GitHub.

### Decision

Pivot, without abandoning the proposal: the method-descriptor case is fixed, so the "narrowly scoped fix" becomes the getset/member residual, and the tool must test object *kinds* across channels rather than closures specifically.

### AI use

- **Worked:** traced the fixed lines on main through git history to `fcba91cc` and explained why #197811 was still open; reproduced the bug and the backport; wrote the 43-case battery that overturned the closure framing; found the residual; surfaced the contribution rules the proposal had not accounted for.
- **Failed or limited:** could not install a nightly (download host blocked), so the residual was unverified on main; the main-over-2.15.0 overlay failed (`No module named 'torch._higher_order_ops.reinplace_trigger'`) and was reverted; authenticated GitHub calls were refused, so #202891's PR page was never read and #197845's state was unconfirmed; the first residual script crashed on a missing import; one battery case (`dict.fromkeys` vs `dict.copy`) was vacuous, caught by the battery's own vacuity check; several probes reported "correct" with one compiled frame (`.__qualname__`, `.__objclass__`, wrapper `.__name__`) without an explanation; the claim about main was a reading, not a measurement.

### Carried into session 2

1. Run the battery and residual probes on a real nightly: this decides whether there is anything left to fix.
2. Confirm the state of PR #197845.
3. Search for an existing report of the residual before filing one.

---

## Session 2. Friday, Nov 27: nightly check and root cause

**Goal.** Settle session 1's open question on a real nightly, then find the exact lines responsible.

**Setup.** From here on: the team's Mac, macOS 15 (Darwin 24.6.0), Apple arm64, CPU only, Python 3.13.15 via `uv`. Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code, working in this repository.

### What we did

We built the stable and nightly environments with `scripts/setup_envs.sh` and confirmed that the nightly wheel's `torch/_dynamo` tree is byte-identical to the PyTorch source at `ddee8aab` (`diff -rq`; only `CLAUDE.md` differs), so line numbers from our sparse source clone apply to the installed code.

Then we reran session 1's probes on both builds (output: `results/probes/session2_probes_stable_then_nightly.txt`):

| probe | stable 2.15.0 | nightly |
|---|---|---|
| #197811 reproducer, all three `dynamic` settings | BUG (mul = 9) | ok (mul = 18) |
| residual descriptor probes (24) | 17 WRONG, 1 ERR | **13 WRONG** |

**The residual reproduces on main.** On nightly, `getset .__get__(x)` and getset `repr/str` became correct (fcba91cc guards the `__get__` method-wrapper; `tp_repr_impl` installs `ID_MATCH`); the rest of session 1's list is still stale, and `TORCH_LOGS=guards` shows no guard at all on `L['d']`. Session 1's `member.__set__` crash turned out to be a flawed probe: it mutated shared state, so the eager reference run started from different values.

Next, the root cause, read at `ddee8aab` and confirmed by experiment:

- `torch/_dynamo/variables/builder.py:2382-2391` (`VariableBuilder._wrap`) builds `GetSetDescriptorVariable` / `MemberDescriptorVariable` with no guard and no source; the comment says descriptor identity "is not guaranteed to be same for different attribute accesses".
- `torch/_dynamo/variables/functions.py:2931` (`SkipFunctionVariable.create_with_source`) skips the guard for wrapper/member descriptors with the same justification. This is a **second, previously unreported gap**: it is how `int.__add__` reaches a frame unguarded.
- `torch/_dynamo/variables/descriptors.py` handles `__name__`/`__objclass__` via `getset_build` (no guard) and `==` by constant folding; `IS_OP` (`symbolic_convert.py:4574`) goes through generic compare handlers.

Both comments rest on one premise, so we measured it. Walking every type reachable from `gc.get_objects()` with torch imported found 5,915 descriptor objects in type dicts (2,459 getset, 467 member, 549 wrapper, 634 method, 21 classmethod, 1,265 property, 464 tuplegetter, 97 pybind11 static property, 23 other). For every one, two `getattr(owner, name)` calls returned the identical object, and it was the dict entry. **The premise is false**; only bound method-wrappers (`x.__add__`) are fresh per lookup.

Last, a read-only duplicate search (`gh search issues --repo pytorch/pytorch` for "getset_descriptor guard", "member_descriptor guard", "GetSetDescriptorVariable", "MemberDescriptorVariable", "descriptor stale graph", "__slots__ descriptor compile wrong") found no report of the residual. Related items: #197811 open, 0 comments; #197845 open, "in progress" with changes requested, touching only method/wrapper descriptors in `torch.py`; #200438 open, "missing actionable issue"; #202891 merged; #202686 closed; #196173 open, high priority, actionable (identity comparison across two sources; it becomes relevant in part 2).

### Decision

Path A from the session-1 plan: fix the residual on main. The fix must cover `builder.py` and `functions.py`.

### AI use

- **Worked:** installed and ran the nightly that session 1 could not reach; turned the premise in two source comments into a measurement over 5,915 objects instead of arguing from the source; found the wrapper-descriptor gap in `functions.py`.

### Carried forward

Build the tool (part 2) so the fix can be measured case by case rather than probe by probe.

---

## Session 3. Saturday, Nov 28: the tool, `guardcheck`

**Goal.** Replace ad-hoc probes with a differential tester that explains *why* each result happened: the instrumentation tool from the proposal.

### What we did

We wrote the `guardcheck/` package:

- `guardcheck/cases.py`: 82 cases, each an object kind times a use site (`kind.use_site.suffix`, e.g. `member_descriptor.eq.slots`), each with a value pair a, b and a `reset` hook so shared state is restored before every call (the lesson from session 1's `__set__` probe).
- `guardcheck/channels.py`: 7 delivery channels (closure, arg, mutated_cell, global, default_arg, attr, container).
- `guardcheck/oracle.py`: runs a, b, a eagerly and compiled with `backend="eager"`, and classifies each run as STALE (wrong result), RECOMPILED, RUNTIME (one cache entry is correct for both values), GRAPH_BREAK, VACUOUS or ERROR. Guard attribution comes from `guard_export_fn` / `guard_fail_fn`, compile counts from `CompileCounter`, graph breaks from `torch._dynamo.utils.counters`.
- `guardcheck/report.py` and `guardcheck/__main__.py`: terminal matrix, Markdown report, `explain` for one run, and `diff` between two builds' JSON outputs (fixed cases, broken cases, spurious recompiles, total frames).
- `guardcheck/env.py`: build fingerprint with behavioral flags (does this build guard method / getset-member / wrapper descriptors?), which the tests use to choose expectations.

82 cases × 7 channels = 574 runs per build. Results in `results/guardcheck/{stable,nightly}.{json,md,txt}`:

| build | STALE | RECOMPILED | RUNTIME | GRAPH_BREAK | ERROR | stale cases | compiled frames |
|---|---|---|---|---|---|---|---|
| stable | 336 | 98 | 35 | 98 | 7 | 48 | 611 |
| nightly | 189 | 287 | 28 | 70 | 0 | 27 | 814 |

Findings from the matrix:

- **Channel independence holds at scale:** on every build, every case gave the same verdict on all seven channels (`cases_with_channel_dependent_staleness` is empty).
- **stable → nightly** (`results/diffs/stable_to_nightly.json`): 23 cases fixed (method descriptors, method-wrappers, getset `__get__`/`repr`, classmethod descriptors, partial of a descriptor) and **one regression**: `member_descriptor.eq.slots` was GRAPH_BREAK (correct) on 2.15.0 and is STALE on nightly. *Inferred cause:* the `descriptors.py` rewrite now traces `==` and constant-folds it.
- **Session 1's unexplained "correct" probes are explained:** `getset .__qualname__`, `.__doc__` and wrapper `.__name__` are RUNTIME (the attribute is read in generated bytecode at run time); `getset .__objclass__` goes stale once the pair has different owners.
- **Out of scope:** `user_object.is`, `property.is`, `tuplegetter.is` are stale on every build. `v is K1` with `K1` a global and `v` an argument is stale even for plain user objects, while `v is w` with both as arguments is guarded. This is #196173, not a descriptor bug; the cases carry that note so reports separate them from unexplained staleness.

We also wrote the test suites: `tests/test_soundness.py` (16 soundness tests comparing compiled to eager with a normalizing `assert_same`) and `tests/test_guardcheck.py` (tests of the tool itself). `tests/conftest.py` marks a test strict-xfail when the build's fingerprint says the fix it needs is missing, so one suite runs on all builds.

### AI use

- **Worked:** designed the oracle's verdicts so "correct" no longer hides run-time reads; recognized `v is K1` as #196173 through the duplicate search.
- **Failed:** shell-hostile bracket case IDs had to be renamed to dot suffixes; the first catalog had two vacuous pairs (`getset .__doc__`, `getset __get__` on a function), caught by the tool's own tests; two first expectations were wrong for 2.15.0 (the `__get__` method-wrapper guard arrived only with `fcba91cc`; the `__set__` case crashes rather than going stale there), fixed after running on stable; an `assert_close` on strings was replaced by `normalize`; the first reading of `v is K1` as a new general bug was corrected to #196173.

### Carried forward

The matrix gives the fix a precise target: 27 stale cases on nightly, 24 of them descriptor cases.

---

## Session 4. Sunday, Nov 29: the fix, two designs, and PyTorch's tests

**Goal.** Write the narrowest complete fix, choose between the two candidate designs by experiment, and show it breaks nothing in PyTorch's own tests.

### What we did

**The fix** (`upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch`, 13 lines of code plus tests). In `builder.py`, getset and member descriptors get `ID_MATCH` unless their source is constant, and keep their source. In `functions.py`, `SkipFunctionVariable.create_with_source` gives wrapper/member descriptors `ID_MATCH`, lets bound method-wrappers pass (they really are fresh per lookup), and keeps `CLOSURE_MATCH` for everything else. 16 tests go into `test/dynamo/test_functions.py` in the style of `fcba91cc`'s tests. Lint: PyTorch's pinned `ruff==0.14.4` `check` and `format --check` are clean on the changed files; `spin fixlint` was not run (sparse checkout).

**Two designs, compared by experiment.** Design 1 guards at build time. Design 2 (`research/design2/apply_design2.py`) adds lazy guards at the 8 use sites that read a descriptor's properties. We applied each to its own nightly copy and ran the full matrix (`results/guardcheck/design2_descriptors_only.json`):

| design | getset/member stale cases left | extra recompiles |
|---|---|---|
| 1: `ID_MATCH` at build time (chosen) | 0 | 3 cases (`__qualname__`, `__doc__`, wrapper `__name__`) |
| 2: lazy guards at 8 use sites | 3: `getset is`, `member is`, `member ==` | 0 |

Design 2 cannot see `is`, because `IS_OP` never calls into the descriptor's variable tracker. We chose design 1. Its cost is one recompile per distinct descriptor in three uses that were already correct, bounded by the recompile limit (default 8), after which Dynamo falls back to eager, which is still correct (*inferred* from the documented limit behavior, not measured).

**Results on the patched build** (`results/guardcheck/patched.*`, `results/diffs/nightly_to_patched.json`):

| build | STALE | RECOMPILED | RUNTIME | GRAPH_BREAK | ERROR | stale cases | compiled frames |
|---|---|---|---|---|---|---|---|
| nightly | 189 | 287 | 28 | 70 | 0 | 27 | 814 |
| patched | **21** | 476 | 7 | 70 | 0 | **3** | 1003 |

24 cases fixed, 0 broken; the 21 runs (3 cases) that moved RUNTIME → RECOMPILED are the extra recompiles above. The 3 remaining stale cases are the #196173 ones.

**Regression tests.** `pytest test/dynamo/test_functions.py -k "descriptor_guard or getter_wrapper_guard or member_wrapper_operation"` selects 23 tests (16 new, 7 from `fcba91cc`): nightly 13 failed, 10 passed; patched 23 passed. Our own suite: stable 30 passed + 21 xfailed, nightly 35 + 16, patched 51 passed.

**PyTorch's own tests.** 14 files from `test/dynamo/` (functions, subclasses, misc, guard_serialization, guard_manager, recompiles, tp_getattro, tp_setattro, tp_slots, user_defined_object, repros, guard_exclusion, skip_guard_eval_unsafe, precompile_package), `pytest -n 5`, 3,487 tests per run, three runs per build. Trimmed logs: `results/pytorch_tests/run{1,2,3}_{nightly,patched}.txt`.

| run | nightly failures | patched failures |
|---|---|---|
| 1 | 13 (the new tests) | 3 (`test_recompiles.py::test_nn_module_method_mutation_recompiles_method_{forward,helper,__call__}_mutation_code`) |
| 2 | 13 new + the same 3 | 0 |
| 3 | 13 new | the same 3 |

The 3 `test_recompiles` failures appear on *unpatched* nightly too. Replaying the xdist worker's order serially reproduces them, and we bisected to a two-test reproducer that fails identically on nightly and patched:

```bash
cd test/dynamo
python -m pytest -c /dev/null --rootdir . \
  test_guard_manager.py::TagSafetyChecks::test_custom_metaclass_mro_first_item_mutation \
  test_recompiles.py::RecompileTests::test_nn_module_method_mutation_recompiles_method_forward_mutation_code
# 1 failed, 1 passed (the target passes alone)
```

It is a pre-existing, order-dependent stale result (2x instead of 9x after `Mod.forward.__code__` is reassigned). *Inferred* to involve the recursive-dict-tag guard optimization, since the trigger test assigns `Foo.__bases__` under `use_recursive_dict_tags_for_guards=True`; root cause not investigated. Also, `test_subclasses.py::SubclassTests::test_subclass_method_override`, the test that broke PR #200438, passes on the patched build.

### AI use

- **Worked:** compared the designs by building both instead of arguing; isolated the `test_recompiles` failures to a two-test reproducer rather than ignoring them or blaming the fix.
- **Failed:** several harness mistakes produced runs that tested nothing, each caught only because the run said "no tests ran": pytest imported the sparse checkout's `torch/` instead of the installed wheel (fixed by running from `test/dynamo` with `-c /dev/null --rootdir .`); the checkout's `pytest.ini` made xdist workers collect nothing (same fix); a zsh `$FILES` variable was not word-split (fixed with an array); `--timeout` was passed before `pytest-timeout` was installed. A cleanup command deleted the raw verbose logs after writing trimmed copies; only the trimmed copies remain.

### Carried forward

Measure what the fix costs, and show the bug matters in model code.

---

## Session 5. Monday, Nov 30: evaluation, write-up and release

**Goal.** Finish the proposal's evaluation (overhead, ML example), write the report and upstream drafts, and publish the repository.

### What we did

**Overhead** (`bench/overhead.py`, summarized by `bench/summarize_overhead.py` into `results/overhead/summary.json`). On the cache-hit path we timed guard evaluation alone (`guard_manager.check`) and a full compiled call: 10 interleaved trials per build (5 with nightly first, 5 with patched first), each the median of 15 × 20,000 calls.

| workload | guard check nightly → patched | compiled call nightly → patched |
|---|---|---|
| descriptor argument (`d.__name__`) | 247 → 293 ns (+46) | 3,679 → 3,783 ns |
| member descriptor `__get__` | 282 → 331 ns (+49) | 3,760 → 3,763 ns |
| 3-layer MLP (control, identical guards) | 1,287 → 1,289 ns (+2) | 16,358 → 17,150 ns |

The added guard costs tens of nanoseconds, about 1% of a cache-hit call, and nothing on code without descriptor inputs. Run order alone moved the control by +94 ns when nightly always ran first, which is why the trials are interleaved; compiled-call medians vary by several hundred ns between trials, so smaller differences are noise.

**ML example** (`examples/ml_silent_wrong_answer.py`):

| example | stable | nightly | patched |
|---|---|---|---|
| A: two `Combine` blocks, `op=torch.Tensor.add` vs `torch.Tensor.mul` | WRONG (max abs err 2.55) | ok | ok |
| B: loss term weighted by a `dataclass(slots=True)` field via `field.__get__(w)` | WRONG | **WRONG** (KL term weighted 1.0, not 0.05; total 2.06 vs 1.08) | ok |

Example B uses a real feature (slotted dataclass fields are member descriptors), but passing a field descriptor rather than a name is an uncommon style that we did not find in a public codebase. A Tensor subclass dispatching on a descriptor in `__torch_function__` receives a bound method-wrapper, which `fcba91cc` already guards.

**Related work** (short survey, not exhaustive). Dynamo's own tools (`TORCH_LOGS=guards,recompiles`, `torch._dynamo.explain`, `CompileCounter`, `guard_fail_fn`/`guard_export_fn`, `tlparse`) report which guards exist and why a recompile happened; none can report a *missing* guard, because a missing guard produces no event. PyTorch's fuzzer-found issues in this class carry `topic: fuzzer` (e.g. #196173). Compiler differential testing (Csmith, EMI) and DL-compiler fuzzing (TVMFuzz, NNSmith) compare outputs across implementations; guardcheck compares one compiled function across inputs that should not share a cache entry, targeting cache validity rather than code generation. *Inferred* novelty; no systematic literature search.

**Write-up and drafts.** `report.tex` (built with `tectonic` into `report.pdf`) covers the survey, the tool, findings, the fix, evaluation, limitations and AI use. `upstream/` holds unposted drafts for the team to post under PyTorch's AI policy: a comment on #197811 (`comment_197811.md`), a bug report for the residual (`issue_descriptor_guards.md`), and a PR description (`PR_DRAFT.md`). `scripts/reproduce.sh` regenerates every result in `results/`.

**Release.** We cleaned the repository for submission (`.gitignore` excludes the four venvs and build caches), published it at https://github.com/aniketxdey/dynamo-soundness-guard, and put the link into the report. A fresh clone from GitHub passes all three test suites with the counts above, reproduces `results/guardcheck/patched.json` exactly (574 runs, 0 differences), and builds the report.

### AI use

- **Worked:** caught a measurement bias in its own benchmark and counterbalanced it; kept every claim tied to a command and an output file.
- **Failed:** the first benchmark crashed because the MLP's frame also holds the closure variable `mlp` (arguments and frame locals were then passed separately); an attempt to silence lint inside `research/design2/apply_design2.py` altered its string templates and was reverted (the script was re-verified to reproduce the prototype); the related-work section is based on well-known papers rather than a search; the report first said "11-line fix" (it is 13 lines of code) and was corrected.

### Open at the end of the day

1. Post `upstream/comment_197811.md`, then `upstream/issue_descriptor_guards.md`; open the PR only after a maintainer labels the issue `actionable`. The patch targets the nightly and may need rebasing.
2. Root cause of the pre-existing `test_recompiles` order dependence (reproducer in session 4).
3. Toward a paper: generate cases from Dynamo's tracker classes instead of by hand, add oracles for mutation between calls (the class of #196173 and the `__code__` flake), and run continuously against nightlies to count real bugs found.

---

## Session 6. Monday, Nov 30 (evening): reworking the fix for guard serialization, and a quick demo

**Goal.** Check the fix against PyTorch's own conventions, fix what that turns up, and make the project runnable with a single PyTorch install.

### What we did

**Checking the neighboring code.** Reading the code around our change, we noticed that PyTorch guards method and classmethod descriptors with `BUILTIN_MATCH` on a source normalized by `normalize_descriptor_source` (the `ClassMethodDescriptorType` branch of `variables/builder.py`, and `fcba91cc` in `variables/torch.py`), while our session-4 fix used a plain `ID_MATCH`. The reason matters for guard serialization (PyTorch's compile cache): `ID_MATCH` is in `CheckFunctionManager.UNSUPPORTED_SERIALIZATION_GUARD_TYPES` unless the guarded value pickles by reference (`is_portable_identity_guard` in `guards.py`), and `pickle.dumps(torch.Tensor.shape)` and `pickle.dumps(function.__code__)` both raise `TypeError`. `GuardsStatePickler.reducer_override` already saves method descriptors by (owner type, name), but not getset, member or wrapper descriptors.

**Reproduced before fixing.** We added tests to PyTorch's `test/dynamo/test_guard_serialization.py`: three getset/member/wrapper descriptors of immutable builtin types in `_RAW_DESCRIPTORS` (pickler round trip), and four tests that compile a function with a descriptor argument, save and reload its guards, and check the reloaded guard accepts the original descriptor and rejects a different one (getset, member, wrapper), or refuses a member descriptor of a mutable user class. With the session-4 `ID_MATCH` fix, 5 of them failed: the getset descriptor could not be pickled (`cannot pickle 'getset_descriptor' object`), and **a guard reloaded from the cache accepted the wrong descriptor** (`Booleans mismatch: True is not False`), so the silent wrong answer came back after a save and reload.

**The reworked fix** (`upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch`, regenerated from the PyTorch clone). `builder.py`: getset and member descriptors get `normalize_descriptor_source` and `BUILTIN_MATCH` (skipped for constant sources), with the normalized source kept on the variable, and the helper's type annotation widened. `functions.py`: wrapper/member descriptors in `SkipFunctionVariable.create_with_source` get `BUILTIN_MATCH`; bound method-wrappers stay unguarded. `guards.py`: `reducer_override` reduces getset, member and wrapper descriptors by (owner, name), with the same immutable-owner requirement as method descriptors. About 25 lines of code in three files (most of the growth is two type lists), plus 23 tests (the 16 from session 4 and 7 serialization tests). The wrapper serialization test first called `d(2, 3)`, which graph-breaks and makes the test file's simplified capture harness raise `SpeculationRestartAnalysis`; it now checks `d is int.__add__`. PyTorch's pinned `ruff==0.14.4` `check` and `format --check` are clean on all five changed files, and the patch applies cleanly to the nightly wheel.

| check | nightly | patched (reworked) |
|---|---|---|
| serialization tests (`test_guard_serialization.py -k "descriptor_guard or mutable_owner_is_refused or raw_descriptors_require"`, 11 selected) | 5 failed | 11 passed |
| guard tests (`test_functions.py -k "descriptor_guard or getter_wrapper_guard or member_wrapper_operation"`, 23 selected) | 13 failed | 23 passed |
| guardcheck, 574 runs (`results/guardcheck/patched.*`) | 27 stale cases | 3 stale cases (#196173), verdicts identical to the session-4 fix run for run; value guards now read `BUILTIN_MATCH` |
| project suite (`tests/`) | 35 passed, 16 xfailed | 51 passed |

One project test asserted the guard name `ID_MATCH`; `tests/test_guardcheck.py` now accepts either identity guard. Stable still gives 30 passed, 21 xfailed.

**PyTorch's tests, rerun** (14 files, now 3,494 tests per run, `pytest -n 5`; trimmed logs in `results/pytorch_tests/run{1,2,3}_{nightly,patched}.txt`, replacing the session-4 logs):

| run | nightly failures | patched failures |
|---|---|---|
| 1 | 18 new + 3 `test_recompiles` | 2 `test_recompiles` (`__call__`, `forward`) |
| 2 | 18 new | 0 |
| 3 | 18 new + 3 `test_recompiles` + `test_repros.py::ReproTests::test_swap_tensors_after_discarded_attempt` | 0 |

The `test_recompiles` failures are the pre-existing order-dependent bug from session 4. The `test_repros` failure appeared once, on unpatched nightly only. In every run the patched build passed all other 3,453 non-skipped tests.

**Overhead, rerun** (`results/overhead/`, 10 interleaved trials per build, replacing the session-5 numbers):

| workload | guard check nightly → patched | compiled call nightly → patched |
|---|---|---|
| descriptor argument (`d.__name__`) | 275 → 293 ns (+18) | 3,703 → 3,664 ns |
| member descriptor `__get__` | 308 → 322 ns (+14) | 3,708 → 3,763 ns |
| 3-layer MLP (control) | 1,311 → 1,280 ns (−31) | 16,802 → 16,821 ns |

The control moved by more than the descriptor workloads, so the added guard's cost is within the noise of a few tens of nanoseconds; session 5's +46/+49 ns for `ID_MATCH` was within the same noise (*inferred*: both guards add one identity leaf).

**Quick demo.** The full setup installs PyTorch four times (about 2.5 GB). `scripts/quickstart.sh` installs only the measured nightly into `.venv-quick` (about 140 MB to download on macOS), shows the wrong answers, applies the patch to the same install, shows them fixed, and runs the project suite; `--clean` removes it. Its first test run printed WRONG both before and after "applying" the fix: since the folder became a git repository, `git apply` run inside `site-packages` resolved the patch's paths against the repository root and skipped every file without an error. `scripts/setup_envs.sh` had the same latent bug. Both now set `GIT_CEILING_DIRECTORIES` so git does not find the outer repository, and check that the patch landed. Final demo run: loss example WRONG → ok, descriptor cases 24 wrong → 0, project suite 51 passed; about a minute with a warm download cache. Rerunning `setup_envs.sh` reports the fix applied to `.venv-patched` and detects all three fixes by behavior.

The report, `README.md` (a quick-demo section for Prof. Bratus) and the upstream drafts were updated to match. Later the same evening the report moved from `report/` to the repository root (`report.tex`, `report.pdf`), `CLAUDE.md` was removed, and `scripts/quickstart.sh` now points to `report.pdf`.

### AI use

- **Worked:** found the serialization problem by reading the neighboring code, and wrote a test that reproduced it before changing the fix; found the silent `git apply` failure by running the demo end to end rather than trusting the script.
- **Failed:** the session-4 fix had missed the neighboring convention, and its PR draft had argued that `BUILTIN_MATCH` was unnecessary for these sources; the first wrapper serialization test used a call that graph-breaks; the first demo run looked like a success apart from its results, and only reading the output caught it.

### Carried forward

1. Session 5's open items still hold.
2. *Noticed, not tested:* `BaseTorchVariable.create_with_source` in `variables/torch.py` also skips guards for wrapper and member descriptors ("Don't need to guard on wrappers"). guardcheck's catalog found nothing stale through that path, but we did not check whether any torch-namespace descriptor reaches it.

---

## Session 7. Tuesday, Dec 1: auditing the code before submission

**Goal.** Read the tool, scripts, benchmark and tests once more for silent bugs, and check that every committed result still matches the code that produced it.

**What still held.** The project suite passes on every build (stable 30 passed and 21 expected failures, nightly 35 and 16, patched 51). The patch in `upstream/` is byte-identical to `git diff` in the PyTorch checkout. In the saved matrices no run is VACUOUS while compiled and eager disagree, no rendered result contains a memory address, no case is stale in some channels and sound in others, and the only ERROR runs are the seven `member_descriptor.set.slots` runs on stable (the known Dynamo crash). The loss example is WRONG on stable (A) and nightly (B) and correct on patched.

**A silent bug in `guardcheck diff`.** It counted a case as *broken* only when it went from a sound verdict to STALE. `member_descriptor.set.slots` goes from ERROR on stable to STALE on nightly, so `results/diffs/stable_to_nightly.json` listed one broken case although the report names two regressions; we had found the second by reading the matrices. `guardcheck/report.py` now counts any change to STALE as broken, `tests/test_guardcheck.py::test_diff_counts_every_change_to_stale_as_broken` covers it, and both diff files were regenerated: stable → nightly now lists `member_descriptor.eq.slots` and `member_descriptor.set.slots`; nightly → patched is unchanged (24 fixed, 0 broken).

**Smaller fixes.** `scripts/reproduce.sh` ran PyTorch's tests once into `latest_*.txt`, while the reported numbers come from three runs per build; it now writes `run{1,2,3}_{nightly,patched}.txt` itself. The RECOMPILED docstring in `guardcheck/oracle.py` claimed a guard *on the value* failed, which the classifier does not check; it now says a guard failed and points to `recompile_reasons`. `research/` (the session-1 probes and the design-2 patcher, kept as run) is excluded from ruff, and `docs/assets/make_headline.py` was formatted; the chart it draws is byte-identical.

### AI use

- **Worked:** checked the saved results against each verdict's definition instead of rereading the code, which is how the diff gap showed up.
- **Failed:** the gap had been there since session 3; the model wrote the second regression into the report by hand without noticing that its own tool did not report it.

### Carried forward

Unchanged from session 6.
