#!/usr/bin/env bash
# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
#
# Lightweight demo: one PyTorch install instead of the four that
# scripts/setup_envs.sh builds. About 150-250 MB to download (CPU wheel), a few
# minutes in all.
#
#   1. installs the PyTorch nightly every result was measured on, into .venv-quick
#   2. shows the bug on that nightly: the model-shaped example and one guardcheck case
#   3. applies our fix (upstream/0001-*.patch, the torch/ part) to the same install
#   4. shows the same commands again, now correct, and runs the project's tests
#
# Needs uv (https://docs.astral.sh/uv/) and git. Run `scripts/quickstart.sh --clean`
# afterwards to delete .venv-quick.
set -euo pipefail
cd "$(dirname "$0")/.."

ENV=.venv-quick
if [[ "${1:-}" == "--clean" ]]; then rm -rf "$ENV"; echo "removed $ENV"; exit 0; fi

PY=${PY:-3.13}
NIGHTLY=${NIGHTLY:-2.16.0.dev20261128}
PATCH="$PWD/upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch"
CASE=member_descriptor.get.slots

say() { printf '\n\033[1m== %s\033[0m\n' "$1"; }

say "Installing PyTorch $NIGHTLY (CPU) into $ENV"
uv venv -q -p "$PY" --allow-existing "$ENV"
VIRTUAL_ENV="$ENV" uv pip install -q --pre "torch==$NIGHTLY" numpy pytest \
  --index-url https://download.pytorch.org/whl/nightly/cpu \
  --extra-index-url https://pypi.org/simple --index-strategy unsafe-best-match
SITE="$ENV/lib/python$PY/site-packages"

# git apply inside this repository would resolve the patch's paths against the
# repository root and silently skip them; the ceiling stops it finding the repo.
patch_torch() {
  (cd "$SITE" && GIT_CEILING_DIRECTORIES="$(cd .. && pwd)" git apply --include='torch/*' "$@" "$PATCH")
}

# Start from the nightly as released, even if an earlier run left the fix applied.
if patch_torch --reverse --check 2>/dev/null; then patch_torch --reverse; fi

demo() {
  "$ENV/bin/python" examples/ml_silent_wrong_answer.py || true
  echo
  "$ENV/bin/python" -m guardcheck explain "$CASE" --channel closure \
    | grep -v -E '^(frames|breaks|error)' || true
  echo
  "$ENV/bin/python" -m guardcheck run --kind getset_descriptor --kind member_descriptor \
    --kind wrapper_descriptor --quiet --json "$ENV/run.json" > /dev/null || true
  "$ENV/bin/python" - "$ENV/run.json" <<'PYEOF'
import json, sys
obs = json.load(open(sys.argv[1]))["observations"]
stale = sorted({o["case"] for o in obs if o["verdict"] == "STALE"})
print(f"guardcheck, getset/member/wrapper descriptors: {len({o['case'] for o in obs})} cases x 7 channels,"
      f" {len(stale)} cases return wrong answers")
PYEOF
}

say "1/2  PyTorch nightly as released: expect WRONG and STALE"
demo

say "Applying our fix to the same install"
patch_torch
patch_torch --reverse --check  # fails loudly if the fix did not land

say "2/2  Same nightly with the fix: expect ok, RECOMPILED and 0 wrong cases"
demo

say "Project test suite on the fixed build"
"$ENV/bin/python" -m pytest -q -p no:cacheprovider tests | tail -1

echo
echo "Full results for all builds are in results/; the report is report/report.pdf."
echo "Delete the environment with: scripts/quickstart.sh --clean"
