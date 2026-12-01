#!/usr/bin/env bash
# AI-assisted: written with Claude Code (Claude Opus 5.5), reviewed by the team.
#
# Build the four environments every result in this repo was measured in.
#
#   .venv-stable    torch 2.15.0 from PyPI
#   .venv-nightly   torch nightly 2.16.0.dev20261128 (CPU wheel)
#   .venv-patched   the same nightly with upstream/0001-*.patch applied to torch/_dynamo
#   .venv-design2   the same nightly with the rejected use-site design applied
#
# Needs uv (https://docs.astral.sh/uv/) and network access. Nightly wheels are
# deleted from download.pytorch.org after a while; if 20261128 is gone, set
# NIGHTLY to a newer date and rerun everything, recording the new version.
set -euo pipefail
cd "$(dirname "$0")/.."

PY=${PY:-3.13}
NIGHTLY=${NIGHTLY:-2.16.0.dev20261128}
NIGHTLY_INDEX=(--index-url https://download.pytorch.org/whl/nightly/cpu
               --extra-index-url https://pypi.org/simple --index-strategy unsafe-best-match)
TOOLS=(numpy pytest pytest-xdist pytest-timeout expecttest hypothesis)

uv venv -q -p "$PY" --allow-existing .venv-stable
VIRTUAL_ENV=.venv-stable uv pip install -q torch==2.15.0 "${TOOLS[@]}"

for env in nightly patched design2; do
  uv venv -q -p "$PY" --allow-existing ".venv-$env"
  VIRTUAL_ENV=".venv-$env" uv pip install -q --pre "torch==$NIGHTLY" "${TOOLS[@]}" "${NIGHTLY_INDEX[@]}"
done

SITE=lib/python$PY/site-packages
PATCH="$PWD/upstream/0001-dynamo-guard-getset-member-wrapper-descriptors.patch"
# git apply inside this repository would resolve the patch's paths against the
# repository root and silently skip them; the ceiling stops it finding the repo.
patch_torch() {
  (cd ".venv-patched/$SITE" && GIT_CEILING_DIRECTORIES="$(cd .. && pwd)" git apply --include='torch/*' "$@" "$PATCH")
}
if patch_torch --reverse --check 2>/dev/null; then
  echo "fix already applied to .venv-patched"
else
  patch_torch
  patch_torch --reverse --check  # fails loudly if the fix did not land
fi
if grep -q "_guard_identity" ".venv-design2/$SITE/torch/_dynamo/variables/descriptors.py"; then
  echo "design 2 already applied to .venv-design2"
else
  .venv-design2/bin/python research/design2/apply_design2.py ".venv-design2/$SITE/torch/_dynamo/variables"
fi

for env in stable nightly patched design2; do
  printf '%-8s ' "$env"; ".venv-$env/bin/python" -m guardcheck env | tr -d '\n '; echo
done
