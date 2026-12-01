# Research log: gut check of the CS59 proposal (PyTorch #197811)

Date: 2026-11-29 (evening, ET). All commands were run in a Linux sandbox, CPU only, Python 3.13.18.

## 1. Sources examined

| What | How | Result |
|---|---|---|
| Course rubric | read the attached PDF | Due "before December 1". Writeup in PDF, plaintext or Markdown plus code. AI-aided projects must name the model and log its successes and failures. |
| Issue pytorch/pytorch#197811 | issue page + GitHub REST API | Open, opened 2026-09-20 by CaelusHu, 0 comments, no assignee. Labels: triaged, module: correctness (silent), oncall: pt2, module: dynamo, module: guards, dynamo-triaged. |
| PR #197845 (AnkitNakhawa) | PR page | "Fixes #197811". Adds a guard for method/wrapper descriptors. No reviewer comments visible. Open/closed state not confirmed. |
| PR #200438 (VimalN2005) | PR page | "Fixes #197811". Open since 2026-10-09, no reviews, 6 CI failures in test_subclasses attributed to the change. A bot flagged it as low priority for lacking an `actionable` linked issue. |
| PR #202891 (Light-yzc) | git history of main | Merged 2026-11-05 as commit fcba91cc, approved by williamwen42. Says "Fixes #202686" (Tensor subclass / `__torch_function__`), not #197811. |
| PyTorch main | shallow clone at 2c9eb074 (2026-11-29) | Source read directly; see section 3. |

Not read: the PR page for #202891 itself (rate limited); its content was taken from the merged commit message and diff.

## 2. Experiments

Environment A: `torch==2.15.0` from PyPI (git d0f2af8b), the newest stable release.
Environment B: the same install with the `torch/` part of commit fcba91cc applied (`research/fcba91cc_torch.patch`, applied cleanly with offsets).

Environment B is NOT main. `builder.py` on main has drifted by about 320 lines and main has a new `variables/descriptors.py`. A nightly wheel could not be installed here (download.pytorch.org is blocked in this sandbox), and overlaying main's Python frontend on the 2.15.0 binary fails at import.

### 2.1 Original reproducer (`research/probe_original_repro.py`)

| Environment | dynamic=True | dynamic=False | default |
|---|---|---|---|
| A: 2.15.0 | add=9, mul=9 (wrong) | wrong | wrong |
| B: 2.15.0 + fcba91cc | add=9, mul=18 (correct) | correct | correct |

### 2.2 Probe battery (`research/battery.py`)

43 value pairs, each delivered through 5 channels (closure cell, positional argument, mutated closure cell, global, default argument), `backend="eager"`. A case is WRONG when the compiled result for the second value differs from eager.

| Environment | cases wrong | notes |
|---|---|---|
| A: 2.15.0 | 22 of 43 | 1 case vacuous (the pair gives equal eager results) |
| B: 2.15.0 + fcba91cc | 2 of 43 | getset descriptor `.__name__`; member descriptor `.__get__(obj)` |

In both environments every case gave the same verdict on all 5 channels. The failure follows the kind of object, not the way it reaches the frame. Closure cells holding Python functions, builtins (`torch.add`, `operator.add`, `math.sin`), partials of builtins and nested closures were correct in both environments.

### 2.3 Residual probes in environment B (`research/probe_residual_descriptors.py`)

Raw `getset_descriptor` / `member_descriptor` objects passed as an argument to one compiled function, called with value a, then b, then a.

Wrong (1 compiled frame, stale result): getset `.__name__`, `is`, `==`, dict-key lookup, `hash()`, `str()`, `getattr(x, d.__name__)`; member `.__get__(obj)`, `.__name__`, `is`, `getattr(cfg, d.__name__)`; getset of a pure-Python type (`FunctionType.__code__` vs `.__defaults__`).

Correct: getset `.__get__(x)`, `.__doc__`, `id()`, `.__qualname__`, `.__objclass__`; the `__get__` method-wrappers of both kinds.

One crash: `member.__set__` then read raises an internal AssertionError in `store_attr`.

## 3. Static reading of main (2c9eb074)

- `variables/torch.py`, `BaseTorchVariable.create_with_source`: method descriptors now get `BUILTIN_MATCH` unless the source is constant. This is the fcba91cc change.
- `variables/builder.py`: `GetSetDescriptorType` returns `GetSetDescriptorVariable(value)` and `MemberDescriptorType` returns `MemberDescriptorVariable(value)`, both with no guard. The comment says descriptor identity is not stable across lookups.
- `variables/descriptors.py`: `__name__` and `__objclass__` are read through `getset_build` with no guard; `tp_richcompare_impl` constant-folds through `python_constant_richcompare_impl` with no guard; `GetSetDescriptorVariable.tp_repr_impl` does install `ID_MATCH`.
- No test or comment on main references #197811.

