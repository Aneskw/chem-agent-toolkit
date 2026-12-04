#!/bin/bash
set -euo pipefail
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
DATA="${1:?Usage: bash run.sh /absolute/path/to/WBM-labelled-data.json [output-dir]}"
DATA="$(realpath "$DATA")"
OUT="$(realpath -m "${2:-$PWD/fairchem_wbm_run}")"
RUN="$SKILL_DIR/scripts/_vendor/venv/run"
bash "$RUN" fairchem python "$SKILL_DIR/scripts/prepare_fairchem_data.py" \
    --data "$DATA" --vasp-stress-conversion --output-dir "$OUT"
bash "$RUN" fairchem python "$SKILL_DIR/scripts/generate_fairchem_config.py" \
    --data-metadata "$OUT/dataset_metadata.json" --model uma-s-1p1 --task-name omat \
    --epochs 10 --lr 1e-4 --batch-size 2 --freeze-backbone --output-dir "$OUT"
cd "$OUT"
export PYTHONPATH="$OUT${PYTHONPATH:+:$PYTHONPATH}"
bash "$RUN" fairchem fairchem -c uma_sm_finetune_template.yaml \
    job.run_dir="$OUT/runs" +job.timestamp_id=run_10ep > train.log 2>&1
bash "$RUN" fairchem python "$SKILL_DIR/scripts/extract_fairchem_logs.py" \
    --log "$OUT/train.log" --output-dir "$OUT/results"
