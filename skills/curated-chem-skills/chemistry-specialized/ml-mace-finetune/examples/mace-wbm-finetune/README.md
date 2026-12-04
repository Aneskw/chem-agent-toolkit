# WBM MACE fine-tuning example

Prepare labelled structures, energies, forces and stress from the
[WBM softening dataset](https://figshare.com/articles/dataset/WBM_high_energy_states/27307776?file=50005317).
The original private JSON subset is not bundled. The commands below convert
raw VASP kB stress with `-1/1602.1766208`; omit that flag for eV/Å³ inputs.

```bash
# Run from this skill directory. Supply the labelled JSON subset separately.
export CLAUDE_SKILL_DIR="$PWD"
OUT="$PWD/research/mace_wbm"
bash "$CLAUDE_SKILL_DIR/scripts/_vendor/venv/run" mlip python "$CLAUDE_SKILL_DIR/scripts/prepare_mace_data.py" \
    --data /path/to/WBM_subset.json --output-dir "$OUT/data" --vasp-stress-conversion
bash "$CLAUDE_SKILL_DIR/scripts/_vendor/venv/run" mlip python "$CLAUDE_SKILL_DIR/scripts/generate_mace_config.py" \
    --train-file "$OUT/data/train.xyz" --valid-file "$OUT/data/valid.xyz" \
    --model MACE-OMAT-0-small --epochs 10 --lr 1e-4 --batch-size 8 \
    --freeze-backbone --output-dir "$OUT"
bash "$CLAUDE_SKILL_DIR/scripts/_vendor/venv/run" mlip mace_run_train --config "$OUT/finetune_config.yaml"
bash "$CLAUDE_SKILL_DIR/scripts/_vendor/venv/run" cpu python "$CLAUDE_SKILL_DIR/scripts/extract_mace_logs.py" \
    --results-dir "$OUT/results"
```

The bundled configuration and training history are upstream example artifacts.
New data, configuration and metrics are written under `OUT`.