Inference, not yet a measurement: the residual in 2.3 probably survives on main, except `str()`/`repr()` of a getset descriptor.

## 4. Open items

1. Run `research/battery.py` and `research/probe_residual_descriptors.py` on the current nightly. This decides whether the residual is real on main.
2. Confirm the open/closed state of PR #197845.
3. Search for an existing report of unguarded getset/member descriptor inputs before filing one.

---

# Session 2: nightly check, tool, fix, evaluation (2026-11-30, ET)

All commands ran on macOS 15 (Darwin 24.6.0), Apple arm64, 10 cores, CPU only, Python 3.13.15 (via `uv`). Every statement below is **measured** unless marked *inferred*. Raw outputs are under `results/`.

## Environments

| name | torch | git | how built |
|---|---|---|---|
| stable | 2.15.0 | d0f2af8b | PyPI wheel |
| nightly | 2.16.0.dev20261128 | ddee8aab (nightly branch; main 579ecc58) | `download.pytorch.org/whl/nightly/cpu` |
| patched | same nightly | same | `upstream/0001-*.patch` (torch/ part) applied to site-packages |
| design2 | same nightly | same | `research/design2/apply_design2.py` applied to site-packages |

`scripts/setup_envs.sh` rebuilds all four. The `torch/_dynamo` tree of the nightly wheel is byte-identical to the PyTorch source at ddee8aab (`diff -rq`, only `CLAUDE.md` differs), so line numbers cited from the clone apply to the wheel.

## 1. Nightly check (the decision the handoff asked for)

`research/probe_original_repro.py` and `research/probe_residual_descriptors.py`, output in `results/probes/session2_probes_stable_then_nightly.txt`.

| probe | stable 2.15.0 | nightly |
|---|---|---|
| #197811 reproducer, all three `dynamic` settings | BUG (mul = 9) | ok (mul = 18) |
| residual descriptor probes (24) | 17 WRONG, 1 ERR | **13 WRONG** |

Decision: **path A**. The residual reproduces on main. On nightly `getset .__get__(x)` and `getset repr/str` became correct (fcba91cc guards the `__get__` method-wrapper; `tp_repr_impl` installs ID_MATCH); everything else in session 1's list is still stale. `TORCH_LOGS=guards` shows no guard at all on `L['d']`.

