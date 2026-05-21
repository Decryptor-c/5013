#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
cd "$PROJECT_ROOT"

MODEL="bert-base-uncased"
DATASETS=("sst2" "imdb")
ALGOS=("none" "tome" "pitome")
RATIOS=("0.8" "0.75" "0.7")
DRY_RUN="${DRY_RUN:-0}"

run_cmd() {
  printf '+'
  printf ' %q' "$@"
  printf '\n'
  if [[ "$DRY_RUN" != "1" ]]; then
    "$@"
  fi
}

for dataset in "${DATASETS[@]}"; do
  for algo in "${ALGOS[@]}"; do
    if [[ "$algo" == "none" ]]; then
      run_cmd python main_tc.py \
        --task "$dataset" \
        --model "$MODEL" \
        --algo "$algo" \
        --ratio 1.0 \
        --eval
      continue
    fi

    for ratio in "${RATIOS[@]}"; do
      run_cmd python main_tc.py \
        --task "$dataset" \
        --model "$MODEL" \
        --algo "$algo" \
        --ratio "$ratio" \
        --eval
    done
  done
done
