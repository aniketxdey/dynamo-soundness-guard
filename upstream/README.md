# Upstream drafts

Everything meant for GitHub lives here as a draft. **Nothing in this folder has been posted.** PyTorch's `AI_POLICY.md` requires a human author who understands the change, AI content marked as such, and a maintainer-approved (`actionable`) issue before a PR. The team posts them from their own accounts.

| file | what | post when |
|---|---|---|
| `comment_197811.md` | comment on #197811: fixed on main by fcba91cc (#202891), still in 2.15.0, offer of the closure-factory regression test | first |
| `issue_descriptor_guards.md` | new bug report: getset/member/wrapper descriptors unguarded on nightly, with reproducer and root cause | after the comment; duplicate search recorded in the file header |
| `PR_DRAFT.md` | PR description for the fix | only after a maintainer marks the issue `actionable` |
| `0001-dynamo-guard-getset-member-wrapper-descriptors.patch` | the fix plus 23 tests (16 guard tests, 7 serialization tests), against main 579ecc58 (nightly ddee8aab) | with the PR, as a draft |

A fourth candidate report, not drafted: the pre-existing order-dependent stale result in `test_recompiles.py` (two-test reproducer in `docs/PROJECT_LOG.md`, session 4).

To apply the patch in a PyTorch checkout:

```bash
git apply upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch
python -m pytest test/dynamo/test_functions.py -k "descriptor_guard or getter_wrapper_guard or member_wrapper_operation"
python -m pytest test/dynamo/test_guard_serialization.py -k "descriptor_guard or mutable_owner_is_refused or raw_descriptors_require"
```