Session-1 "unexplained ok with one frame" results: guardcheck now classifies these. `getset .__qualname__`, `.__doc__` and wrapper `.__name__` are **RUNTIME** (one cache entry is correct for both values, no graph break: the attribute is read in the generated bytecode at run time). `getset .__objclass__` is stale once the pair has different owners (session 1's pair had the same owner).

The session-1 `member .__set__ then read` probe was itself flawed: it mutates shared state, so the eager reference run saw different starting values. guardcheck resets state before every call (`Case.reset`).

## 2. Root cause (static reading at ddee8aab, confirmed by experiment)

- `torch/_dynamo/variables/builder.py:2382-2391`, `VariableBuilder._wrap`: `GetSetDescriptorVariable(value)` and `MemberDescriptorVariable(value)` are built with no guard and no source. Comment: descriptor identity "is not guaranteed to be same for different attribute accesses".
- `torch/_dynamo/variables/functions.py:2931`, `SkipFunctionVariable.create_with_source`: wrapper/member descriptors skip the guard with the same justification. This is how `int.__add__` reaches a frame (`trace_rules.lookup(int.__add__)` is `SkipFunctionVariable`).
- `torch/_dynamo/variables/descriptors.py`: `__name__`/`__objclass__` via `getset_build` (no guard), `==` via `python_constant_richcompare_impl` (constant fold). `IS_OP` (`symbolic_convert.py:4574`) goes through generic compare handlers.

**The premise is false (measured).** Walking every type reachable through `gc.get_objects()` in a process with torch imported: 5,915 descriptor objects in type dicts (2,459 getset, 467 member, 549 wrapper, 634 method, 21 classmethod, 1,265 property, 464 tuplegetter, 97 pybind11 static property, 23 other). For every one, two `getattr(owner, name)` calls returned the identical object, and that object was the dict entry. Only bound method-wrappers (`x.__add__`) are fresh per lookup.

## 3. Duplicate search (GitHub, read-only, 2026-11-30)

`gh search issues --repo pytorch/pytorch` for "getset_descriptor guard", "member_descriptor guard", "GetSetDescriptorVariable", "MemberDescriptorVariable", "descriptor stale graph", "__slots__ descriptor compile wrong": no report of the residual. State of related items: #197811 open, 0 comments; #197845 open, "in progress" (maintainer requested changes), touches only method/wrapper descriptors in `torch.py`; #200438 open, "missing actionable issue"; #202891 merged; #202686 closed; #196173 open, high priority, actionable: identity comparison across two sources (see 5.3).

## 4. guardcheck (the tool)

82 cases (object kind x use site) x 7 delivery channels = 574 runs per build. Output in `results/guardcheck/`.

| build | STALE | RECOMPILED | RUNTIME | GRAPH_BREAK | ERROR | stale cases | compiled frames |
|---|---|---|---|---|---|---|---|
| stable | 336 | 98 | 35 | 98 | 7 | 48 | 611 |
| nightly | 189 | 287 | 28 | 70 | 0 | 27 | 814 |
| patched | **21** | 476 | 7 | 70 | 0 | **3** | 1003 |

- Channel independence (measured): for every case, all seven channels gave the same verdict on every build (`cases_with_channel_dependent_staleness` is empty). Confirms session 1 on a larger catalog: the bug follows the kind of object, not closures.
- stable -> nightly (`results/diffs/stable_to_nightly.json`): 23 cases fixed (method descriptors, method-wrappers, getset `__get__`/`repr`, classmethod descriptors, partial of a descriptor). **One regression:** `member_descriptor.eq.slots` was GRAPH_BREAK (correct) on 2.15.0 and is STALE on nightly. *Inferred cause:* the `descriptors.py` rewrite now traces `==` and constant-folds it.
- nightly -> patched (`results/diffs/nightly_to_patched.json`): 24 cases fixed, 0 broken, 21 runs (3 cases) went RUNTIME -> RECOMPILED: `getset_descriptor.qualname`, `getset_descriptor.doc`, `wrapper_descriptor.name`. These were correct before and now recompile once per distinct descriptor.
- Remaining stale on patched: `user_object.is`, `property.is`, `tuplegetter.is`. Probe `v is K1` with `K1` a global and `v` an argument is stale on all three builds for plain user objects, while `v is w` with both arguments is guarded. This is the class reported in #196173; not a descriptor bug. Out of scope.

## 5. Fix

### 5.1 Change (`upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch`)

`builder.py`: for getset and member descriptors, install `ID_MATCH` unless the source is constant, and keep the source on the variable. `functions.py`: in `SkipFunctionVariable.create_with_source`, install `ID_MATCH` for wrapper/member/getset/method descriptors; bound method-wrappers stay unguarded. Plus 16 tests in `test/dynamo/test_functions.py` in the style of fcba91cc's tests. Lint: `ruff==0.14.4` (PyTorch's pinned version) `check` and `format --check` clean on the three files. `spin fixlint` was not run (sparse checkout has no full lint setup).

### 5.2 Design decision, by experiment

| design | getset/member stale cases left | extra recompiles |
|---|---|---|
| 1: ID_MATCH at build time (chosen) | 0 | 3 cases (`__qualname__`, `__doc__`, wrapper `__name__`) |
| 2: lazy guards at 8 use sites (`research/design2/`) | 3: `getset is`, `member is`, `member ==` | 0 |

Design 2 cannot see `is`, because `IS_OP` never calls into the descriptor's variable tracker; it is exactly the "easy to leave incomplete" outcome the handoff warned of. Design 1 is complete for the catalog; its cost is one recompile per distinct descriptor value in uses Dynamo already read at run time, bounded by the recompile limit (default 8), after which Dynamo falls back to eager, which is still correct (*inferred* from the documented limit behavior, not measured here).

### 5.3 Regression tests

Upstream tests: `python -m pytest test/dynamo/test_functions.py -k "descriptor_guard or getter_wrapper_guard or member_wrapper_operation"` selects 23 tests (16 new, 7 from fcba91cc). Nightly: 13 failed, 10 passed. Patched: 23 passed.

Project suite (`tests/`, 51 tests, strict xfail where a build lacks a fix): stable 30 passed, 21 xfailed; nightly 35 passed, 16 xfailed; patched 51 passed.

