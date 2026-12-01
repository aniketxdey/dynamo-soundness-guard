# Guard soundness in torch.compile: CS59 final project (Mithun Mahesh, Aniket Dey)

Status after session 6 (2026-11-30): the course deliverables are complete and published at https://github.com/aniketxdey/dynamo-soundness-guard. Read `README.md`, then `docs/PROJECT_LOG.md`, before changing anything. Upstream contribution rules are in `upstream/README.md`.

## Rules that still hold

- **Never post to GitHub.** Drafts go in `upstream/`; a team member reviews, rewrites the `HUMAN` parts, and posts. PyTorch's `AI_POLICY.md` applies.
- **Keep `docs/PROJECT_LOG.md` current.** Add a dated session entry (Goal, What we did, results, files, AI use, Carried forward) whenever work changes the core code or contribution: `guardcheck/`, `tests/`, `bench/`, `examples/`, `research/`, `scripts/`, `upstream/` patch, or `results/`. Edits that only touch the report, Markdown docs or the log itself do not need an entry. Every claim names its command, build and output file; mark inferences *inferred*. Never date an entry other than the day the work happened.
- **Mark AI-written code** with a header comment.
- **Label builds.** stable (2.15.0), nightly (2.16.0.dev20261128), patched (nightly + `upstream/0001-*.patch`), design2 (rejected prototype). Results from different builds are never mixed.
- **Scope:** descriptor-like objects reaching a compiled frame; CPU; `backend="eager"`.

## Environments

`scripts/setup_envs.sh` builds `.venv-{stable,nightly,patched,design2}`. The PyTorch source used for the patch and its tests was a sparse clone at ddee8aab next to this repo (`../pytorch-src`), not part of the submission; recreate it with `git fetch --depth 1 --filter=blob:none origin ddee8aabc7a198636608327b97471dc6f767120c` and apply the patch. Run PyTorch's tests from `test/dynamo` with `-c /dev/null --rootdir .`, otherwise the checkout's `torch/` shadows the installed wheel.

## Open items

1. Team reruns `scripts/reproduce.sh` and reviews the patch; record it in `docs/PROJECT_LOG.md` (session 5, open item 1).
2. Post `upstream/comment_197811.md`, then `upstream/issue_descriptor_guards.md`; PR only after a maintainer marks the issue `actionable`.
3. Root cause of the pre-existing `test_recompiles` order dependence (two-test reproducer in `docs/PROJECT_LOG.md`, session 4).
4. Toward a paper: generate cases from Dynamo's tracker classes, add mutation-between-calls oracles, run continuously against nightlies, count bugs found.
