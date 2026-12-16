#!/usr/bin/env bash
# CAIN-42 HIERCOMP-1 — Standalone Clean-Room Reproduction Script
# Requires ONLY: gcc (C99) and Python 3 (stdlib only). Zero CAIN infrastructure.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"

echo "=== 1. Verifying pre-registration frozen source hashes ==="
sha256sum -c FROZEN.sha256

echo "=== 2. Compiling C99 HIERCOMP-1 engine ==="
gcc -O3 -Wall -Wextra -Werror -o engine/hiercomp_repro engine/hiercomp.c -lm

echo "=== 3. Running confirmatory seeds 101..120 across BOOL4, REG8, SEQ1D ==="
mkdir -p repro_out
./engine/hiercomp_repro \
  --seed-start 101 --seed-end 120 \
  --prac-budget 40000 --test-budget 30000 \
  --summary repro_out/repro_summary.jsonl \
  --tasks repro_out/repro_tasks.jsonl

echo "=== 4. Running independent Python clean-room rescorer ==="
python3 -I -B verifier/clean_rescore.py repro_out/repro_tasks.jsonl repro_out/repro_summary.jsonl

echo "=== 5. Recomputing exact statistics & preregistered hypotheses ==="
python3 -I -B experiments/analyze_hiercomp.py repro_out/repro_summary.jsonl repro_out/repro_tasks.jsonl repro_out/repro_analysis.json

echo "=== 6. Checking bit-exact solve/ops match against sealed confirmatory summary ==="
python3 -I -B -c "
import json
a = [json.loads(l) for l in open('raw/confirmatory_summary.jsonl')]
b = [json.loads(l) for l in open('repro_out/repro_summary.jsonl')]
assert len(a) == len(b), f'Row count mismatch: {len(a)} vs {len(b)}'
for i, (ra, rb) in enumerate(zip(a, b)):
    for k in ('dom','seed','arm','n_test','solved','solved_hand','solved_id','solved_ood','vis_hits','overfits','oracle_hits','train_ops','test_ops','total_ops','n_alg_laws','n_macros','n_l1','n_l2','n_l3','meta_pools','meta_pairs'):
        assert ra[k] == rb[k], f'Mismatch at row {i} key {k}: {ra[k]} != {rb[k]}'
print(f'BIT-EXACT DETERMINISTIC REPRODUCTION VERIFIED: {len(a)}/{len(a)} arm-seed rows identical!')
"
