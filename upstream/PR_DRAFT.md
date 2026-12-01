<!--
DRAFT pull request. Not opened. Open it only after a maintainer has labelled the
issue in issue_descriptor_guards.md `actionable` (or named themselves as
supporter). Open as a draft. The Summary must be written by a human.
Patch: upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch,
against main 579ecc58 (nightly ddee8aab).
-->

**Title:** [dynamo] Guard getset, member and wrapper descriptors by identity

## Linked issue or supporting maintainer

Fixes #<!-- HUMAN: issue number once labelled actionable -->

## BC-breaking?

No. Compiled code that read a descriptor's name, identity or field now recompiles when a different descriptor arrives, instead of returning the first descriptor's result.

## Summary (human written only)

<!-- HUMAN: write this yourselves, at most one paragraph, pointing to the issue. -->

## Agent details (if applicable)

> The following was drafted with Claude Code (Claude Opus 5.5). <!-- HUMAN: say what you checked, e.g. "We reread both hunks, reran the tests below and the reproducer in the issue." -->
>
> **Root cause.** `VariableBuilder._wrap` builds `GetSetDescriptorVariable` and `MemberDescriptorVariable` with no guard and no source, and `SkipFunctionVariable.create_with_source` skips the guard for wrapper and member descriptors. Both rely on the premise that descriptor identity is unstable across lookups. For these kinds it is stable: a descriptor lives in its owner's type dict, and `descr.__get__(None, owner)` returns the descriptor itself. Tracing then constant-folds `__name__`, `is`, `==`, `hash()` and member `__get__`/`__set__`, so a second descriptor reuses the first graph.
>
> **Change.** Guard getset and member descriptors the way #202891 guards method descriptors: normalize the source with `normalize_descriptor_source`, install `BUILTIN_MATCH` unless the source is constant, and keep the source on the variable. In `SkipFunctionVariable.create_with_source`, install `BUILTIN_MATCH` for wrapper/member descriptors; bound method-wrappers stay unguarded, because they are created fresh on every lookup. `GuardsStatePickler.reducer_override` reduces getset, member and wrapper descriptors by (owner, name) exactly as it already does for method and classmethod descriptors, including the immutable-owner requirement, so the new guards survive guard serialization.
>
> **Alternatives considered.** (1) Lazy guards at each use site in `variables/descriptors.py`, as `GetSetDescriptorVariable.tp_repr_impl` does already. A prototype guarded `__name__`, `__objclass__`, `hash`, `==`, `repr`, `__get__` and `__set__`. It avoided recompiles for uses read at run time (`__qualname__`, `__doc__`), but `d is A` stayed stale for both kinds, and so did `==` on member descriptors, because `IS_OP` is resolved outside the descriptor variable. (2) A plain `ID_MATCH`. Our first version used it. It fixes the in-process staleness, but getset descriptors cannot be pickled, and a guard saved and reloaded through `GuardsStatePickler` then accepted a different descriptor (the new serialization tests fail with it). `BUILTIN_MATCH` with the pickler change keeps behavior consistent with method descriptors.
>
> **Cost.** One identity leaf per sourced descriptor. On the cache-hit path, guard evaluation for a frame with a descriptor argument went from 275 to 293 ns and for a member-descriptor read from 308 to 322 ns (medians of 10 interleaved trials, macOS arm64); a no-descriptor control moved from 1,311 to 1,280 ns, so the difference is within noise. Uses that Dynamo already read at run time (`__qualname__`, `__doc__`, wrapper `__name__`) now recompile once per distinct descriptor value.
>
> **Test plan.**
>
> ```bash
> python -m pytest test/dynamo/test_functions.py -k "descriptor_guard or getter_wrapper_guard or member_wrapper_operation"
> ```
> 23 passed; on unpatched nightly 13 of them fail.
>
> ```bash
> python -m pytest test/dynamo/test_guard_serialization.py -k "descriptor_guard or mutable_owner_is_refused or raw_descriptors_require"
> ```
> 11 passed (7 new); on unpatched nightly 5 of them fail.
>
> ```bash
> python -m pytest -n 5 test/dynamo/test_functions.py test/dynamo/test_subclasses.py test/dynamo/test_misc.py test/dynamo/test_guard_serialization.py test/dynamo/test_guard_manager.py test/dynamo/test_recompiles.py test/dynamo/test_tp_getattro.py test/dynamo/test_tp_setattro.py test/dynamo/test_tp_slots.py test/dynamo/test_user_defined_object.py test/dynamo/test_repros.py test/dynamo/test_guard_exclusion.py test/dynamo/test_skip_guard_eval_unsafe.py test/dynamo/test_precompile_package.py
> ```
> Three runs per build, 3,494 tests each. Apart from the new tests (18 fail unpatched), the only failures were `test_recompiles.py::test_nn_module_method_mutation_recompiles_*_code` tests, in 2 of 3 unpatched and 1 of 3 patched runs, and once on unpatched nightly `test_repros.py::ReproTests::test_swap_tensors_after_discarded_attempt`. They are order-dependent and fail identically with and without this change after one specific earlier test:
>
> ```bash
> python -m pytest test/dynamo/test_guard_manager.py::TagSafetyChecks::test_custom_metaclass_mro_first_item_mutation test/dynamo/test_recompiles.py::RecompileTests::test_nn_module_method_mutation_recompiles_method_forward_mutation_code
> ```
>
> Otherwise 3,453 passed on the patched build in every run, including `test_subclasses.py::SubclassTests::test_subclass_method_override`.
>
> Lint: `ruff==0.14.4 check` and `ruff format --check` on the changed files are clean. <!-- HUMAN: run `spin fixlint` in a full checkout. -->
>
> This PR was authored with an AI assistant (Claude Code, Claude Opus 5.5).
