#!/usr/bin/env bash
# AI-assisted: written with Claude Code (Claude Opus 5.5).
#
# Regenerate every result in results/ from the environments built by
# scripts/setup_envs.sh. Takes about 20 minutes on a 10-core laptop, most of it
# in the PyTorch test comparison, which runs three times per build because some
# of those tests depend on test order. Skip it with SKIP_PYTORCH_TESTS=1; it
# needs a PyTorch checkout at the nightly's commit in $PYTORCH_SRC with
# upstream/0001-*.patch applied (see README).
set -euo pipefail
cd "$(dirname "$0")/.."
R=results

echo "== project test suite"
for env in stable nightly patched; do
  printf '%-8s ' "$env"; ".venv-$env/bin/python" -m pytest -q -p no:cacheprovider tests | tail -1
done

echo "== guardcheck matrix (82 cases x 7 channels)"
mkdir -p "$R/guardcheck" "$R/diffs"
for env in stable nightly patched; do
  ".venv-$env/bin/python" -m guardcheck run --quiet --json "$R/guardcheck/$env.json" \
    --markdown "$R/guardcheck/$env.md" > "$R/guardcheck/$env.txt" || true
done
.venv-design2/bin/python -m guardcheck run --quiet --kind getset_descriptor --kind member_descriptor \
  --json "$R/guardcheck/design2_descriptors_only.json" > /dev/null || true
.venv-patched/bin/python -m guardcheck diff "$R/guardcheck/stable.json" "$R/guardcheck/nightly.json" --json "$R/diffs/stable_to_nightly.json" || true
.venv-patched/bin/python -m guardcheck diff "$R/guardcheck/nightly.json" "$R/guardcheck/patched.json" --json "$R/diffs/nightly_to_patched.json"

echo "== ML example"
for env in stable nightly patched; do ".venv-$env/bin/python" examples/ml_silent_wrong_answer.py || true; done

echo "== guard overhead (10 interleaved trials, order alternates)"
mkdir -p "$R/overhead"
for i in 1 2 3 4 5 6 7 8 9 10; do
  if (( i <= 5 )); then order="nightly patched"; else order="patched nightly"; fi
  for env in $order; do ".venv-$env/bin/python" bench/overhead.py --json "$R/overhead/${env}_$i.json" > /dev/null; done
done
.venv-patched/bin/python bench/summarize_overhead.py "$R/overhead"

if [[ "${SKIP_PYTORCH_TESTS:-0}" != 1 ]]; then
  echo "== PyTorch dynamo tests, nightly vs patched, 3 runs each"
  : "${PYTORCH_SRC:?set PYTORCH_SRC to a PyTorch checkout at the nightly commit}"
  FILES=(test_functions.py test_subclasses.py test_misc.py test_guard_serialization.py test_guard_manager.py
         test_recompiles.py test_tp_getattro.py test_tp_setattro.py test_tp_slots.py test_user_defined_object.py
         test_repros.py test_guard_exclusion.py test_skip_guard_eval_unsafe.py test_precompile_package.py)
  mkdir -p "$R/pytorch_tests"
  for run in 1 2 3; do
    for env in nightly patched; do
      out="$R/pytorch_tests/run${run}_$env.txt"
      (cd "$PYTORCH_SRC/test/dynamo" && "$OLDPWD/.venv-$env/bin/python" -m pytest -c /dev/null --rootdir . \
        -p no:cacheprovider -p no:warnings -n 5 -q -rf --tb=line --timeout=900 "${FILES[@]}" 2>&1 \
        | grep -E "^FAILED|^=+ .*(passed|failed)|^[0-9]+ (passed|failed)") > "$out" || true
      printf 'run %s %-8s ' "$run" "$env"; tail -1 "$out"
    done
  done
fi
