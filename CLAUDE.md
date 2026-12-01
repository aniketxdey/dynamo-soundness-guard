# Guard soundness in torch.compile: CS59 final project (Mithun Mahesh, Aniket Dey)

Status after session 2 (2026-11-30): the course deliverables are complete. Read `README.md`, then `docs/RESEARCH_LOG.md` (session 2), before changing anything. The session-1 briefing is preserved in `docs/HANDOFF_SESSION1.md`; its rules on upstream contribution still apply.

## Rules that still hold

- **Never post to GitHub.** Drafts go in `upstream/`; a team member reviews, rewrites the `HUMAN` parts, and posts. PyTorch's `AI_POLICY.md` applies.
- **Log every claim** in `docs/RESEARCH_LOG.md` with command, environment and result; mark inferences. Add an entry to `docs/AI_LOG.md` for every session.
- **Mark AI-written code** with a header comment.
- **Label builds.** stable (2.15.0), nightly (2.16.0.dev20261128), patched (nightly + `upstream/0001-*.patch`), design2 (rejected prototype). Results from different builds are never mixed.
- **Scope:** descriptor-like objects reaching a compiled frame; CPU; `backend="eager"`.

## Environments

`scripts/setup_envs.sh` builds `.venv-{stable,nightly,patched,design2}`. The PyTorch source used for the patch and its tests was a sparse clone at ddee8aab next to this repo (`../pytorch-src`), not part of the submission; recreate it with `git fetch --depth 1 --filter=blob:none origin ddee8aabc7a198636608327b97471dc6f767120c` and apply the patch. Run PyTorch's tests from `test/dynamo` with `-c /dev/null --rootdir .`, otherwise the checkout's `torch/` shadows the installed wheel.

## Open items

1. Team reruns `scripts/reproduce.sh` and reviews the patch; record it in `docs/AI_LOG.md`.
2. Post `upstream/comment_197811.md`, then `upstream/issue_descriptor_guards.md`; PR only after a maintainer marks the issue `actionable`.
3. Root cause of the pre-existing `test_recompiles` order dependence (two-test reproducer in the research log, section 6).
4. Toward a paper: generate cases from Dynamo's tracker classes, add mutation-between-calls oracles, run continuously against nightlies, count bugs found.