## 6. PyTorch's own tests

14 files from `test/dynamo/` (functions, subclasses, misc, guard_serialization, guard_manager, recompiles, tp_getattro, tp_setattro, tp_slots, user_defined_object, repros, guard_exclusion, skip_guard_eval_unsafe, precompile_package), `pytest -n 5`, 3,487 tests per run (3,446 + 10 skipped + 31 xfailed on the patched build). Three runs per build, trimmed logs in `results/pytorch_tests/`.

| run | nightly failures | patched failures |
|---|---|---|
| 1 | 13 (the new tests) | 3 (`test_recompiles.py::test_nn_module_method_mutation_recompiles_method_{forward,helper,__call__}_mutation_code`) |
| 2 | 13 new + the same 3 | 0 |
| 3 | 13 new | the same 3 |

The 3 `test_recompiles` failures are a **pre-existing order-dependent bug**, independent of the fix (measured): replaying the xdist worker's exact order serially reproduces them on unpatched nightly. Bisected to a two-test reproducer that fails identically on nightly and patched:

```bash
cd test/dynamo
python -m pytest -c /dev/null --rootdir . \
  test_guard_manager.py::TagSafetyChecks::test_custom_metaclass_mro_first_item_mutation \
  test_recompiles.py::RecompileTests::test_nn_module_method_mutation_recompiles_method_forward_mutation_code
# 1 failed, 1 passed (the target passes alone)
```

The failing assertion is a stale result (2x instead of 9x after `Mod.forward.__code__` is reassigned). Root cause not investigated; *inferred* to involve the recursive-dict-tag guard optimization, since the trigger test assigns `Foo.__bases__` under `use_recursive_dict_tags_for_guards=True`.

`test_subclasses.py::SubclassTests::test_subclass_method_override`, which broke #200438, passes on the patched build.

## 7. Overhead (`bench/overhead.py`, `results/overhead/summary.json`)

Cache-hit path, 10 interleaved trials per build (5 with nightly first, 5 with patched first), each the median of 15 x 20,000 calls.

| workload | guard check nightly -> patched | compiled call nightly -> patched |
|---|---|---|
| descriptor argument (`d.__name__`) | 247 -> 293 ns (+46) | 3,679 -> 3,783 ns |
| member descriptor `__get__` | 282 -> 331 ns (+49) | 3,760 -> 3,763 ns |
| 3-layer MLP (control, identical guards) | 1,287 -> 1,289 ns (+2) | 16,358 -> 17,150 ns |

The run order biases single comparisons: with nightly measured first the control alone moved +94 ns. Counterbalanced, the added guard costs tens of nanoseconds per call, about 1% of a cache-hit call, and nothing on code without descriptor inputs. Compiled-call medians vary by several hundred ns between trials, so differences below that are noise.

## 8. ML example (`examples/ml_silent_wrong_answer.py`)

| example | stable | nightly | patched |
|---|---|---|---|
| A: two `Combine` blocks, `op=torch.Tensor.add` vs `torch.Tensor.mul` | WRONG (max abs err 2.55) | ok | ok |
| B: loss term weighted by a `dataclass(slots=True)` field via `field.__get__(w)` | WRONG | **WRONG** (KL term weighted 1.0 instead of 0.05; total 2.06 vs 1.08) | ok |

Example B uses a real Python feature (slotted dataclasses make fields member descriptors), but passing a field descriptor instead of a name string is an uncommon style; we did not find this pattern in a public codebase. A Tensor subclass dispatching on a descriptor in `__torch_function__` receives a bound method-wrapper (`Tensor.shape.__get__`), which fcba91cc already guards; we found no realistic subclass case for the residual.

## 9. Related work (short survey, not exhaustive)

- Dynamo's own tooling: `TORCH_LOGS=guards,recompiles`, `torch._dynamo.explain`, `CompileCounter`, `guard_fail_fn`/`guard_export_fn`, `tlparse`. They report what guards exist and why a recompile happened; none checks whether a guard is missing, because a missing guard produces no event.
- PyTorch fuzz-found issues in this class carry the `topic: fuzzer` label (e.g. #196173). We did not find a published fuzzer that targets guard completeness by differential reuse.
- Differential testing of compilers (Csmith, EMI) and of DL compilers (TVMFuzz, NNSmith) compare outputs across implementations. guardcheck's oracle compares one compiled function across *inputs that should not share a cache entry*, which targets the cache-validity check rather than code generation. *Inferred* novelty; a literature search beyond these well-known works was not done.
